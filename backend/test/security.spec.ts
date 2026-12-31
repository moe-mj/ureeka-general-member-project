import { JwtService } from '@nestjs/jwt';
import { NestExpressApplication } from '@nestjs/platform-express';
import { Test } from '@nestjs/testing';
import * as bcrypt from 'bcryptjs';
import request from 'supertest';

process.env.JWT_SECRET = 'test-secret';
process.env.GEMINI_API_KEY = 'test-key';
process.env.ADMIN_USER_IDS = '1, 7';

import { AiService } from '../src/ai/ai.service';
import { AppModule } from '../src/app.module';
import { Prisma } from '../src/generated/prisma/client';
import { PrismaService } from '../src/prisma/prisma.service';
import { setup } from '../src/setup';

const course = { id: 'c1', title: 'Calculus', description: 'Limits' };
const moduleId = '7f3c1c52-6f0e-4a55-9c1e-2b1f0d6a4e10';

const plain = (email: string) =>
  email.normalize('NFD').replace(/\p{M}/gu, '').toLowerCase();

describe('security', () => {
  let app: NestExpressApplication;
  let bearer: (id: number) => string;
  const prisma = {
    user: { findUnique: jest.fn(), create: jest.fn() },
    module: { findUnique: jest.fn() },
    userProgress: { findMany: jest.fn(), upsert: jest.fn() },
    course: { findUnique: jest.fn(), create: jest.fn(), findMany: jest.fn() },
  };

  beforeEach(async () => {
    const user = {
      id: 5,
      email: 'known@test.co',
      name: 'Known',
      password: await bcrypt.hash('right-password', 4),
    };
    prisma.user.findUnique.mockImplementation(
      ({ where }: { where: { email: string } }) =>
        // Compares like the live database, which ignores case and accents.
        Promise.resolve(plain(where.email) === user.email ? user : null),
    );
    prisma.course.findUnique.mockResolvedValue(null);
    prisma.course.create.mockReset().mockResolvedValue(course);
    prisma.course.findMany.mockResolvedValue([course]);
    prisma.module.findUnique.mockResolvedValue(null);
    prisma.userProgress.findMany.mockResolvedValue([]);
    prisma.userProgress.upsert.mockReset().mockResolvedValue({});

    const testing = await Test.createTestingModule({ imports: [AppModule] })
      .overrideProvider(PrismaService)
      .useValue(prisma)
      .overrideProvider(AiService)
      .useValue({ getResponse: () => 'What do you think?' })
      .compile();
    app = testing.createNestApplication<NestExpressApplication>();
    setup(app);
    await app.init();
    const jwt = new JwtService({ secret: 'test-secret' });
    bearer = (id) => `Bearer ${jwt.sign({ sub: id, email: `${id}@test.co` })}`;
  });

  afterEach(() => app.close());

  const login = (email: string, password: string, ip = '10.0.0.1') =>
    request(app.getHttpServer())
      .post('/api/auth/login')
      .set('X-Forwarded-For', ip)
      .send({ email, password });

  it('lets only admins add courses', async () => {
    const add = (id?: number) => {
      const call = request(app.getHttpServer()).post('/api/learning');
      return (id ? call.set('Authorization', bearer(id)) : call).send(course);
    };
    await add().expect(401);
    await add(2).expect(403);
    expect(prisma.course.create).not.toHaveBeenCalled();
    await add(7).expect(201);
  });

  it('still lets every student read courses', () =>
    request(app.getHttpServer())
      .get('/api/learning')
      .set('Authorization', bearer(2))
      .expect(200, [course]));

  it('gives the same answer for an unknown email and a wrong password', async () => {
    const unknown = await login('nobody@test.co', 'whatever').expect(401);
    const wrong = await login('known@test.co', 'whatever').expect(401);
    expect(unknown.body).toEqual(wrong.body);
    await login('known@test.co', 'right-password').expect(201);
  });

  it('limits login attempts per account and address', async () => {
    for (let i = 0; i < 10; i++) {
      await login('known@test.co', 'whatever').expect(401);
    }
    const blocked = await login('KNOWN@test.co', 'whatever').expect(429);
    expect((blocked.body as { message: string }).message).toMatch(/Too many/);
    await login('other@test.co', 'whatever').expect(401);
    await login('known@test.co', 'right-password', '10.0.0.2').expect(201);
  });

  it('limits questions to Acel per student', async () => {
    const ask = (id: number) =>
      request(app.getHttpServer())
        .post('/api/ai/ask')
        .set('Authorization', bearer(id))
        .send({ prompt: 'Why?', moduleId });
    for (let i = 0; i < 15; i++) await ask(2).expect(201);
    await ask(2).expect(429);
    await ask(3).expect(201);
  });

  it('does not accept another spelling of an email', async () => {
    await login('kn\u00f3wn@test.co', 'right-password').expect(401);
    await login('KNOWN@test.co', 'right-password').expect(201);
  });

  it('refuses questions that are too long', () =>
    request(app.getHttpServer())
      .post('/api/ai/ask')
      .set('Authorization', bearer(2))
      .send({ prompt: 'a'.repeat(20_001), moduleId })
      .expect(400));

  it('saves progress only for lessons that exist', async () => {
    const finish = () =>
      request(app.getHttpServer())
        .post(`/api/progress/module/${moduleId}/complete`)
        .set('Authorization', bearer(2));
    await finish().expect(404);
    expect(prisma.userProgress.upsert).not.toHaveBeenCalled();
    prisma.module.findUnique.mockResolvedValue({ id: moduleId });
    await finish().expect(201);
  });

  it('answers sign-up problems without a server error', async () => {
    const signUp = (email: string, name = 'New') =>
      request(app.getHttpServer())
        .post('/api/auth/register')
        .send({ email, name, password: 'long-enough' });
    await signUp('new@test.co', 'a'.repeat(101)).expect(400);
    prisma.user.create.mockRejectedValue(
      new Prisma.PrismaClientKnownRequestError('duplicate', {
        code: 'P2002',
        clientVersion: 'test',
      }),
    );
    await signUp('new@test.co').expect(400);
  });

  it('keeps answers out of shared caches', async () => {
    const { headers } = await request(app.getHttpServer())
      .get('/api/learning')
      .set('Authorization', bearer(2));
    expect(headers['cache-control']).toBe('private, no-cache');
    expect(headers['x-powered-by']).toBeUndefined();
  });

  it('lists courses with this student\u2019s progress and no lesson text', async () => {
    prisma.course.findMany.mockResolvedValue([
      {
        ...course,
        modules: [
          { id: 'm1', title: 'One' },
          { id: 'm2', title: 'Two' },
        ],
      },
    ]);
    prisma.userProgress.findMany.mockResolvedValue([{ moduleId: 'm1' }]);
    const overview = () =>
      request(app.getHttpServer()).get('/api/learning/overview');
    await overview().expect(401);
    await overview()
      .set('Authorization', bearer(2))
      .expect(200, [
        {
          ...course,
          lessons: [
            { id: 'm1', title: 'One', done: true },
            { id: 'm2', title: 'Two', done: false },
          ],
        },
      ]);
    expect(prisma.userProgress.findMany).toHaveBeenLastCalledWith(
      expect.objectContaining({ where: { userId: '2', isCompleted: true } }),
    );
  });

  it('opens a lesson with the rest of its course', async () => {
    const open = () =>
      request(app.getHttpServer())
        .get(`/api/learning/module/${moduleId}/course`)
        .set('Authorization', bearer(2));
    await open().expect(404);
    const lesson = { id: moduleId, title: 'One', content: 'Text' };
    prisma.module.findUnique.mockResolvedValue({
      course: { title: 'Calculus', modules: [lesson] },
    });
    await open().expect(200, {
      title: 'Calculus',
      lessons: [{ ...lesson, done: false }],
    });
  });
});

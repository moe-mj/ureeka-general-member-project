import { ValidationPipe } from '@nestjs/common';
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
import { PrismaService } from '../src/prisma/prisma.service';

const course = { id: 'c1', title: 'Calculus', description: 'Limits' };
const moduleId = '7f3c1c52-6f0e-4a55-9c1e-2b1f0d6a4e10';

describe('security', () => {
  let app: NestExpressApplication;
  let bearer: (id: number) => string;
  const prisma = {
    user: { findUnique: jest.fn() },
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
        Promise.resolve(where.email === user.email ? user : null),
    );
    prisma.course.findUnique.mockResolvedValue(null);
    prisma.course.create.mockReset().mockResolvedValue(course);
    prisma.course.findMany.mockResolvedValue([course]);

    const testing = await Test.createTestingModule({ imports: [AppModule] })
      .overrideProvider(PrismaService)
      .useValue(prisma)
      .overrideProvider(AiService)
      .useValue({ getResponse: () => 'What do you think?' })
      .compile();
    app = testing.createNestApplication<NestExpressApplication>();
    app.set('trust proxy', 1);
    app.useGlobalPipes(new ValidationPipe());
    await app.init();
    const jwt = new JwtService({ secret: 'test-secret' });
    bearer = (id) => `Bearer ${jwt.sign({ sub: id, email: `${id}@test.co` })}`;
  });

  afterEach(() => app.close());

  const login = (email: string, password: string, ip = '10.0.0.1') =>
    request(app.getHttpServer())
      .post('/auth/login')
      .set('X-Forwarded-For', ip)
      .send({ email, password });

  it('lets only admins add courses', async () => {
    const add = (id?: number) => {
      const call = request(app.getHttpServer()).post('/learning');
      return (id ? call.set('Authorization', bearer(id)) : call).send(course);
    };
    await add().expect(401);
    await add(2).expect(403);
    expect(prisma.course.create).not.toHaveBeenCalled();
    await add(7).expect(201);
  });

  it('still lets every student read courses', () =>
    request(app.getHttpServer())
      .get('/learning')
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
        .post('/ai/ask')
        .set('Authorization', bearer(id))
        .send({ prompt: 'Why?', moduleId });
    for (let i = 0; i < 15; i++) await ask(2).expect(201);
    await ask(2).expect(429);
    await ask(3).expect(201);
  });
});

import {
  BadRequestException,
  Injectable,
  UnauthorizedException,
} from '@nestjs/common';
import { PrismaService } from '../prisma/prisma.service';
import { JwtService } from '@nestjs/jwt';
import * as bcrypt from 'bcryptjs';
import { Prisma } from '../generated/prisma/client';

// Compared against when the email is unknown, so both cases take equally long.
const UNKNOWN_USER_HASH = bcrypt.hashSync('no such user', 10);

@Injectable()
export class AuthService {
  constructor(
    private prisma: PrismaService,
    private jwtService: JwtService,
  ) {}

  async register(data: { email: string; password: string; name: string }) {
    const { email, password, name } = data;

    const existingUser = await this.prisma.user.findUnique({
      where: { email },
    });
    if (existingUser) {
      throw new BadRequestException('This email has been used');
    }

    const hashedPassword = await bcrypt.hash(password, 10);

    const user = await this.prisma.user
      .create({
        data: {
          email,
          password: hashedPassword,
          name,
        },
      })
      .catch((error: unknown) => {
        // Two sign-ups with one email at the same moment both pass the check above.
        if (
          error instanceof Prisma.PrismaClientKnownRequestError &&
          error.code === 'P2002'
        ) {
          throw new BadRequestException('This email has been used');
        }
        throw error;
      });

    // eslint-disable-next-line @typescript-eslint/no-unused-vars
    const { password: _, ...userFinal } = user;
    return userFinal;
  }

  async login(data: { email: string; password: string }) {
    const { email, password } = data;

    const match = await this.prisma.user.findUnique({ where: { email } });
    // The database treats "é" and "e" as equal. Accepting such a spelling would
    // give each one its own login limit for the same account.
    const user =
      match?.email.toLowerCase() === email.toLowerCase() ? match : null;
    const isPasswordValid = await bcrypt.compare(
      password,
      user?.password ?? UNKNOWN_USER_HASH,
    );
    if (!user || !isPasswordValid) {
      throw new UnauthorizedException('Wrong email or password');
    }

    const payload = { sub: user.id, email: user.email };
    const accessToken = await this.jwtService.signAsync(payload);

    // eslint-disable-next-line @typescript-eslint/no-unused-vars
    const { password: _, ...userFinal } = user;
    return { message: 'Login successful', userFinal, accessToken };
  }

  async getUser(userId: number) {
    const user = await this.prisma.user.findUnique({
      where: { id: userId },
      select: {
        id: true,
        email: true,
        name: true,
        createdAt: true,
        updatedAt: true,
      },
    });
    if (!user) {
      throw new UnauthorizedException('User not found');
    }
    return user;
  }
}

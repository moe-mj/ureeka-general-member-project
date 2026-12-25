import { Injectable } from '@nestjs/common';
import { PrismaClient } from '../generated/prisma/client';
import { PrismaMariaDb } from '@prisma/adapter-mariadb';

@Injectable()
export class PrismaService extends PrismaClient {
  constructor() {
    // A database on this machine uses a self-signed certificate.
    const isLocal = ['localhost', '127.0.0.1', '::1'].includes(
      process.env.DATABASE_HOST ?? '',
    );
    const adapter = new PrismaMariaDb({
      host: process.env.DATABASE_HOST,
      user: process.env.DATABASE_USER,
      password: process.env.DATABASE_PASSWORD,
      database: process.env.DATABASE_NAME,
      port: Number(process.env.DATABASE_PORT),
      connectionLimit: 5,
      ssl: {
        minVersion: 'TLSv1.2',
        rejectUnauthorized: !isLocal,
      },
    });
    super({ adapter });
  }
}

import { ValidationPipe } from '@nestjs/common';
import { NestExpressApplication } from '@nestjs/platform-express';
import { NextFunction, Request, Response } from 'express';

/** Settings the live server and the security tests share. */
export function setup(app: NestExpressApplication) {
  // Behind Vercel's proxy, read the visitor's address and not the proxy's.
  app.set('trust proxy', 1);
  app.disable('x-powered-by');

  // Answers depend on who is signed in, so shared caches must not keep them.
  app.use((_req: Request, res: Response, next: NextFunction) => {
    res.setHeader('Cache-Control', 'private, no-cache');
    next();
  });

  app.setGlobalPrefix('api');
  app.useGlobalPipes(new ValidationPipe({ whitelist: true }));
}

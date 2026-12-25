import { Injectable } from '@nestjs/common';
import { ThrottlerGuard } from '@nestjs/throttler';
import { Request } from 'express';

/** Counts login attempts per address and account, so a shared classroom network is not locked out together. */
@Injectable()
export class LoginThrottlerGuard extends ThrottlerGuard {
  protected getTracker(req: Request): Promise<string> {
    const { email } = (req.body ?? {}) as { email?: unknown };
    const account = typeof email === 'string' ? email.trim().toLowerCase() : '';
    return Promise.resolve(`${req.ip}|${account}`);
  }
}

/** Counts requests per signed-in user. Must run after JwtAuthGuard. */
@Injectable()
export class UserThrottlerGuard extends ThrottlerGuard {
  protected getTracker(
    req: Request & { user?: { userId: number } },
  ): Promise<string> {
    return Promise.resolve(req.user ? `user-${req.user.userId}` : `${req.ip}`);
  }
}

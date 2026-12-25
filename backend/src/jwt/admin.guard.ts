import {
  CanActivate,
  ExecutionContext,
  ForbiddenException,
  Injectable,
} from '@nestjs/common';
import { Request } from 'express';

/**
 * Allows only the user ids listed in ADMIN_USER_IDS (comma separated).
 * Nobody is an admin when it is empty. Ids are used because sign-up does not
 * verify email addresses. Must run after JwtAuthGuard.
 */
@Injectable()
export class AdminGuard implements CanActivate {
  canActivate(context: ExecutionContext): boolean {
    const { user } = context
      .switchToHttp()
      .getRequest<Request & { user?: { userId: number } }>();
    const admins = (process.env.ADMIN_USER_IDS ?? '')
      .split(',')
      .map((id) => id.trim())
      .filter(Boolean);

    if (!user || !admins.includes(String(user.userId))) {
      throw new ForbiddenException('Only an admin can do this');
    }
    return true;
  }
}

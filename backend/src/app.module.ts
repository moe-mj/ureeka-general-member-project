import { Module } from '@nestjs/common';
import { ThrottlerModule, minutes } from '@nestjs/throttler';
import { AppController } from './app.controller';
import { AppService } from './app.service';
import { PrismaModule } from './prisma/prisma.module';
import { AuthModule } from './auth/auth.module';
import { LearningModule } from './learning/learning.module';
import { AiModule } from './ai/ai.module';
import { ProgressModule } from './progress/progress.module';

@Module({
  imports: [
    // Counts live in memory, so each server instance keeps its own.
    ThrottlerModule.forRoot({
      throttlers: [{ ttl: minutes(1), limit: 100 }],
      errorMessage: 'Too many attempts. Wait a few minutes and try again.',
    }),
    PrismaModule,
    AuthModule,
    LearningModule,
    AiModule,
    ProgressModule,
  ],
  controllers: [AppController],
  providers: [AppService],
})
export class AppModule {}

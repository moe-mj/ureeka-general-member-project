import { Body, Controller, Post, UseGuards } from '@nestjs/common';
import { AiService } from './ai.service';
import { JwtAuthGuard } from '../jwt/jwt-auth.guard';
import { Throttle, minutes } from '@nestjs/throttler';
import { UserThrottlerGuard } from '../throttle/throttle.guards';
import { AskDto } from './dto/ask.dto';
import { ApiBearerAuth, ApiTags } from '@nestjs/swagger';

@ApiTags('AI')
@Controller('ai')
export class AiController {
  constructor(private readonly aiService: AiService) {}

  @UseGuards(JwtAuthGuard, UserThrottlerGuard)
  @Throttle({ default: { ttl: minutes(1), limit: 15 } })
  @ApiBearerAuth()
  @Post('ask')
  async askAi(@Body() askAi: AskDto) {
    return this.aiService.getResponse(askAi);
  }
}

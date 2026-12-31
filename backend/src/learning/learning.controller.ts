import {
  Body,
  Controller,
  Get,
  Param,
  Post,
  Req,
  UseGuards,
} from '@nestjs/common';
import { Request } from 'express';
import { LearningService } from './learning.service';
import { ApiBearerAuth, ApiTags } from '@nestjs/swagger';
import { JwtAuthGuard } from '../jwt/jwt-auth.guard';
import { UserThrottlerGuard } from '../throttle/throttle.guards';
import { AdminGuard } from '../jwt/admin.guard';
import { CreateLearningDto } from './dto/learning.dto';

interface AuthRequest extends Request {
  user: {
    userId: number;
  };
}

@ApiTags('Learning')
@ApiBearerAuth()
@UseGuards(JwtAuthGuard, UserThrottlerGuard)
@Controller('learning')
export class LearningController {
  constructor(private readonly learningService: LearningService) {}

  @Get()
  getAllCourses() {
    return this.learningService.getAllCourses();
  }

  // Must stay above ':id', which would match it too.
  @Get('overview')
  getOverview(@Req() req: AuthRequest) {
    return this.learningService.getOverview(req.user.userId);
  }

  @Get(':id')
  getCourseById(@Param('id') id: string) {
    return this.learningService.getCourseById(id);
  }

  @UseGuards(AdminGuard)
  @Post()
  createCourse(@Body() body: CreateLearningDto) {
    return this.learningService.createCourse(body);
  }

  @Get(':courseId/modules')
  getModulesByCourseId(@Param('courseId') courseId: string) {
    return this.learningService.getModulesByCourseId(courseId);
  }

  @Get('module/:moduleId')
  getModuleById(@Param('moduleId') moduleId: string) {
    return this.learningService.getModuleById(moduleId);
  }

  @Get('module/:moduleId/course')
  getCourseOfModule(
    @Req() req: AuthRequest,
    @Param('moduleId') moduleId: string,
  ) {
    return this.learningService.getCourseOfModule(req.user.userId, moduleId);
  }
}

import {
  Injectable,
  NotFoundException,
  BadRequestException,
} from '@nestjs/common';
import { PrismaService } from '../prisma/prisma.service';

@Injectable()
export class LearningService {
  constructor(private prisma: PrismaService) {}

  async getAllCourses() {
    return await this.prisma.course.findMany({
      orderBy: {
        createdAt: 'desc',
      },
    });
  }

  private async finishedBy(userId: number) {
    const rows = await this.prisma.userProgress.findMany({
      where: { userId: String(userId), isCompleted: true },
      select: { moduleId: true },
    });
    return new Set(rows.map((row) => row.moduleId));
  }

  /** Every course with its lesson titles and what this student finished, without lesson text. */
  async getOverview(userId: number) {
    const [courses, finished] = await Promise.all([
      this.prisma.course.findMany({
        orderBy: { createdAt: 'desc' },
        select: {
          id: true,
          title: true,
          description: true,
          modules: {
            orderBy: { order: 'asc' },
            select: { id: true, title: true },
          },
        },
      }),
      this.finishedBy(userId),
    ]);

    return courses.map(({ modules, ...course }) => ({
      ...course,
      lessons: modules.map((lesson) => ({
        ...lesson,
        done: finished.has(lesson.id),
      })),
    }));
  }

  /** The course a lesson belongs to, with the text of all its lessons. */
  async getCourseOfModule(userId: number, moduleId: string) {
    const [opened, finished] = await Promise.all([
      this.prisma.module.findUnique({
        where: { id: moduleId },
        select: {
          course: {
            select: {
              title: true,
              modules: {
                orderBy: { order: 'asc' },
                select: { id: true, title: true, content: true },
              },
            },
          },
        },
      }),
      this.finishedBy(userId),
    ]);

    if (!opened) {
      throw new NotFoundException(
        `Modul dengan ID ${moduleId} nggak ditemukan!`,
      );
    }

    return {
      title: opened.course.title,
      lessons: opened.course.modules.map((lesson) => ({
        ...lesson,
        done: finished.has(lesson.id),
      })),
    };
  }

  async getCourseById(courseId: string) {
    const course = await this.prisma.course.findUnique({
      where: { id: courseId },
    });

    if (!course) {
      throw new NotFoundException(
        `Course dengan ID ${courseId} nggak ditemukan!`,
      );
    }

    return course;
  }

  async createCourse(data: { id: string; title: string; description: string }) {
    const { id, title, description } = data;

    const existingCourse = await this.prisma.course.findUnique({
      where: { id },
    });

    if (existingCourse) {
      throw new BadRequestException(`Course dengan ID ${id} udah ada!`);
    }

    const newCourse = await this.prisma.course.create({
      data: {
        id,
        title,
        description,
      },
    });

    return newCourse;
  }

  async getModulesByCourseId(courseId: string) {
    const course = await this.prisma.course.findUnique({
      where: { id: courseId },
    });

    if (!course) {
      throw new NotFoundException(
        `Course dengan ID ${courseId} nggak ditemukan!`,
      );
    }

    return await this.prisma.module.findMany({
      where: { courseId: courseId },
      orderBy: { order: 'asc' },
    });
  }

  async getModuleById(moduleId: string) {
    const moduleItem = await this.prisma.module.findUnique({
      where: { id: moduleId },
    });

    if (!moduleItem) {
      throw new NotFoundException(
        `Modul dengan ID ${moduleId} nggak ditemukan!`,
      );
    }

    return moduleItem;
  }
}

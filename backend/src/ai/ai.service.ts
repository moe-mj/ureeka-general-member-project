import { GoogleGenAI } from '@google/genai';
import { Injectable, NotFoundException } from '@nestjs/common';
import { AskDto } from './dto/ask.dto';
import { PrismaService } from '../prisma/prisma.service';

@Injectable()
export class AiService {
  private ai: GoogleGenAI;

  constructor(private readonly prisma: PrismaService) {
    const apiKey = process.env.GEMINI_API_KEY;
    if (!apiKey) {
      throw new Error('No Gemini API Key');
    }
    this.ai = new GoogleGenAI({
      apiKey,
      // The default, v1, does not accept system instructions.
      httpOptions: { apiVersion: 'v1beta', timeout: 45_000 },
    });
  }

  async getResponse(data: AskDto) {
    const { prompt, moduleId } = data;
    const moduleData = await this.prisma.module.findUnique({
      where: { id: moduleId },
      select: { content: true },
    });

    if (!moduleData) {
      throw new NotFoundException(`Module with ID ${moduleId} not found`);
    }

    const response = await this.ai.models.generateContent({
      model: 'gemini-2.5-flash-lite',
      contents: prompt,
      config: {
        systemInstruction: `You are a tutor for students in AcelAcademy.
Rules:
1. Don't give a direct answer to user
2. Gives a questions to help user develop or you could give an analogy
3. Use LaTeX for mathematical expression, for example ($E=mc^2$)
4. Use this context for this material: ${moduleData.content}`,
        maxOutputTokens: 2048,
      },
    });
    return response.text ?? '';
  }
}

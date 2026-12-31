import { ApiProperty } from '@nestjs/swagger';
import { IsNotEmpty, IsString, IsUUID, MaxLength } from 'class-validator';

export class AskDto {
  @ApiProperty()
  @IsString()
  @IsNotEmpty()
  // The app sends the recent conversation too, kept under this in useChat.ts.
  @MaxLength(20_000)
  prompt: string = '';

  @ApiProperty()
  @IsUUID()
  @IsNotEmpty()
  moduleId: string = '';
}

import { ApiProperty } from '@nestjs/swagger';
import {
  IsEmail,
  IsNotEmpty,
  IsString,
  MaxLength,
  MinLength,
} from 'class-validator';

export class RegisterDto {
  @ApiProperty()
  @IsEmail()
  @IsNotEmpty()
  @MaxLength(191)
  email: string = '';

  @ApiProperty()
  @IsString()
  @IsNotEmpty()
  @MaxLength(100)
  name: string = '';

  @ApiProperty()
  @IsString()
  @IsNotEmpty()
  @MinLength(6)
  // bcrypt ignores everything after 72 bytes.
  @MaxLength(72)
  password: string = '';
}

export class LoginDto {
  @ApiProperty()
  @IsEmail()
  @IsNotEmpty()
  email: string = '';

  @ApiProperty()
  @IsString()
  @IsNotEmpty()
  @MinLength(6)
  password: string = '';
}

import { useCallback, useEffect, useRef, useState } from 'react';
import api from '../../services/api';

export interface Message {
  id: number;
  role: 'user' | 'acel';
  /** What the learner sees. */
  text: string;
  /** Lesson passage the question is about. */
  quote?: string;
  /** What Acel is sent, when it differs from the text. */
  prompt?: string;
}

type Outgoing = Omit<Message, 'id' | 'role'>;

const HISTORY = 12;
/* The server refuses prompts over 20,000 characters, so older messages are left out first. */
const MAX_PROMPT = 18_000;

const spoken = ({ role, text, prompt }: Message) =>
  `${role === 'user' ? 'Student' : 'Acel'}: ${prompt ?? text}`;

function buildPrompt(message: Message, history: Message[]) {
  const latest = message.prompt ?? message.text;
  const recent: string[] = [];
  let room = MAX_PROMPT - latest.length;
  for (const past of history.slice(-HISTORY).reverse()) {
    const line = spoken(past);
    room -= line.length + 1;
    if (room < 0) break;
    recent.unshift(line);
  }
  if (recent.length === 0) return latest;
  return `Our conversation so far:\n${recent.join('\n')}\n\nThe student now says: ${latest}`;
}

export function useChat(moduleId: string) {
  const [messages, setMessages] = useState<Message[]>([]);
  const [status, setStatus] = useState<'idle' | 'waiting' | 'failed'>('idle');
  const request = useRef<AbortController | null>(null);
  const nextId = useRef(1);

  useEffect(() => () => request.current?.abort(), []);

  const ask = useCallback(
    async (message: Message, history: Message[]) => {
      request.current?.abort();
      const controller = new AbortController();
      request.current = controller;
      setStatus('waiting');
      try {
        const { data } = await api.post(
          '/api/ai/ask',
          { prompt: buildPrompt(message, history), moduleId },
          { signal: controller.signal, timeout: 60_000 },
        );
        const answer = data?.answer ?? data?.response ?? data;
        if (typeof answer !== 'string' || !answer.trim()) throw new Error('Empty answer');
        setMessages((list) => [...list, { id: nextId.current++, role: 'acel', text: answer }]);
        setStatus('idle');
      } catch {
        if (!controller.signal.aborted) setStatus('failed');
      }
    },
    [moduleId],
  );

  const send = (outgoing: Outgoing) => {
    if (status === 'waiting') return;
    const message: Message = { ...outgoing, id: nextId.current++, role: 'user' };
    setMessages([...messages, message]);
    ask(message, messages);
  };

  const retry = () => {
    const last = messages.at(-1);
    if (last) ask(last, messages.slice(0, -1));
  };

  return { messages, status, send, retry };
}

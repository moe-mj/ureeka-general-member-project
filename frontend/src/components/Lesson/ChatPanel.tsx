import { useEffect, useRef, useState } from 'react';
import type { FormEvent, KeyboardEvent } from 'react';
import Prose from './Prose';
import type { useChat } from './useChat';

interface ChatPanelProps {
  chat: ReturnType<typeof useChat>;
  onQuiz: () => void;
  onClose: () => void;
}

function ChatPanel({ chat, onQuiz, onClose }: ChatPanelProps) {
  const { messages, status, send, retry } = chat;
  const [draft, setDraft] = useState('');
  const log = useRef<HTMLDivElement>(null);
  const input = useRef<HTMLTextAreaElement>(null);
  const waiting = status === 'waiting';

  // On touch screens the keyboard would cover the lesson, so wait for a tap.
  useEffect(() => {
    if (window.matchMedia('(pointer: fine)').matches) input.current?.focus({ preventScroll: true });
  }, []);

  // Bring the newest message to the top, so long answers read from the start.
  useEffect(() => {
    const box = log.current;
    const newest = box?.querySelector<HTMLElement>('.chat-message:last-of-type');
    if (!box || !newest) return;
    const calm = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
    box.scrollTo({ top: newest.offsetTop - 16, behavior: calm ? 'auto' : 'smooth' });
  }, [messages.length]);

  const submit = (event?: FormEvent) => {
    event?.preventDefault();
    const text = draft.trim();
    if (!text || waiting) return;
    send({ text });
    setDraft('');
  };

  const onKeyDown = (event: KeyboardEvent) => {
    if (event.key === 'Enter' && !event.shiftKey && !event.nativeEvent.isComposing) {
      event.preventDefault();
      submit();
    }
  };

  return (
    <aside
      className="chat"
      aria-label="Chat with Acel"
      onKeyDown={(event) => event.key === 'Escape' && onClose()}
    >
      <header className="chat-top">
        <h2>Acel</h2>
        <button type="button" onClick={onClose}>Close</button>
      </header>

      <div className="chat-log" ref={log} role="log" aria-live="polite">
        {messages.length === 0 && (
          <div className="chat-empty">
            <p className="chat-empty-lead">Which part isn’t clear yet?</p>
            <p>Highlight it in the lesson, or type a question. Acel gives you hints and asks questions back until you work it out.</p>
            <button type="button" onClick={onQuiz}>Quiz me on this lesson</button>
          </div>
        )}
        {messages.map((message) => (
          <div key={message.id} className={`chat-message is-${message.role}`}>
            <span className="visually-hidden">{message.role === 'user' ? 'You' : 'Acel'}:</span>
            {message.role === 'acel' ? (
              <Prose>{message.text}</Prose>
            ) : (
              <>
                <p>{message.text}</p>
                {message.quote && (
                  <blockquote>
                    <Prose>{message.quote}</Prose>
                  </blockquote>
                )}
              </>
            )}
          </div>
        ))}
        {waiting && <p className="chat-status">Acel is thinking…</p>}
        {status === 'failed' && (
          <div className="chat-status">
            <p>Acel couldn’t answer just now.</p>
            <button type="button" onClick={retry}>Ask again</button>
          </div>
        )}
      </div>

      <form className="chat-form" onSubmit={submit}>
        <textarea
          ref={input}
          rows={2}
          maxLength={4000}
          name="message"
          aria-label="Message to Acel"
          placeholder="Type your question or answer…"
          value={draft}
          onChange={(event) => setDraft(event.target.value)}
          onKeyDown={onKeyDown}
        />
        <button type="submit" disabled={waiting || !draft.trim()}>Send</button>
      </form>
    </aside>
  );
}

export default ChatPanel;

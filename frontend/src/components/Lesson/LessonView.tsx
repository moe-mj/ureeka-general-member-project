import { useEffect, useRef, useState } from 'react';
import type { CSSProperties } from 'react';
import { Link } from 'react-router-dom';
import ChatPanel from './ChatPanel';
import LessonList from './LessonList';
import Prose from './Prose';
import { useChat } from './useChat';
import { markPassage, useSelection } from './useSelection';
import type { Picked } from './useSelection';
import type { CourseLessons } from './useLesson';
import TopBar from '../TopBar/TopBar';

const SAME_LANGUAGE = 'Reply in the language the lesson is written in.';
const QUIZ_PROMPT = `Write one challenge question (multiple choice or short answer) that checks whether I understood this lesson. Do not reveal the answer until I have solved it. ${SAME_LANGUAGE}`;

interface LessonViewProps {
  course: CourseLessons;
  index: number;
  onDone: (id: string) => Promise<void>;
}

/* Lesson text often opens by repeating its own title. */
const withoutTitle = (content: string, title: string) => {
  const [, heading, rest] = content.match(/^\s*#{1,2}\s+(.+?)\s*#*\s*(?:\r?\n|$)([\s\S]*)$/) ?? [];
  return heading?.trim().toLowerCase() === title.trim().toLowerCase() ? rest : content;
};

/** Above the passage, or below it when there is no room. */
const besidePassage = ({ rect }: Picked): CSSProperties => ({
  left: Math.min(window.innerWidth - 100, Math.max(100, rect.left + rect.width / 2)),
  top: rect.top > 72 ? rect.top - 56 : rect.bottom + 12,
});

function LessonView({ course, index, onDone }: LessonViewProps) {
  const lesson = course.lessons[index];
  const following = course.lessons[index + 1];
  const unfinished = course.lessons.find((item) => !item.done);
  const [chatOpen, setChatOpen] = useState(false);
  const [saving, setSaving] = useState<'idle' | 'saving' | 'failed'>('idle');
  const text = useRef<HTMLDivElement>(null);
  const opener = useRef<HTMLButtonElement>(null);
  const menu = useRef<HTMLDetailsElement>(null);
  const chat = useChat(lesson.id);
  const { picked, clear } = useSelection(text);

  useEffect(() => () => markPassage(null), []);

  // Formulas too wide for the page scroll sideways; let the keyboard reach those.
  useEffect(() => {
    const area = text.current;
    if (!area) return;
    const update = () =>
      area.querySelectorAll<HTMLElement>('.katex-display').forEach((formula) => {
        if (formula.scrollWidth > formula.clientWidth) formula.tabIndex = 0;
        else formula.removeAttribute('tabindex');
      });
    const observer = new ResizeObserver(update);
    observer.observe(area);
    return () => observer.disconnect();
  }, []);

  const askAboutPassage = () => {
    if (!picked || chat.status === 'waiting') return;
    const { range } = picked;
    markPassage(range);
    chat.send({
      text: 'Help me with this part',
      quote: picked.text,
      prompt: `I want to ask about this part of the lesson: "${picked.text}". ${SAME_LANGUAGE}`,
    });
    clear();
    setChatOpen(true);
    // Opening the panel moves the text, so bring the passage back into view.
    requestAnimationFrame(() => {
      const { top } = range.getBoundingClientRect();
      const visible = window.innerHeight * (window.innerWidth > 900 ? 0.8 : 0.2);
      if (top < 0 || top > visible) window.scrollBy({ top: top - 24 });
    });
  };

  const startQuiz = () => {
    chat.send({ text: 'Quiz me on this lesson', prompt: QUIZ_PROMPT });
    setChatOpen(true);
  };

  const closeChat = () => {
    markPassage(null);
    setChatOpen(false);
    // The opener is only on the page once the panel has gone.
    requestAnimationFrame(() => opener.current?.focus({ preventScroll: true }));
  };

  const finish = async () => {
    setSaving('saving');
    try {
      await onDone(lesson.id);
      setSaving('idle');
    } catch {
      setSaving('failed');
    }
  };

  const upNext = following ?? (unfinished?.id !== lesson.id ? unfinished : undefined);

  return (
    <div className={`lesson${chatOpen ? ' has-chat' : ''}`}>
      <title>{`${lesson.title} | AcelAcademy`}</title>
      <div className="lesson-top">
        <TopBar />
        <section className="lesson-heading" aria-labelledby="lesson-title">
          <Link className="lesson-back" to="/dashboard">
            <svg viewBox="0 0 16 16" aria-hidden="true">
              <path d="M10 3.5 5.5 8l4.5 4.5" />
            </svg>
            Your courses
          </Link>
          <h1 id="lesson-title">{lesson.title}</h1>
          <p>
            {course.title && `${course.title}, `}
            {course.title ? 'lesson' : 'Lesson'} {index + 1} of {course.lessons.length}
          </p>
        </section>
      </div>

      <div className="lesson-page">
        <nav className="lesson-side" aria-label="Lessons in this course">
          <LessonList lessons={course.lessons} currentId={lesson.id} />
        </nav>
        <details className="lesson-menu" ref={menu}>
          <summary>
            All lessons
            <svg viewBox="0 0 16 16" aria-hidden="true">
              <path d="M3.5 6 8 10.5 12.5 6" />
            </svg>
          </summary>
          <LessonList
            lessons={course.lessons}
            currentId={lesson.id}
            onPick={() => menu.current?.removeAttribute('open')}
          />
        </details>

        <main className="lesson-main">
          <div className="prose" ref={text}>
            <Prose>{withoutTitle(lesson.content, lesson.title)}</Prose>
          </div>

          <section className="lesson-end" aria-label="Finish this lesson">
            <h2>{lesson.done ? 'Lesson done' : 'Think you’ve got it?'}</h2>
            <p>
              {!lesson.done
                ? 'Try one question from Acel, or mark the lesson as done.'
                : upNext
                  ? `Up next: ${upNext.title}`
                  : unfinished
                    ? 'Your progress is saved.'
                    : 'That was the last one. You’ve finished this course.'}
            </p>
            {saving === 'failed' && (
              <p className="lesson-error" role="alert">That didn’t save. Check your connection and try again.</p>
            )}
            <div className="lesson-actions">
              {!lesson.done ? (
                <button type="button" className="button is-primary" onClick={finish} disabled={saving === 'saving'}>
                  {saving === 'saving' ? 'Saving…' : 'Mark as done'}
                </button>
              ) : upNext ? (
                <Link className="button is-primary" to={`/module/${upNext.id}`}>Next lesson</Link>
              ) : (
                <Link className="button is-primary" to="/dashboard">Back to your courses</Link>
              )}
              <button type="button" className="button" onClick={startQuiz} disabled={chat.status === 'waiting'}>
                Quiz me
              </button>
            </div>
          </section>
        </main>
      </div>

      {picked && chat.status !== 'waiting' ? (
        <button
          type="button"
          className="ask-passage"
          style={besidePassage(picked)}
          onPointerDown={(event) => event.preventDefault()}
          onClick={askAboutPassage}
        >
          Ask Acel about this
        </button>
      ) : (
        !chatOpen && (
          <button type="button" className="ask-open" ref={opener} onClick={() => setChatOpen(true)}>
            Ask Acel
          </button>
        )
      )}

      {chatOpen && <ChatPanel chat={chat} onQuiz={startQuiz} onClose={closeChat} />}
    </div>
  );
}

export default LessonView;

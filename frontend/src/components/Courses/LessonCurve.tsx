import { Link } from 'react-router-dom';
import type { CSSProperties } from 'react';
import type { Lesson } from './useCourses';

/* Lessons plotted along y = x². Coordinates are percentages of the box. */
const at = (t: number) => ({ x: 5 + t * 88, y: 90 - t * t * 78 });

const path = (from: number, to: number) => {
  const steps = 40;
  let d = '';
  for (let i = 0; i <= steps; i++) {
    const { x, y } = at(from + ((to - from) * i) / steps);
    d += `${i ? 'L' : 'M'}${x.toFixed(2)} ${y.toFixed(2)}`;
  }
  return d;
};

function LessonCurve({ lessons, nextId }: { lessons: Lesson[]; nextId?: string }) {
  const last = lessons.length - 1;
  const nextIndex = lessons.findIndex((lesson) => lesson.id === nextId);
  const reached = nextIndex === -1 ? last : nextIndex;
  const t = (index: number) => (last > 0 ? index / last : 0.5);

  return (
    <nav className="curve" aria-label="Lessons in this course">
      <svg viewBox="0 0 100 100" preserveAspectRatio="none" aria-hidden="true">
        <path className="curve-axis" d="M0 90H100M5 100V40" />
        <path className="curve-ahead" d={path(0, 1)} />
        <path className="curve-done" d={path(0, t(reached))} />
      </svg>
      <ol style={{ '--count': lessons.length } as CSSProperties}>
        {lessons.map((lesson, index) => {
          const { x, y } = at(t(index));
          const isNext = lesson.id === nextId;
          const status = lesson.done ? 'done' : isNext ? 'next' : 'to do';
          return (
            <li key={lesson.id} style={{ left: `${x}%`, top: `${y}%` }}>
              <Link
                to={`/module/${lesson.id}`}
                className={`curve-point${lesson.done ? ' is-done' : ''}${isNext ? ' is-next' : ''}`}
                aria-label={`Lesson ${index + 1}, ${lesson.title}, ${status}`}
              >
                <span className="curve-dot">{index + 1}</span>
                <span className={`curve-title${t(index) < 0.45 ? ' opens-right' : ''}`}>{lesson.title}</span>
              </Link>
            </li>
          );
        })}
      </ol>
    </nav>
  );
}

export default LessonCurve;

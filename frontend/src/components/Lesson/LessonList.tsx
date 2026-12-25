import { Link } from 'react-router-dom';
import type { LessonItem } from './useLesson';

interface LessonListProps {
  lessons: LessonItem[];
  currentId: string;
  onPick?: () => void;
}

function LessonList({ lessons, currentId, onPick }: LessonListProps) {
  return (
    <ol className="lesson-list">
      {lessons.map((lesson, index) => (
        <li key={lesson.id}>
          <Link
            to={`/module/${lesson.id}`}
            className={lesson.done ? 'is-done' : undefined}
            aria-current={lesson.id === currentId ? 'page' : undefined}
            onClick={onPick}
          >
            <span className="lesson-dot" aria-hidden="true">{index + 1}</span>
            <span>
              {lesson.title}
              {lesson.done && <span className="visually-hidden">, done</span>}
            </span>
          </Link>
        </li>
      ))}
    </ol>
  );
}

export default LessonList;

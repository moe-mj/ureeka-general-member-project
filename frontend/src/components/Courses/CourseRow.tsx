import { Link } from 'react-router-dom';
import type { Course } from './useCourses';

function progressText({ lessons, doneCount, problem }: Course) {
  if (problem === 'lessons') return 'Lessons didn’t load';
  if (lessons.length === 0) return 'No lessons yet';
  if (problem === 'progress') return 'Progress didn’t load';
  if (doneCount === lessons.length) return 'Finished';
  return `${doneCount} of ${lessons.length} lessons done`;
}

function CourseRow({ course }: { course: Course }) {
  const { title, description, lessons, doneCount, next, problem } = course;
  const target = next ?? lessons[0];
  const action = !next ? 'Review' : doneCount > 0 ? 'Continue' : problem ? 'Open' : 'Start';

  return (
    <li className="course">
      <div className="course-main">
        <h3>{title}</h3>
        {description && <p className="course-about">{description}</p>}
      </div>
      <div className="course-progress">
        <p>{progressText(course)}</p>
        {lessons.length > 0 && !problem && (
          <div className="course-ticks" aria-hidden="true">
            {lessons.map((lesson) => (
              <span
                key={lesson.id}
                className={lesson.done ? 'is-done' : lesson.id === next?.id ? 'is-next' : undefined}
              />
            ))}
          </div>
        )}
      </div>
      {target && (
        <Link className="course-action" to={`/module/${target.id}`} aria-label={`${action} ${title}`}>
          {action}
        </Link>
      )}
      {lessons.length > 0 && (
        <details className="course-lessons">
          <summary>
            <svg viewBox="0 0 16 16" aria-hidden="true">
              <path d="m6 3.5 4.5 4.5L6 12.5" />
            </svg>
            All lessons
          </summary>
          <ol>
            {lessons.map((lesson) => (
              <li key={lesson.id}>
                <Link to={`/module/${lesson.id}`}>{lesson.title}</Link>
                {lesson.done && <span>Done</span>}
              </li>
            ))}
          </ol>
        </details>
      )}
    </li>
  );
}

export default CourseRow;

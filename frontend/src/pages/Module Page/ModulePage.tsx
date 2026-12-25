import { Link, useParams } from 'react-router-dom';
import LessonView from '../../components/Lesson/LessonView';
import { useLesson } from '../../components/Lesson/useLesson';
import TopBar from '../../components/TopBar/TopBar';
import './ModulePage.css';

function ModulePage() {
  const { moduleId = '' } = useParams<{ moduleId: string }>();
  const { course, index, failed, markDone, retry } = useLesson(moduleId);

  if (course) return <LessonView key={moduleId} course={course} index={index} onDone={markDone} />;

  return (
    <div className="lesson">
      <title>Lesson | AcelAcademy</title>
      <div className="lesson-top is-alone">
        <TopBar />
        {!failed && <p className="lesson-wait" role="status">Opening the lesson…</p>}
        {failed && (
          <div className="lesson-heading" role="alert">
            <h1>{failed === 'missing' ? 'This lesson isn’t here' : 'The lesson didn’t load'}</h1>
            <p>
              {failed === 'missing'
                ? 'It may have been moved or removed.'
                : 'Check your connection, then try again.'}
            </p>
            <div className="lesson-actions">
              {failed === 'network' && (
                <button type="button" className="button is-primary" onClick={retry}>Try again</button>
              )}
              <Link className={failed === 'missing' ? 'button is-primary' : 'button'} to="/dashboard">
                Back to your courses
              </Link>
            </div>
          </div>
        )}
      </div>
    </div>
  );
}

export default ModulePage;

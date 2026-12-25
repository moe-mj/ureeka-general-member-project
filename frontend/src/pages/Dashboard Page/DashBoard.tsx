import { useEffect } from 'react';
import { Link } from 'react-router-dom';
import TopBar from '../../components/TopBar/TopBar';
import CourseRow from '../../components/Courses/CourseRow';
import LessonCurve from '../../components/Courses/LessonCurve';
import { useCourses } from '../../components/Courses/useCourses';
import type { Course } from '../../components/Courses/useCourses';
import { loadLessonPage } from '../../lazyPages';
import './DashBoard.css';

/** The course to put in front: one already underway, then one not started. */
function pickLead(courses: Course[]) {
  const open = courses.filter((course) => course.next && !course.problem);
  return open.find((course) => course.doneCount > 0) ?? open[0];
}

function Lead({ courses }: { courses: Course[] }) {
  const lead = pickLead(courses);

  if (lead?.next) {
    const { title, lessons, doneCount, next } = lead;
    return (
      <section className="lead" aria-label="Next lesson">
        <div className="lead-text">
          <p className="lead-course">{title}</p>
          <h1>{next.title}</h1>
          <p className="lead-count">
            {doneCount === 0
              ? `First of ${lessons.length} ${lessons.length === 1 ? 'lesson' : 'lessons'}`
              : `${doneCount} of ${lessons.length} lessons done`}
          </p>
          <Link className="lead-action" to={`/module/${next.id}`}>
            {doneCount === 0 ? 'Start lesson' : 'Continue lesson'}
          </Link>
        </div>
        <LessonCurve lessons={lessons} nextId={next.id} />
      </section>
    );
  }

  const allLoaded = courses.every((course) => !course.problem);
  const finished = allLoaded && courses.find((course) => course.lessons.length > 0 && !course.next);
  if (finished) {
    return (
      <section className="lead" aria-label="Finished course">
        <div className="lead-text">
          <p className="lead-course">{finished.title}</p>
          <h1>You’ve finished every lesson</h1>
          <p className="lead-count">Open any point on the curve to go over it again.</p>
        </div>
        <LessonCurve lessons={finished.lessons} />
      </section>
    );
  }

  return (
    <div className="lead-text">
      <h1>Your courses</h1>
    </div>
  );
}

function Dashboard() {
  const { state, reload } = useCourses();
  const courses = state.status === 'ready' ? state.courses : [];

  // Fetch the lesson page once the courses are up, so opening one is instant.
  useEffect(() => {
    if (state.status === 'ready') loadLessonPage();
  }, [state.status]);

  return (
    <div className="dashboard">
      <title>Your courses | AcelAcademy</title>
      <div className="dashboard-top">
        <TopBar />
        {state.status === 'loading' && (
          <div className="lead-text" role="status">
            <p className="lead-wait">Opening your courses…</p>
          </div>
        )}
        {state.status === 'error' && (
          <div className="lead-text" role="alert">
            <h1>Your courses didn’t load</h1>
            <p className="lead-count">Check your connection, then try again. Your progress is saved.</p>
            <button type="button" className="lead-action" onClick={reload}>Try again</button>
          </div>
        )}
        {state.status === 'ready' && courses.length === 0 && (
          <div className="lead-text">
            <h1>No courses yet</h1>
            <p className="lead-count">New courses show up here as soon as they’re added.</p>
            <button type="button" className="lead-action" onClick={reload}>Check again</button>
          </div>
        )}
        {courses.length > 0 && <Lead courses={courses} />}
      </div>
      {courses.length > 0 && (
        <main className="dashboard-courses">
          <h2>All courses</h2>
          <ul>
            {courses.map((course) => (
              <CourseRow key={course.id} course={course} />
            ))}
          </ul>
        </main>
      )}
    </div>
  );
}

export default Dashboard;

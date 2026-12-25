import { useCallback, useEffect, useState } from 'react';
import { isAxiosError } from 'axios';
import api from '../../services/api';
import { useAuth } from '../../context/AuthContext';

export interface Lesson {
  id: string;
  title: string;
  done: boolean;
}

export interface Course {
  id: string;
  title: string;
  description: string | null;
  lessons: Lesson[];
  doneCount: number;
  /** First unfinished lesson in order, if there is one. */
  next: Lesson | undefined;
  /** Set when this course's lessons or progress could not be read. */
  problem: 'lessons' | 'progress' | null;
}

interface CourseRow {
  id: string;
  title: string;
  description: string | null;
}

interface ProgressRow {
  moduleId: string;
  isCompleted: boolean;
}

type State =
  | { status: 'loading' }
  | { status: 'error' }
  | { status: 'ready'; courses: Course[] };

const isUnauthorized = (error: unknown) => isAxiosError(error) && error.response?.status === 401;

async function loadCourse({ id, title, description }: CourseRow): Promise<Course> {
  const [modules, progress] = await Promise.allSettled([
    api.get<{ id: string; title: string }[]>(`/api/learning/${id}/modules`),
    api.get<ProgressRow[]>(`/api/progress/course/${id}`),
  ]);

  const rows = modules.status === 'fulfilled' ? modules.value.data : [];
  const finished = new Set(
    progress.status === 'fulfilled'
      ? progress.value.data.filter((row) => row.isCompleted).map((row) => row.moduleId)
      : [],
  );
  const lessons = rows.map((row) => ({ id: row.id, title: row.title, done: finished.has(row.id) }));

  return {
    id,
    title,
    description,
    lessons,
    doneCount: lessons.filter((lesson) => lesson.done).length,
    next: lessons.find((lesson) => !lesson.done),
    problem:
      modules.status === 'rejected' ? 'lessons' : progress.status === 'rejected' ? 'progress' : null,
  };
}

export function useCourses() {
  const { logout } = useAuth();
  const [state, setState] = useState<State>({ status: 'loading' });
  const [attempt, setAttempt] = useState(0);

  useEffect(() => {
    let cancelled = false;

    const load = async () => {
      try {
        const { data } = await api.get<CourseRow[]>('/api/learning');
        const courses = await Promise.all((Array.isArray(data) ? data : []).map(loadCourse));
        if (!cancelled) setState({ status: 'ready', courses });
      } catch (error) {
        if (cancelled) return;
        // Signing out sends the learner to the login page through UserGuard.
        if (isUnauthorized(error)) logout();
        else setState({ status: 'error' });
      }
    };

    load();
    return () => {
      cancelled = true;
    };
    // logout only clears the session, so a new identity must not refetch.
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, [attempt]);

  const reload = useCallback(() => {
    setState({ status: 'loading' });
    setAttempt((n) => n + 1);
  }, []);

  return { state, reload };
}

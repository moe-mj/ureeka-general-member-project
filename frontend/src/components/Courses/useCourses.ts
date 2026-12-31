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
}

type CourseRow = Pick<Course, 'id' | 'title' | 'description' | 'lessons'>;

type State =
  | { status: 'loading' }
  | { status: 'error' }
  | { status: 'ready'; courses: Course[] };

const isUnauthorized = (error: unknown) => isAxiosError(error) && error.response?.status === 401;

const withProgress = (course: CourseRow): Course => ({
  ...course,
  doneCount: course.lessons.filter((lesson) => lesson.done).length,
  next: course.lessons.find((lesson) => !lesson.done),
});

export function useCourses() {
  const { logout } = useAuth();
  const [state, setState] = useState<State>({ status: 'loading' });
  const [attempt, setAttempt] = useState(0);

  useEffect(() => {
    let cancelled = false;

    const load = async () => {
      try {
        const { data } = await api.get<CourseRow[]>('/api/learning/overview');
        if (!cancelled) setState({ status: 'ready', courses: data.map(withProgress) });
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

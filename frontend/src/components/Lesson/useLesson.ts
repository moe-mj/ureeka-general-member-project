import { useCallback, useEffect, useState } from 'react';
import { isAxiosError } from 'axios';
import api from '../../services/api';
import { useAuth } from '../../context/AuthContext';

export interface LessonItem {
  id: string;
  title: string;
  content: string;
  done: boolean;
}

export interface CourseLessons {
  title: string;
  lessons: LessonItem[];
}

interface ModuleRow {
  id: string;
  title: string;
  content: string;
  courseId: string;
}

interface ProgressRow {
  moduleId: string;
  isCompleted: boolean;
}

type Failure = { id: string; kind: 'missing' | 'network' };

const statusOf = (error: unknown) => (isAxiosError(error) ? error.response?.status : undefined);

async function loadCourseOf(moduleId: string): Promise<CourseLessons> {
  const { data: opened } = await api.get<ModuleRow>(`/api/learning/module/${moduleId}`);
  const [modules, progress, course] = await Promise.allSettled([
    api.get<ModuleRow[]>(`/api/learning/${opened.courseId}/modules`),
    api.get<ProgressRow[]>(`/api/progress/course/${opened.courseId}`),
    api.get<{ title: string }>(`/api/learning/${opened.courseId}`),
  ]);

  const listed = modules.status === 'fulfilled' ? modules.value.data : [];
  const rows = listed.some((row) => row.id === opened.id) ? listed : [opened];
  const finished = new Set(
    progress.status === 'fulfilled'
      ? progress.value.data.filter((row) => row.isCompleted).map((row) => row.moduleId)
      : [],
  );

  return {
    title: course.status === 'fulfilled' ? course.value.data.title : '',
    lessons: rows.map(({ id, title, content }) => ({ id, title, content, done: finished.has(id) })),
  };
}

/** The whole course is kept, so moving between its lessons needs no request. */
export function useLesson(moduleId: string) {
  const { logout } = useAuth();
  const [course, setCourse] = useState<CourseLessons | null>(null);
  const [failure, setFailure] = useState<Failure | null>(null);

  const index = course?.lessons.findIndex((lesson) => lesson.id === moduleId) ?? -1;
  const found = index !== -1;
  const failed = failure?.id === moduleId ? failure.kind : null;
  const mustLoad = !found && !failed;

  useEffect(() => {
    if (!mustLoad) return;
    let cancelled = false;

    loadCourseOf(moduleId)
      .then((loaded) => {
        if (!cancelled) setCourse(loaded);
      })
      .catch((error) => {
        if (cancelled) return;
        if (statusOf(error) === 401) logout();
        else setFailure({ id: moduleId, kind: statusOf(error) === 404 ? 'missing' : 'network' });
      });

    return () => {
      cancelled = true;
    };
    // logout only clears the session, so a new identity must not refetch.
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, [moduleId, mustLoad]);

  const markDone = useCallback(async (id: string) => {
    await api.post(`/api/progress/module/${id}/complete`);
    setCourse((current) =>
      current && {
        ...current,
        lessons: current.lessons.map((lesson) => (lesson.id === id ? { ...lesson, done: true } : lesson)),
      },
    );
  }, []);

  const retry = useCallback(() => setFailure(null), []);

  return { course: found ? course : null, index, failed, markDone, retry };
}

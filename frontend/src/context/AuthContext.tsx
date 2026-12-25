import React, { createContext, useCallback, useState, useContext, useEffect, type ReactNode } from 'react';
import { isAxiosError } from 'axios';
import api from '../services/api';
import PageLoader from '../components/Loader/PageLoader';

interface User {
  id: string;
  name: string;
  email: string;
}

interface AuthContextType {
  user: User | null;
  loading: boolean;
  login: (email: string, password: string) => Promise<void>;
  register: (name: string, email: string, password: string) => Promise<void>;
  logout: () => void;
}

// The API sends one message or, for validation errors, a list of them.
const messageFrom = (error: unknown, fallback: string) => {
  if (!isAxiosError(error)) return fallback;
  if (!error.response) return 'Can’t reach the server. Check your connection and try again.';
  const message = error.response.data?.message;
  return (Array.isArray(message) ? message.join('. ') : message) || fallback;
};

const AuthContext = createContext<AuthContextType | undefined>(undefined);

export const AuthProvider: React.FC<{ children: ReactNode }> = ({ children }) => {
  const [user, setUser] = useState<User | null>(null);
  const [loading, setLoading] = useState(() => localStorage.getItem('token') !== null);

  const [unreachable, setUnreachable] = useState(false);

  const checkSession = useCallback(() => {
    if (!localStorage.getItem('token')) return;

    api.get('/api/auth/user')
      .then(response => {
        setUser(response.data);
      })
      .catch((error) => {
        // Only a rejected token ends the session. A dropped connection or a server error doesn't.
        if (isAxiosError(error) && error.response?.status === 401) localStorage.removeItem('token');
        else setUnreachable(true);
      })
      .finally(() => setLoading(false));
  }, []);

  useEffect(checkSession, [checkSession]);

  const retry = () => {
    setUnreachable(false);
    setLoading(true);
    checkSession();
  };

  const register = async (name: string, email: string, password: string) => {
    try {
      await api.post('/api/auth/register', { name, email, password });
    } catch (error) {
      throw new Error(messageFrom(error, 'Registration failed'), { cause: error });
    }
  };

  const login = async (email: string, password: string) => {
    try {
      const response = await api.post('/api/auth/login', { email, password });
      const { accessToken, userFinal } = response.data;
      if (accessToken) {
        localStorage.setItem('token', accessToken);
        setUser(userFinal);
      }
    } catch (error) {
      throw new Error(messageFrom(error, 'Login failed'), { cause: error });
    }
  };

  const logout = () => {
    localStorage.removeItem('token');
    setUser(null);
  };

  const value = { user, loading, login, register, logout };

  return <AuthContext.Provider value={value}>{unreachable ? <PageLoader onRetry={retry} /> : children}</AuthContext.Provider>;
};

export const useAuth = (): AuthContextType => {
  const context = useContext(AuthContext);
  if (!context) {
    throw new Error('useAuth must be used within AuthProvider');
  }
  return context;
};
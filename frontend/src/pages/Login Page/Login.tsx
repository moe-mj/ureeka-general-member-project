import { useState } from 'react';
import type { FormEvent } from 'react';
import { useNavigate, useLocation, Link } from 'react-router-dom';
import { useAuth } from '../../context/AuthContext';
import Field from '../../components/Auth/Field';

function Login() {
  const location = useLocation();
  const registeredEmail: string = location.state?.registeredEmail ?? '';
  const [email, setEmail] = useState(registeredEmail);
  const [password, setPassword] = useState('');
  const [error, setError] = useState('');
  const [loading, setLoading] = useState(false);
  const navigate = useNavigate();
  const { login } = useAuth();

  const handleSubmit = async (e: FormEvent) => {
    e.preventDefault();
    setError('');
    setLoading(true);
    try {
      await login(email, password);
      navigate('/dashboard');
    } catch (err) {
      setError(err instanceof Error ? err.message : 'Login failed');
    } finally {
      setLoading(false);
    }
  };

  return (
    <form className="auth-form" onSubmit={handleSubmit}>
      <title>Log in | AcelAcademy</title>
      <h1>Log in</h1>
      {registeredEmail && !error && (
        <p className="auth-note" role="status">Account created. Log in to start learning.</p>
      )}
      {error && <p className="auth-note is-error" role="alert">{error}</p>}
      <Field
        label="Email"
        type="email"
        name="email"
        autoComplete="email"
        spellCheck={false}
        value={email}
        onValue={setEmail}
        required
      />
      <Field
        label="Password"
        type="password"
        name="password"
        autoComplete="current-password"
        value={password}
        onValue={setPassword}
        required
      />
      <button type="submit" className="auth-submit" disabled={loading}>
        {loading ? 'Logging in…' : 'Log in'}
      </button>
      <p className="auth-switch">
        New here? <Link to="/register">Create an account</Link>
      </p>
    </form>
  );
}

export default Login;

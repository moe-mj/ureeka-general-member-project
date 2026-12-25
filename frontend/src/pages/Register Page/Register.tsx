import { useState } from 'react';
import type { FormEvent } from 'react';
import { useNavigate, Link } from 'react-router-dom';
import { useAuth } from '../../context/AuthContext';
import Field from '../../components/Auth/Field';

function Register() {
  const [name, setName] = useState('');
  const [email, setEmail] = useState('');
  const [password, setPassword] = useState('');
  const [confirmPassword, setConfirmPassword] = useState('');
  const [error, setError] = useState('');
  const [loading, setLoading] = useState(false);
  const navigate = useNavigate();
  const { register } = useAuth();

  const handleSubmit = async (e: FormEvent) => {
    e.preventDefault();
    setError('');
    if (password.length < 6) {
      setError('Use at least 6 characters for your password');
      return;
    }
    if (password !== confirmPassword) {
      setError('The two passwords don’t match');
      return;
    }
    setLoading(true);
    try {
      await register(name, email, password);
      navigate('/', { state: { registeredEmail: email } });
    } catch (err) {
      setError(err instanceof Error ? err.message : 'Registration failed');
    } finally {
      setLoading(false);
    }
  };

  return (
    <form className="auth-form" onSubmit={handleSubmit}>
      <title>Create an account | AcelAcademy</title>
      <h1>Create an account</h1>
      {error && <p className="auth-note is-error" role="alert">{error}</p>}
      <Field label="Name" name="name" autoComplete="name" value={name} onValue={setName} required />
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
        hint="At least 6 characters"
        type="password"
        name="password"
        autoComplete="new-password"
        value={password}
        onValue={setPassword}
        required
      />
      <Field
        label="Repeat password"
        type="password"
        name="confirm-password"
        autoComplete="new-password"
        value={confirmPassword}
        onValue={setConfirmPassword}
        required
      />
      <button type="submit" className="auth-submit" disabled={loading}>
        {loading ? 'Creating account…' : 'Create account'}
      </button>
      <p className="auth-switch">
        Already have an account? <Link to="/">Log in</Link>
      </p>
    </form>
  );
}

export default Register;

import { Link } from 'react-router-dom';
import { useAuth } from '../../context/AuthContext';
import Brand from '../Brand/Brand';
import './TopBar.css';

function TopBar() {
  const { user, logout } = useAuth();

  return (
    <header className="topbar">
      <Link to="/dashboard" aria-label="AcelAcademy, your courses">
        <Brand />
      </Link>
      <div className="topbar-user">
        <span className="topbar-name">{user?.name}</span>
        <button type="button" onClick={logout}>Log out</button>
      </div>
    </header>
  );
}

export default TopBar;

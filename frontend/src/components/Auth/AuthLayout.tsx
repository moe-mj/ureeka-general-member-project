import { Outlet } from 'react-router-dom';
import Brand from '../Brand/Brand';
import SlopeStage from './SlopeStage';
import './Auth.css';

function AuthLayout() {
  return (
    <div className="auth">
      <section className="stage" aria-label="Try a question">
        <SlopeStage />
        <div className="stage-intro">
          <Brand />
          <p className="stage-headline">
            Ask Acel a question. <br />
            You’ll get one back.
          </p>
        </div>
      </section>
      <main className="auth-side">
        <Outlet />
      </main>
    </div>
  );
}

export default AuthLayout;

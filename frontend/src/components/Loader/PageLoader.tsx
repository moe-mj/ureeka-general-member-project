import Brand from '../Brand/Brand';
import './PageLoader.css';

function PageLoader() {
  return (
    <div className="page-loader" role="status">
      <Brand />
      <span className="page-loader-text">Loading…</span>
    </div>
  );
}

export default PageLoader;

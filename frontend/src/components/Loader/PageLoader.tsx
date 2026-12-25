import Brand from '../Brand/Brand';
import './PageLoader.css';

// With onRetry it says the server can't be reached instead of loading.
function PageLoader({ onRetry }: { onRetry?: () => void }) {
  return (
    <div className="page-loader" role="status">
      <Brand />
      <span className="page-loader-text">
        {onRetry ? 'Can’t reach the server. Check your connection and try again.' : 'Loading…'}
      </span>
      {onRetry && <button type="button" className="page-loader-retry" onClick={onRetry}>Try again</button>}
    </div>
  );
}

export default PageLoader;

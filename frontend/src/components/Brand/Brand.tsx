import './Brand.css';

function Brand() {
  return (
    <span className="brand" translate="no">
      <svg className="brand-mark" viewBox="0 0 32 32" aria-hidden="true">
        <rect width="32" height="32" rx="7" fill="var(--ink)" />
        <path d="M6 24.5C15 24.5 21 18 24.5 6" fill="none" stroke="var(--marker)" strokeWidth="3.2" strokeLinecap="round" />
        <path d="M9.5 28 27 13.5" fill="none" stroke="#fff" strokeWidth="2.2" strokeLinecap="round" />
      </svg>
      AcelAcademy
    </span>
  );
}

export default Brand;

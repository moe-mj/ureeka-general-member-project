import { useEffect, useLayoutEffect, useRef, useState } from 'react';
import type { CSSProperties, KeyboardEvent, PointerEvent } from 'react';

/* The curve is y = x²/4. P stays at x = 2; the learner drags Q. */
const P = 2;
const Q_MIN = 0;
const Q_MAX = 4.7;
const Q_START = 4.2;
const LEFT = 0.7; // least paper left of the y axis, in units
const RIGHT = 6.95; // units kept right of it; extra width goes to the left, under the headline
const ABOVE = 6.6; // units of paper over the x axis
const ASK_ROOM = 124; // px under the axis for Acel's question, when it sits on the graph

const f = (x: number) => (x * x) / 4;
const slopeTo = (q: number) => (q + P) / 4; // stays defined when Q sits on P
const clamp = (x: number) => Math.min(Q_MAX, Math.max(Q_MIN, x));
const snap = (x: number) => (Math.abs(x - P) < 0.08 ? P : x);

function questionFor(q: number) {
  const gap = Math.abs(q - P);
  if (gap === 0) return 'Two points became one. So what is the line’s slope measuring now?';
  if (gap < 0.7) return 'Almost there. What do you expect when Q lands exactly on P?';
  if (gap < 1.5) return 'The slope is settling toward a number. Which one would you guess?';
  return 'Drag Q along the curve toward P. What happens to the red line?';
}

function SlopeStage() {
  const box = useRef<HTMLDivElement>(null);
  const frame = useRef(0);
  const [size, setSize] = useState({ w: 0, h: 0 });
  const [q, setQ] = useState(Q_START);
  const [dragging, setDragging] = useState(false);

  useLayoutEffect(() => {
    const el = box.current;
    if (!el) return;
    const measure = () => setSize({ w: el.clientWidth, h: el.clientHeight });
    measure();
    const observer = new ResizeObserver(measure);
    observer.observe(el);
    return () => observer.disconnect();
  }, []);

  // One slide along the curve on load, to show that Q moves.
  useEffect(() => {
    if (window.matchMedia('(prefers-reduced-motion: reduce)').matches) return;
    let start = 0;
    const from = 2.9;
    const step = (now: number) => {
      start ||= now;
      const t = Math.min(1, (now - start) / 1100);
      setQ(from + (Q_START - from) * (1 - (1 - t) ** 3));
      if (t < 1) frame.current = requestAnimationFrame(step);
    };
    frame.current = requestAnimationFrame(step);
    return () => cancelAnimationFrame(frame.current);
  }, []);

  const { w, h } = size;
  const onGraph = h >= 560; // in the stacked layout the question has its own strip
  const unit = Math.min(w / 7.2, onGraph ? (h - ASK_ROOM) / ABOVE : h / 7.4);
  const below = onGraph ? ASK_ROOM : 0.8 * unit;
  const left = unit ? Math.max(LEFT, w / unit - RIGHT) : LEFT;
  const px = (x: number) => (x + left) * unit;
  const py = (y: number) => h - below - y * unit;

  const slope = slopeTo(q);
  const line = (x: number) => f(P) + slope * (x - P);

  let curve = '';
  let grid = '';
  if (unit) {
    for (let x = -LEFT; x <= 6.4; x += 0.1) {
      curve += `${curve ? 'L' : 'M'}${px(x).toFixed(1)} ${py(f(x)).toFixed(1)}`;
    }
    for (let x = px(0) % (unit / 2); x < w; x += unit / 2) grid += `M${x} 0V${h}`;
    for (let y = py(0) % (unit / 2); y < h; y += unit / 2) grid += `M0 ${y}H${w}`;
  }

  const moveTo = (event: PointerEvent) => {
    const rect = box.current!.getBoundingClientRect();
    setQ(snap(clamp((event.clientX - rect.left) / unit - left)));
  };

  const onPointerDown = (event: PointerEvent<SVGGElement>) => {
    cancelAnimationFrame(frame.current);
    event.currentTarget.setPointerCapture(event.pointerId);
    setDragging(true);
  };

  const onKeyDown = (event: KeyboardEvent) => {
    const steps: Record<string, number> = {
      ArrowLeft: q - 0.1,
      ArrowDown: q - 0.1,
      ArrowRight: q + 0.1,
      ArrowUp: q + 0.1,
      Home: Q_MIN,
      End: Q_MAX,
    };
    if (!(event.key in steps)) return;
    event.preventDefault();
    cancelAnimationFrame(frame.current);
    setQ(clamp(Math.round(steps[event.key] * 10) / 10));
  };

  const landed = q === P;
  const askLeft = Math.max(px(P) + 112, w - 380);

  return (
    <>
      <div className="stage-graph" ref={box}>
        {unit > 0 && (
          <>
            <svg width={w} height={h} role="group" aria-label="Curve y = x²/4 with a line through points P and Q">
              <path className="stage-grid" d={grid} />
              <path className="stage-axis" d={`M0 ${py(0)}H${w}M${px(0)} ${h}V${py(2.8)}`} />
              <path className="stage-curve" d={curve} />
              <line
                className="stage-line"
                x1={0}
                y1={py(line(-left))}
                x2={w}
                y2={py(line(w / unit - left))}
              />
              <circle className="stage-p" cx={px(P)} cy={py(f(P))} r="8" />
              <text className="stage-name" x={px(P) - 24} y={py(f(P)) - 24} textAnchor="end">P</text>
              <g
                className={`stage-q${dragging ? ' is-dragging' : ''}`}
                transform={`translate(${px(q)} ${py(f(q))})`}
                role="slider"
                tabIndex={0}
                aria-label="Point Q"
                aria-valuemin={Q_MIN}
                aria-valuemax={Q_MAX}
                aria-valuenow={Number(q.toFixed(2))}
                aria-valuetext={`x ${q.toFixed(1)}, slope ${slope.toFixed(2)}`}
                onPointerDown={onPointerDown}
                onPointerMove={(event) => dragging && moveTo(event)}
                onPointerUp={() => setDragging(false)}
                onPointerCancel={() => setDragging(false)}
                onKeyDown={onKeyDown}
              >
                <circle className="stage-q-hit" r="30" />
                <circle className="stage-q-dot" r="16" />
                <text className="stage-q-name" textAnchor="middle" dy="5.5">Q</text>
              </g>
            </svg>
            <p
              className="stage-slope"
              style={{ transform: `translate(${Math.min(px(q) + 28, w - 88)}px, ${Math.min(py(f(q)) + 4, h - 60)}px)` }}
              aria-hidden="true"
            >
              Slope <strong>{slope.toFixed(2)}</strong>
            </p>
          </>
        )}
      </div>
      <div className="stage-ask" style={{ '--ask-left': `${askLeft}px` } as CSSProperties} aria-live="polite">
        <span className="stage-ask-name">Acel asks</span>
        <p key={questionFor(q)} className={landed ? 'stage-question is-landed' : 'stage-question'}>
          {questionFor(q)}
        </p>
      </div>
    </>
  );
}

export default SlopeStage;

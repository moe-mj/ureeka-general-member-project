import { useCallback, useEffect, useState } from 'react';
import type { RefObject } from 'react';

export interface Picked {
  text: string;
  range: Range;
  rect: DOMRect;
}

const MAX_LENGTH = 1500;

/* KaTeX puts every formula in the page twice, so its plain text is garbled.
   Take whole formulas and read them back as the LaTeX they came from. */
function read(range: Range) {
  const wide = range.cloneRange();
  const formulaAt = (node: Node) =>
    (node instanceof Element ? node : node.parentElement)?.closest('.katex');
  const first = formulaAt(wide.startContainer);
  const last = formulaAt(wide.endContainer);
  if (first) wide.setStartBefore(first);
  if (last) wide.setEndAfter(last);

  const holder = document.createElement('div');
  holder.append(wide.cloneContents());
  holder.querySelectorAll('.katex').forEach((formula) => {
    const tex = formula.querySelector('annotation')?.textContent ?? '';
    formula.replaceWith(tex ? `$${tex}$` : '');
  });
  const text = (holder.textContent ?? '').replace(/\s+/g, ' ').trim();
  return { text: text.slice(0, MAX_LENGTH), range: wide };
}

/** Text the learner has highlighted inside `area`, by mouse, touch or keyboard. */
export function useSelection(area: RefObject<HTMLElement | null>) {
  const [picked, setPicked] = useState<Picked | null>(null);

  useEffect(() => {
    let timer = 0;
    let pressing = false;

    const update = () => {
      const selection = window.getSelection();
      const range = selection?.rangeCount ? selection.getRangeAt(0) : null;
      if (!range || range.collapsed || !area.current?.contains(range.commonAncestorContainer)) {
        setPicked(null);
        return;
      }
      const passage = read(range);
      setPicked(passage.text ? { ...passage, rect: range.getBoundingClientRect() } : null);
    };

    const onChange = () => {
      window.clearTimeout(timer);
      if (!pressing) timer = window.setTimeout(update, 180);
    };
    const onDown = (event: PointerEvent) => {
      pressing = event.pointerType === 'mouse';
    };
    const onUp = () => {
      pressing = false;
      onChange();
    };
    const onScroll = () =>
      setPicked((now) => now && { ...now, rect: now.range.getBoundingClientRect() });

    document.addEventListener('selectionchange', onChange);
    document.addEventListener('pointerdown', onDown);
    document.addEventListener('pointerup', onUp);
    window.addEventListener('scroll', onScroll, { passive: true });
    window.addEventListener('resize', onScroll);
    return () => {
      window.clearTimeout(timer);
      document.removeEventListener('selectionchange', onChange);
      document.removeEventListener('pointerdown', onDown);
      document.removeEventListener('pointerup', onUp);
      window.removeEventListener('scroll', onScroll);
      window.removeEventListener('resize', onScroll);
    };
  }, [area]);

  const clear = useCallback(() => {
    window.getSelection()?.removeAllRanges();
    setPicked(null);
  }, []);

  return { picked, clear };
}

/** Keeps a passage marked in the page without touching its markup. */
export function markPassage(range: Range | null) {
  if (typeof Highlight === 'undefined' || !CSS.highlights) return;
  if (range) CSS.highlights.set('asked', new Highlight(range));
  else CSS.highlights.delete('asked');
}

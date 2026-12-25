import { memo } from 'react';
import ReactMarkdown from 'react-markdown';
import remarkMath from 'remark-math';
import rehypeKatex from 'rehype-katex';
import 'katex/dist/katex.min.css';

/* The page already has its h1, so headings in the text start one level down. */
const components = { h1: 'h2' } as const;

/* remark-math only sets a formula large when its $$ marks have their own lines. */
const spreadFormulas = (text: string) =>
  text.replace(/^([ \t]*)\$\$([^$\n]+)\$\$[ \t]*$/gm, (_, indent, tex) => `${indent}$$\n${indent}${tex}\n${indent}$$`);

const Prose = memo(function Prose({ children }: { children: string }) {
  return (
    <ReactMarkdown remarkPlugins={[remarkMath]} rehypePlugins={[rehypeKatex]} components={components}>
      {spreadFormulas(children)}
    </ReactMarkdown>
  );
});

export default Prose;

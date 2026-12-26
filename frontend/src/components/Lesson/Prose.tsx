import { memo } from 'react';
import ReactMarkdown from 'react-markdown';
import remarkMath from 'remark-math';
import rehypeKatex from 'rehype-katex';
import 'katex/dist/katex.min.css';

/* Only our own figures are loaded: a picture address in a chat reply could point anywhere.
   All of them are 640 x 360, so their space is kept while they load. */
function Figure({ src, alt }: { src?: string; alt?: string }) {
  if (typeof src !== 'string' || !src.startsWith('/diagrams/')) return <>{alt}</>;
  return <img src={src} alt={alt ?? ''} width={640} height={360} decoding="async" />;
}

/* The page already has its h1, so headings in the text start one level down. */
const components = { h1: 'h2', img: Figure } as const;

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

# AcelAcademy frontend

React 19, TypeScript and Vite. See the [main README](../README.md) for setup.

## Where things are

| Path | What it holds |
| --- | --- |
| `src/index.css` | Design tokens: colours, fonts and easing |
| `src/components/Auth` | Login and register layout, and the draggable slope problem |
| `src/components/Courses` | Dashboard data, the lesson curve and the course rows |
| `src/components/Lesson` | Reading page, highlight to ask, and the chat with Acel |
| `src/lazyPages.ts` | Pages that load separately from the first screen |

## Design rules

- Marker yellow is for highlights and the page band, ink navy for text and main buttons, pencil red only for "you are here".
- Acel's words always sit on ink navy.
- Fonts are Funnel Display for headings and Funnel Sans for text, both self-hosted.

## Security headers

`vercel.json` sets a Content Security Policy. A new external script, font or stylesheet has to be allowed there first.

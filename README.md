# NovaTech Studio — Front-End Web Performance Optimization

**Author:** Roshni Sinha  
**Project:** Front-End Performance Analysis & Optimization  

## Directory Structure

- `before/` — Baseline unoptimized web page (render-blocking CSS/JS, synchronous main-thread blocking script, unminified assets, uncompressed high-res PNGs without `width`/`height` or `loading="lazy"`, redundant DOM wrapper nodes, `Cache-Control: no-store`).
- `after/` — Optimized web page (WebP images with 96.5% payload reduction, explicit dimensions, `loading="lazy"` & `fetchpriority="high"`, critical inline CSS + async stylesheet preload, deferred & code-split ES modules, flattened DOM, `content-visibility: auto`, Service Worker caching, and immutable `Cache-Control` headers).
- `audits/` — Raw Google Lighthouse JSON and HTML audit reports (`baseline.report.*` and `optimized.report.*`).
- `build.js` — Node.js asset minification script (`app.css` -> `app.min.css`, `app.js` -> `app.min.js`, `newsletter.js` -> `newsletter.min.js`).
- `server.js` — Local HTTP static server supporting `before` and `after` modes with realistic `Cache-Control` headers.
- `PERFORMANCE_REPORT.md` — Detailed Markdown performance report.

## Running Locally

```bash
# Serve baseline version (http://127.0.0.1:4173)
node server.js before 4173

# Minify assets and serve optimized version (http://127.0.0.1:4174)
node build.js
node server.js after 4174
```

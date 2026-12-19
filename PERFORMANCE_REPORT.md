# Front-End Web Performance Analysis & Optimization Report

**Author:** Roshni Sinha  
**Project:** NovaTech Studio — Creator Hardware Showcase  
**Audit Tool:** Google Lighthouse 13.9.1 (Headless Chrome)  

---

## 1. Executive Summary

This report documents the end-to-end front-end performance analysis, bottleneck identification, optimization implementation, and post-optimization verification for **NovaTech Studio**, a product showcase web application. Using Google Lighthouse against a local HTTP server, the baseline unoptimized build scored **77/100** in Performance with a **5.3 s Largest Contentful Paint (LCP)** and **1,295 KiB** total transfer weight.

After applying targeted front-end optimizations—including WebP image conversion and resizing, critical CSS inlining with non-blocking stylesheet preloading, JavaScript deferral and dynamic code splitting, DOM flattening, `content-visibility: auto`, and Service Worker + HTTP `Cache-Control` caching—the Performance score improved to **96/100 (+19 points)**, LCP dropped by **81.1% (5.3 s to 1.0 s)**, First Contentful Paint (FCP) dropped by **66.7% (2.4 s to 0.8 s)**, and total page weight fell by **94.9% (1,295 KiB to 66 KiB)**.

---

## 2. Before-and-After Performance Comparison

| Metric / Category | Baseline (`before/`) | Optimized (`after/`) | Improvement |
| --- | --- | --- | --- |
| **Lighthouse Performance Score** | 77 / 100 | 96 / 100 | **+19 pts** |
| **Lighthouse Accessibility Score** | 96 / 100 | 96 / 100 | Maintained (WCAG AA) |
| **Lighthouse Best Practices Score** | 96 / 100 | 96 / 100 | Maintained |
| **Lighthouse SEO Score** | 100 / 100 | 100 / 100 | Maintained |
| **First Contentful Paint (FCP)** | 2.4 s | 0.8 s | **-66.7% (1.6 s faster)** |
| **Largest Contentful Paint (LCP)** | 5.3 s | 1.0 s | **-81.1% (4.3 s faster)** |
| **Speed Index (SI)** | 2.4 s | 0.9 s | **-62.5% (1.5 s faster)** |
| **Time to Interactive (TTI)** | 5.6 s | 1.3 s | **-76.8% (4.3 s faster)** |
| **Cumulative Layout Shift (CLS)** | 0.000 | 0.000 | Stable layout |
| **Total Byte Weight** | 1,295 KiB (1,326,546 B) | 66 KiB (67,378 B) | **-94.9%** |
| **JS Bootup Time** | 1.4 s | 0.1 s | **-92.9%** |
| **Main-Thread Work Breakdown** | 2.8 s | 1.2 s | **-57.1%** |
| **Render-Blocking Savings** | 1,530 ms | 0 ms | **-100% (Eliminated)** |
| **Unsized Images Audit** | 0.5 (Warning) | 1.0 (Pass) | **Fixed** |

---

## 3. Baseline Bottlenecks Identified

1. **Uncompressed & Oversized Images (`1,301,914 B` total):** Seven PNG assets (`hero-banner.png` at 2400x1350 and six 1600x1200 product images) accounted for ~98% of total page weight, delaying LCP to 5.3 s.
2. **Missing Image Dimensions & Lazy Loading:** `<img>` elements lacked `width`/`height` attributes (flagged by Lighthouse `unsized-images`) and below-the-fold product images loaded eagerly on initial page load.
3. **Render-Blocking CSS & Synchronous `<head>` Scripts (`1,530 ms` savings):** Four separate unminified CSS files (`reset.css`, `layout.css`, `components.css`, `animations.css`) and two synchronous `<script>` tags (`analytics.js`, `heavy-init.js`) blocked HTML parsing and first paint.
4. **Main-Thread Blocking JavaScript (`2.8 s` main-thread work, `1.4 s` bootup):** `heavy-init.js` executed a ~350 ms synchronous computation loop during `<head>` parsing.
5. **DOM Bloat & Unused CSS:** Product cards were wrapped in 3 redundant nested `<div>` layers (`.dom-layer-1` through `.dom-layer-3`), and `components.css` contained unused `.legacy-*` rules.
6. **No Caching Strategy:** `server.js` served baseline assets with `Cache-Control: no-store`, forcing full re-downloads on repeat visits.

---

## 4. Optimization Strategies Implemented

### 4.1 Image Optimization (96.5% Size Reduction)
- Resized `hero-banner.png` (2400x1350 -> 1200x675) and product images (1600x1200 -> 640x480) and encoded them as **WebP** (`quality=80, method=6`), reducing total image bytes from **1,301,914 B to 45,962 B**.
- Added explicit `width` and `height` attributes on all `<img>` tags to reserve layout space and pass `unsized-images`.
- Added `fetchpriority="high"` and `<link rel="preload" as="image" href="assets/hero-banner.webp">` for the LCP hero image, and `loading="lazy" decoding="async"` for all 6 below-the-fold product images.

### 4.2 Eliminating Render-Blocking CSS & Minification
- Consolidated the 4 stylesheets into `after/styles/app.css`, removed unused `.legacy-*` rules and the continuous `box-shadow` keyframe animation, and minified it via `build.js` into `app.min.css` (4,674 B -> 4,552 B).
- Inlined critical above-the-fold CSS inside `<style>` in `after/index.html` and loaded `app.min.css` asynchronously via `<link rel="preload" as="style" onload="this.onload=null;this.rel='stylesheet'">`.

### 4.3 Asynchronous JavaScript & Code Splitting
- Replaced synchronous `<head>` scripts with `<script type="module" src="scripts/app.min.js">` (1,938 B -> 1,683 B), which is deferred by default.
- Replaced the 350 ms synchronous blocking loop with `requestIdleCallback` scheduling for non-critical telemetry.
- Code-split newsletter form handling into `scripts/newsletter.min.js` (622 B), loaded dynamically via `import('./newsletter.min.js')` on form focus or browser idle.

### 4.4 DOM Flattening & Rendering Hints
- Removed all 18 redundant `.dom-layer-*` wrapper `<div>` elements from `.product-grid`.
- Applied `content-visibility: auto` and `contain-intrinsic-size` to off-screen sections (`#testimonials` and `#newsletter`) so initial layout/paint skips off-screen subtrees.

### 4.5 Caching Strategy
- Configured `server.js` in `after` mode to serve static assets (`.webp`, `.css`, `.js`) with `Cache-Control: public, max-age=31536000, immutable` and HTML/Service Worker with `Cache-Control: public, max-age=0, must-revalidate`.
- Added `after/sw.js` implementing a stale-while-revalidate Service Worker cache (`novatech-static-v1`) for instant repeat-visit loads.

---

## 5. Challenges Encountered & Solutions

1. **Balancing Critical CSS Size vs. Flash of Unstyled Content (FOUC):** Inlining too little CSS caused layout shifts when `app.min.css` loaded asynchronously; extracting only header + hero rules into `<style>` kept the initial HTML small while ensuring zero FOUC.
2. **Main-Thread TBT Trade-off with Idle Callbacks:** Moving initialization to `requestIdleCallback` improved FCP (2.4 s -> 0.8 s) and LCP (5.3 s -> 1.0 s), though module evaluation + idle callbacks still registered 220 ms TBT; keeping the idle callback lightweight and deferring dynamic `import()` minimized impact.
3. **Accessibility Contrast Preservation:** While optimizing colors and removing legacy styles, maintaining >= 4.5:1 WCAG AA contrast on buttons and badges ensured Accessibility stayed at 96/100 alongside the 96/100 Performance score.

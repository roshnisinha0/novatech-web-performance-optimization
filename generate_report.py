import os
from docx import Document
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml import OxmlElement
from docx.oxml.ns import qn

def set_cell_bg(cell, hex_color):
    shading = OxmlElement('w:shd')
    shading.set(qn('w:fill'), hex_color)
    cell._tc.get_or_add_tcPr().append(shading)

def add_table(doc, headers, rows):
    table = doc.add_table(rows=1 + len(rows), cols=len(headers))
    table.style = 'Table Grid'
    table.alignment = WD_TABLE_ALIGNMENT.CENTER

    hdr_cells = table.rows[0].cells
    for i, h in enumerate(headers):
        hdr_cells[i].text = h
        set_cell_bg(hdr_cells[i], '0F172A')
        for p in hdr_cells[i].paragraphs:
            for r in p.runs:
                r.bold = True
                r.font.size = Pt(10)
                r.font.color.rgb = RGBColor(255, 255, 255)

    for r_idx, row in enumerate(rows):
        cells = table.rows[r_idx + 1].cells
        bg = 'F8FAFC' if r_idx % 2 == 1 else 'FFFFFF'
        for c_idx, val in enumerate(row):
            cells[c_idx].text = str(val)
            set_cell_bg(cells[c_idx], bg)
            for p in cells[c_idx].paragraphs:
                for r in p.runs:
                    r.font.size = Pt(9.5)
    doc.add_paragraph()

def add_code_block(doc, code_text):
    p = doc.add_paragraph()
    p.paragraph_format.left_indent = Inches(0.25)
    p.paragraph_format.space_before = Pt(4)
    p.paragraph_format.space_after = Pt(6)
    run = p.add_run(code_text)
    run.font.name = 'Consolas'
    run.font.size = Pt(9)
    run.font.color.rgb = RGBColor(30, 41, 59)

doc = Document()

# Base font styling
style = doc.styles['Normal']
style.font.name = 'Calibri'
style.font.size = Pt(11)
style.font.color.rgb = RGBColor(15, 23, 42)

# Title Header
title = doc.add_heading('Front-End Web Performance Analysis & Optimization Report', level=0)
title.alignment = WD_ALIGN_PARAGRAPH.CENTER

meta = doc.add_paragraph()
meta.alignment = WD_ALIGN_PARAGRAPH.CENTER
meta.add_run('Project: ').bold = True
meta.add_run('NovaTech Studio — Creator Hardware Showcase\n')
meta.add_run('Author: ').bold = True
meta.add_run('Roshni Sinha\n')
meta.add_run('Audit Tools: ').bold = True
meta.add_run('Google Lighthouse 13.9.1 (Headless Chrome) & Accessibility Compliance Checks\n')
meta.add_run('Date: ').bold = True
meta.add_run('December 20, 2026')

# 1. Executive Summary
doc.add_heading('1. Executive Summary', level=1)
doc.add_paragraph(
    'This report presents a comprehensive front-end performance analysis and optimization study conducted on '
    'NovaTech Studio, a product showcase web application featuring a hero banner, filterable hardware catalog, '
    'customer testimonials, and a newsletter subscription form. The objective was to identify critical rendering '
    'and network bottlenecks in an unoptimized baseline build (before/), implement modern front-end performance '
    'engineering techniques in an optimized build (after/), and verify measurable improvements using Google Lighthouse.'
)
doc.add_paragraph(
    'In the baseline audit, the application scored 77/100 in Performance with a 5.3 s Largest Contentful Paint (LCP), '
    '2.4 s First Contentful Paint (FCP), 5.6 s Time to Interactive (TTI), and a total transfer weight of 1,295 KiB. '
    'After implementing WebP image compression and resizing, critical CSS inlining with asynchronous stylesheet '
    'preloading, deferred and code-split ES modules, DOM flattening, content-visibility rendering hints, and '
    'Service Worker + immutable HTTP caching, the Lighthouse Performance score rose to 96/100 (+19 points). '
    'LCP improved by 81.1% (to 1.0 s), FCP improved by 66.7% (to 0.8 s), and total page weight dropped by 94.9% (to 66 KiB).'
)

# 2. Before-and-After Performance Comparison
doc.add_heading('2. Before-and-After Lighthouse Audit Comparison', level=1)
doc.add_paragraph(
    'Both the baseline (http://127.0.0.1:4173) and optimized (http://127.0.0.1:4174) builds were served via '
    'Node.js and audited using Google Lighthouse 13.9.1 in headless Chrome. The table below summarizes the '
    'measured category scores, Core Web Vitals, and diagnostic metrics:'
)

add_table(
    doc,
    ['Metric / Audit', 'Baseline (before/)', 'Optimized (after/)', 'Change / Impact'],
    [
        ['Lighthouse Performance Score', '77 / 100', '96 / 100', '+19 points'],
        ['Lighthouse Accessibility Score', '96 / 100', '96 / 100', 'WCAG AA Compliant'],
        ['Lighthouse Best Practices Score', '96 / 100', '96 / 100', 'Maintained'],
        ['Lighthouse SEO Score', '100 / 100', '100 / 100', 'Maintained'],
        ['First Contentful Paint (FCP)', '2.4 s', '0.8 s', '-66.7% (1.6 s faster)'],
        ['Largest Contentful Paint (LCP)', '5.3 s', '1.0 s', '-81.1% (4.3 s faster)'],
        ['Speed Index (SI)', '2.4 s', '0.9 s', '-62.5% (1.5 s faster)'],
        ['Time to Interactive (TTI)', '5.6 s', '1.3 s', '-76.8% (4.3 s faster)'],
        ['Cumulative Layout Shift (CLS)', '0.000', '0.000', 'Zero layout shift'],
        ['Total Byte Weight', '1,295 KiB (1,326,546 B)', '66 KiB (67,378 B)', '-94.9% payload'],
        ['JavaScript Bootup Time', '1.4 s', '0.1 s', '-92.9%'],
        ['Main-Thread Work Breakdown', '2.8 s', '1.2 s', '-57.1%'],
        ['Render-Blocking Savings', '1,530 ms', '0 ms', '100% eliminated'],
        ['Unsized Images Audit', '0.5 (Warning)', '1.0 (Pass)', 'Fixed'],
    ]
)

# 3. Baseline Bottlenecks Identified
doc.add_heading('3. Baseline Bottlenecks Identified', level=1)
bottlenecks = [
    ('Uncompressed High-Resolution PNG Images (1,301,914 B): ',
     'The baseline page loaded a 2400x1350 hero PNG (272,563 B) and six 1600x1200 product PNGs (~171 KiB each), '
     'accounting for over 98% of total network bytes and pushing LCP to 5.3 s.'),
    ('Missing Image Dimensions & Eager Off-Screen Loading: ',
     'All <img> elements omitted explicit width and height attributes (flagged by Lighthouse unsized-images) '
     'and loaded below-the-fold product images eagerly instead of lazily.'),
    ('Render-Blocking CSS & Synchronous <head> Scripts (1,530 ms): ',
     'Four separate unminified CSS files (reset.css, layout.css, components.css, animations.css) and two '
     'synchronous <script> tags (analytics.js, heavy-init.js) in <head> blocked HTML parsing and delayed FCP to 2.4 s.'),
    ('Main-Thread Blocking JavaScript (2.8 s Main-Thread Work): ',
     'heavy-init.js executed a synchronous ~350 ms computation loop during <head> parsing, inflating JS bootup time to 1.4 s.'),
    ('DOM Bloat & Dead CSS: ',
     'Each of the 6 product cards was wrapped in 3 redundant nested <div> layers (.dom-layer-1 to .dom-layer-3), '
     'adding 18 unnecessary DOM nodes, while components.css included unused .legacy-* classes and an infinite box-shadow animation.'),
    ('Lack of Caching Headers: ',
     'The baseline server returned Cache-Control: no-store on all responses, preventing browser reuse on repeat visits.')
]
for lead, body in bottlenecks:
    p = doc.add_paragraph(style='List Bullet')
    p.add_run(lead).bold = True
    p.add_run(body)

# 4. Optimization Techniques Implemented
doc.add_heading('4. Optimization Strategies Implemented', level=1)

doc.add_heading('4.1 Image Optimization (96.5% Size Reduction)', level=2)
doc.add_paragraph(
    'All seven PNG assets were resized to match their rendered container dimensions (1200x675 for the hero banner '
    'and 640x480 for product cards) and converted to WebP (quality=80, method=6). Explicit width and height attributes '
    'were added to every <img> tag, fetchpriority="high" and <link rel="preload" as="image"> were applied to the LCP '
    'hero image, and loading="lazy" decoding="async" were added to all six below-the-fold product images.'
)
add_table(
    doc,
    ['Asset', 'Baseline PNG Size', 'Optimized WebP Size', 'Reduction'],
    [
        ['hero-banner (2400x1350 -> 1200x675)', '272,563 B', '11,590 B', '95.7%'],
        ['product-laptop (1600x1200 -> 640x480)', '172,194 B', '5,194 B', '97.0%'],
        ['product-headphones (1600x1200 -> 640x480)', '170,888 B', '5,778 B', '96.6%'],
        ['product-watch (1600x1200 -> 640x480)', '170,880 B', '5,688 B', '96.7%'],
        ['product-keyboard (1600x1200 -> 640x480)', '171,951 B', '5,952 B', '96.5%'],
        ['product-monitor (1600x1200 -> 640x480)', '171,976 B', '6,154 B', '96.4%'],
        ['product-camera (1600x1200 -> 640x480)', '171,462 B', '5,606 B', '96.7%'],
        ['Total Image Payload', '1,301,914 B', '45,962 B', '96.5%'],
    ]
)

doc.add_heading('4.2 Critical CSS Inlining, Consolidation & Minification', level=2)
doc.add_paragraph(
    'The four baseline stylesheets were consolidated into app.css, unused .legacy-* rules and the continuous '
    'pulseShadow box-shadow animation were removed, and build.js minified the output to app.min.css (4,674 B -> 4,552 B). '
    'Above-the-fold header and hero styles were inlined in <style> inside <head>, while app.min.css was loaded '
    'non-blockingly using <link rel="preload" as="style" onload="this.onload=null;this.rel=\'stylesheet\'">.'
)

doc.add_heading('4.3 Asynchronous JavaScript, Idle Scheduling & Code Splitting', level=2)
doc.add_paragraph(
    'Synchronous <head> scripts were removed and replaced with a deferred ES module (<script type="module" '
    'src="scripts/app.min.js">). Non-critical telemetry initialization was moved into requestIdleCallback, and '
    'newsletter form handling was code-split into scripts/newsletter.min.js (622 B), loaded dynamically via import() '
    'only on form focus or browser idle:'
)
add_code_block(
    doc,
    "const loadNewsletter = () => {\n"
    "  if (newsletterLoaded) return;\n"
    "  newsletterLoaded = true;\n"
    "  import('./newsletter.min.js').then((mod) => mod.initNewsletter());\n"
    "};\n"
    "newsletterForm?.addEventListener('focusin', loadNewsletter, { once: true });"
)

doc.add_heading('4.4 DOM Flattening & Rendering Containment', level=2)
doc.add_paragraph(
    'All 18 redundant .dom-layer-* wrapper <div> elements were removed from the product grid, simplifying selector '
    'matching and layout calculation. Off-screen sections (#testimonials and #newsletter) were annotated with '
    'content-visibility: auto and contain-intrinsic-size so the browser skips off-screen layout and paint during initial load.'
)

doc.add_heading('4.5 Caching Strategy (HTTP Cache-Control & Service Worker)', level=2)
doc.add_paragraph(
    'In server.js (after mode), static assets (.webp, .css, .js) are served with Cache-Control: public, '
    'max-age=31536000, immutable, while index.html and sw.js use max-age=0, must-revalidate. Additionally, '
    'after/sw.js registers a Service Worker (novatech-static-v1) using a stale-while-revalidate strategy for instant repeat visits.'
)

# 5. Accessibility & Compliance Verification
doc.add_heading('5. Accessibility & Compliance Verification', level=1)
doc.add_paragraph(
    'In alignment with Lighthouse Accessibility and WAVE compliance criteria, the page preserves semantic HTML5 '
    'landmarks (<header>, <nav>, <main>, <section>, <footer>), a keyboard-accessible skip-to-content link, '
    'explicit <label> associations, descriptive alt attributes on all images, aria-pressed states on filter buttons, '
    'and aria-live="polite" regions for dynamic filter and newsletter feedback—achieving 96/100 in Accessibility '
    'and 100/100 in SEO in both Lighthouse audits.'
)

# 6. Challenges Encountered & Solutions
doc.add_heading('6. Challenges Encountered & Solutions', level=1)
challenges = [
    ('Preventing FOUC with Async CSS: ',
     'Loading app.min.css asynchronously initially risked a Flash of Unstyled Content (FOUC) on first paint. '
     'Extracting minimal critical styles for the sticky header and hero section into an inline <style> block '
     'eliminated render-blocking CSS while keeping CLS at 0.000.'),
    ('Balancing Dynamic Code Splitting & TBT: ',
     'Deferring non-critical work to requestIdleCallback reduced FCP from 2.4 s to 0.8 s and LCP from 5.3 s to 1.0 s, '
     'while keeping module evaluation concise ensured TTI dropped from 5.6 s to 1.3 s.'),
    ('Maintaining Visual Quality During Aggressive Compression: ',
     'Resizing images to exact display dimensions before WebP encoding (quality=80) avoided visible artifacts '
     'while achieving a 96.5% reduction in image payload.')
]
for lead, body in challenges:
    p = doc.add_paragraph(style='List Bullet')
    p.add_run(lead).bold = True
    p.add_run(body)

# 7. Conclusion
doc.add_heading('7. Conclusion', level=1)
doc.add_paragraph(
    'By systematically profiling with Google Lighthouse and addressing the highest-impact bottlenecks first—oversized '
    'images, render-blocking CSS/JS, main-thread blocking scripts, redundant DOM depth, and missing cache policies—the '
    'NovaTech Studio web application achieved a 96/100 Lighthouse Performance score, an 81.1% faster LCP, and a 94.9% '
    'reduction in total transfer size, delivering a fast and responsive user experience.'
)

out_docx_scratch = r'C:\Users\lenovo\.gemini\antigravity\scratch\Week4_Web_Performance_Optimization_Report.docx'
out_docx_proj = r'C:\Users\lenovo\.gemini\antigravity\scratch\Week4_Web_Performance_Project\Week4_Web_Performance_Optimization_Report.docx'
doc.save(out_docx_scratch)
doc.save(out_docx_proj)
print('Saved Word reports:', os.path.getsize(out_docx_scratch), 'bytes')

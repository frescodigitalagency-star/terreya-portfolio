import os

html_parts = []

html_parts.append("""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8" />
<meta name="viewport" content="width=device-width, initial-scale=1.0" />
<title>Lumora — Independent Design & Engineering Studio</title>
<meta name="description" content="Lumora is an independent studio crafting brands, products, and the systems that connect them — bold ideas, shipped with quiet precision." />
<meta name="theme-color" content="#0a0a0a" />
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Onest:wght@400;500;600;700&display=swap" rel="stylesheet">
<style>
/* Variables & Reset */
:root {
  --background: #ffffff;
  --foreground: #111111;
  --ink: #0a0a0a;
  --muted: #8d8d8d;
  --subtle: #b6b6b6;
  --line: #e6e5e2;
  --surface: #f1f0ee;
  --surface-2: #e3e2df;
  --accent: #b15f2c;
  --accent-from: #cf8047;
  --accent-to: #97501f;
  --hero-from: #ecebe9;
  --hero-to: #c9c9c9;
  --radius-pill: 9999px;
  --radius-card: 2rem;
  --radius-card-sm: 1.25rem;
  --radius-control: 0.875rem;
  --text-watermark: 13rem;
  --container-shell: 88rem;
}

* { box-sizing:border-box; margin:0; padding:0; }
html { font-size:16px; -webkit-font-smoothing:antialiased; }
body { background:var(--background); color:var(--foreground); font-family:'Onest',sans-serif; overflow-x:hidden; }
a { color:inherit; text-decoration:none; }
button, input, textarea { font:inherit; color:inherit; background:none; border:none; cursor:pointer; }
input, textarea { cursor:text; }
ul { list-style:none; }
img { display:block; max-width: 100%; height: auto; }
.sr-only { position:absolute;width:1px;height:1px;padding:0;margin:-1px;overflow:hidden;clip:rect(0,0,0,0);white-space:nowrap;border:0; }
:focus-visible { outline:2px solid var(--accent); outline-offset:2px; }
@media (prefers-reduced-motion: reduce) { * { animation:none !important; transition:none !important; } }

/* Grid */
@media (max-width:1920px) { html { font-size:0.833333vw; } }
@media (max-width:1440px) { html { font-size:1.111111vw; } }
@media (max-width:1024px) { html { font-size:1.5625vw; } }
@media (max-width:640px) { html { font-size:4.444444vw; } }

.shell { max-width: var(--container-shell); margin-inline: auto; padding-inline: 1.25rem; }
@media (min-width: 640px) { .shell { padding-inline: 2rem; } }

/* Utils */
.stroke-only { fill: none; stroke: currentColor; }
.fill-only { fill: currentColor; stroke: none; }

/* Components */
.skip-link { position: fixed; left: 1rem; top: 1rem; z-index: 60; border-radius: var(--radius-control); background: var(--ink); padding: .5rem 1rem; font-size: .875rem; color: #fff; opacity: 0; pointer-events: none; transform: translateY(-1rem); transition: opacity 0.2s, transform 0.2s; }
.skip-link:focus { opacity: 1; pointer-events: auto; transform: none; }

/* Buttons */
.pill-button { display: inline-block; transition: transform 0.35s cubic-bezier(.2,.8,.2,1); }
@media (hover: hover) {
  .pill-button:hover { transform: scale(1.04); }
  .pill-button:hover .badge-icon.right { transform: translateX(3px); }
  .pill-button:hover .badge-icon.up-right { transform: translate(2px, -2px); }
}
.pill-inner { display: inline-flex; align-items: center; gap: .75rem; border-radius: var(--radius-pill); font-size: .875rem; font-weight: 500; }
.pill-button.variant-dark .pill-inner { background: var(--ink); color: #fff; }
.pill-button.variant-light .pill-inner { background: var(--surface); color: #111; }
.pill-button.variant-outline .pill-inner { border: 1px solid var(--line); background: transparent; color: #111; }
.pill-button.has-arrow .pill-inner { padding: .375rem .375rem .375rem 1.5rem; }
.pill-button:not(.has-arrow) .pill-inner { padding: .875rem 1.75rem; }
.btn-badge { width: 2.25rem; height: 2.25rem; display: grid; place-items: center; border-radius: var(--radius-pill); font-size: 1rem; }
.pill-button.variant-dark .btn-badge { background: #fff; color: var(--ink); }
.pill-button:not(.variant-dark) .btn-badge { background: var(--ink); color: #fff; }
.badge-icon { transition: transform 0.35s cubic-bezier(.2,.8,.2,1); }

/* Eyebrow & Chips */
.eyebrow { display: inline-flex; align-items: center; gap: .5rem; font-size: .875rem; font-weight: 500; }
.eyebrow-dot { width: .375rem; height: .375rem; border-radius: var(--radius-pill); }
.eyebrow.tone-dark { color: rgba(17,17,17,.7); }
.eyebrow.tone-dark .eyebrow-dot { background: rgba(17,17,17,.5); }
.eyebrow.tone-light { color: rgba(255,255,255,.7); }
.eyebrow.tone-light .eyebrow-dot { background: rgba(255,255,255,.6); }
.tag-chip { display: inline-flex; border: 1px solid; border-radius: var(--radius-pill); padding: .5rem 1rem; font-size: .875rem; }
.tag-chip.tone-light { border-color: rgba(255,255,255,.25); color: #fff; }

/* Links */
.anim-link { display: inline-flex; cursor: pointer; }
.anim-link-inner { transition: transform 0.35s cubic-bezier(.2,.8,.2,1), opacity 0.35s cubic-bezier(.2,.8,.2,1); opacity: .65; }
@media (hover: hover) { .anim-link:hover .anim-link-inner { transform: translateX(4px); opacity: 1; } }
.legal-link .anim-link-inner { opacity: .7; }
@media (hover: hover) { .legal-link:hover .anim-link-inner { transform: translateX(3px); opacity: 1; } }

/* Header & Menu Nav Lifts */
.nav-link { transition: transform 0.35s cubic-bezier(.2,.8,.2,1); opacity: .8; }
@media (hover: hover) { .nav-link:hover { transform: translateY(-2px); opacity: 1; } }
.brand-btn { display: inline-flex; align-items: center; gap: .5rem; font-size: 1.125rem; font-weight: 600; letter-spacing: -.01em; transition: transform 0.35s cubic-bezier(.2,.8,.2,1); }
@media (hover: hover) { .brand-btn:hover { transform: scale(1.04); } }
.menu-btn { border: 1px solid rgba(230,229,226,.8); background: rgba(255,255,255,.4); backdrop-filter: blur(4px); border-radius: var(--radius-control); transition: background 0.35s; }
.menu-btn-inner { display: inline-flex; align-items: center; gap: .5rem; padding: .5rem 1rem; font-size: .75rem; font-weight: 500; text-transform: uppercase; letter-spacing: .05em; transition: transform 0.35s cubic-bezier(.2,.8,.2,1); }
@media (hover: hover) { .menu-btn:hover { background: rgba(255,255,255,.7); } .menu-btn:hover .menu-btn-inner { transform: scale(1.05); } }
.clock-chip { border: 1px solid rgba(230,229,226,.8); background: rgba(255,255,255,.4); backdrop-filter: blur(4px); border-radius: var(--radius-control); padding: .5rem .75rem; gap: .75rem; font-size: .75rem; color: rgba(17,17,17,.7); display: none; }
@media (min-width: 768px) { .clock-chip { display: flex; align-items: center; } }
.clock-time { min-width: 3.5rem; font-variant-numeric: tabular-nums; font-weight: 500; color: #111; }
.clock-sep { color: rgba(17,17,17,.3); }
.clock-date { font-weight: 500; }

/* Reveals */
.rev-y { opacity: 0; transition: opacity 0.7s cubic-bezier(.22,1,.36,1), transform 0.7s cubic-bezier(.22,1,.36,1); }
.rev-y.is-ready { opacity: 1; transform: translateY(0) !important; }
.rev-y-line-wrap { overflow: hidden; display: inline-block; vertical-align: top; }
.rev-y-line { display: inline-block; transform: translateY(100%); opacity: 0; transition: opacity 0.9s cubic-bezier(0.215,0.61,0.355,1), transform 0.9s cubic-bezier(0.215,0.61,0.355,1); }
.is-ready .rev-y-line { transform: translateY(0); opacity: 1; }
.rev-word { display: inline-block; transform: translateY(24px); opacity: 0; transition: opacity 0.7s cubic-bezier(0.165,0.84,0.44,1), transform 0.7s cubic-bezier(0.165,0.84,0.44,1); white-space: pre; }
.is-ready .rev-word { transform: translateY(0); opacity: 1; }
.rev-scale { opacity: 0; transition: opacity 0.7s cubic-bezier(.22,1,.36,1), transform 0.7s cubic-bezier(.22,1,.36,1); }
.rev-scale.is-ready { opacity: 1; transform: translateY(0) scale(1) !important; }

/* Sections */
/* Hero */
#home { position: relative; isolation: isolate; overflow: hidden; border-radius: 0 0 var(--radius-card) var(--radius-card); background: var(--hero-to); }
.liquid-canvas { position: absolute; inset: 0; width: 100%; height: 100%; pointer-events: none; }
.hero-vignette { position: absolute; inset: 0; z-index: 1; pointer-events: none; background: linear-gradient(to bottom, rgba(255,255,255,.35), transparent, rgba(255,255,255,.35)); }
.hero-watermark { pointer-events: none; position: absolute; inset-inline: 0; bottom: 7rem; z-index: 1; text-align: center; user-select: none; font-weight: 700; line-height: 1; font-size: var(--text-watermark); color: rgba(255,255,255,.4); }
.hero-grid { position: relative; z-index: 20; display: flex; flex-direction: column; gap: 2rem; padding: 7rem 1.25rem 5rem; }
@media (min-width: 640px) { .hero-grid { padding-inline: 2rem; } }
@media (min-width: 1024px) { .hero-grid { display: grid; min-height: 100lvh; grid-template-columns: repeat(12,1fr); gap: 2.5rem; padding: 9rem 2rem 7rem; } }
.hero-col-left { display: flex; flex-direction: column; gap: 1.75rem; }
@media (min-width: 1024px) { .hero-col-left { grid-column: span 7; } }
.hero-col-right { display: flex; flex-direction: column; align-items: flex-start; gap: 2rem; }
@media (min-width: 1024px) { .hero-col-right { grid-column: span 5; align-items: flex-end; } }
.hero-h1 { max-width: 18ch; font-size: 2.25rem; font-weight: 600; line-height: .98; letter-spacing: -.02em; }
@media (min-width: 640px) { .hero-h1 { font-size: 3rem; } }
@media (min-width: 768px) { .hero-h1 { font-size: 3.75rem; } }
.hero-card { width: 100%; max-width: 24rem; border-radius: var(--radius-card-sm); background: rgba(255,255,255,.7); padding: .5rem; box-shadow: 0 1px 2px 0 rgba(0,0,0,0.05); box-shadow: 0 0 0 1px rgba(230,229,226,.7); backdrop-filter: blur(12px); }
@media (min-width: 1024px) { .hero-card { width: 19rem; } }
.hero-card-inner { display: flex; gap: .5rem; cursor: pointer; border-radius: var(--radius-control); }
.hero-card-icon { aspect-ratio: 1; width: 6rem; display: grid; place-items: center; border-radius: var(--radius-control); background: var(--ink); font-size: 1.875rem; color: #fff; }
.hero-card-panel { flex: 1; border-radius: var(--radius-control); background: rgba(241,240,238,.7); padding: .75rem; display: flex; flex-direction: column; justify-content: space-between; }
.hero-card-caption { font-size: .65rem; font-weight: 500; text-transform: uppercase; letter-spacing: .05em; color: rgba(17,17,17,.45); }
.hero-card-title { max-width: 8rem; font-size: .875rem; font-weight: 500; line-height: 1.35; }
.hero-card-dots { display: flex; align-items: center; gap: .25rem; }
.hero-card-dot { height: .25rem; border-radius: var(--radius-pill); transition: all .3s; }
.hero-card-dot.active { width: 1rem; background: rgba(17,17,17,.7); }
.hero-card-dot:not(.active) { width: .375rem; background: rgba(17,17,17,.2); }
.hero-card-nav-btn { width: 1.75rem; height: 1.75rem; display: grid; place-items: center; border-radius: var(--radius-pill); background: #fff; color: rgba(17,17,17,.7); box-shadow: 0 0 0 1px #e6e5e2; transition: color 0.3s; }
@media (hover: hover) { .hero-card-nav-btn:hover { color: #111; } }

/* Partners */
.partners-block { width: 100%; max-width: 24rem; }
@media (min-width: 1024px) { .partners-block { width: 19rem; } .partners-label { text-align: right; } }
.partners-label { margin-bottom: .75rem; font-size: .75rem; font-weight: 500; color: rgba(17,17,17,.45); text-align: left; }
.partners-grid { display: grid; grid-template-columns: repeat(4, 1fr); column-gap: 1rem; row-gap: .75rem; }
.partner-item { display: flex; align-items: center; gap: .375rem; font-size: .75rem; color: rgba(17,17,17,.7); transition: transform 0.35s cubic-bezier(.2,.8,.2,1), opacity 0.35s cubic-bezier(.2,.8,.2,1); opacity: .7; }
@media (hover: hover) { .partner-item:hover { transform: translateY(-2px); opacity: 1; } }

.hero-status-bar { display: flex; align-items: center; justify-content: space-between; gap: .75rem; border-top: 1px solid rgba(17,17,17,.1); padding: 1.25rem; font-size: .75rem; font-weight: 500; text-transform: uppercase; letter-spacing: .025em; color: rgba(17,17,17,.6); }
@media (min-width: 640px) { .hero-status-bar { padding-inline: 2rem; } }
@media (max-width: 639px) { .hero-status-remote { display: none; } }

/* About */
#about { background: #fff; }
.about-grid { display: grid; grid-template-columns: 1fr; align-items: center; gap: 3rem; padding: 5rem 1.25rem; }
@media (min-width: 640px) { .about-grid { padding-inline: 2rem; } }
@media (min-width: 1024px) { .about-grid { grid-template-columns: 1fr 1fr; padding-block: 7rem; } }
.about-globe { position: relative; min-height: 14rem; }
@media (min-width: 1024px) { .about-globe { min-height: 20rem; } }
.about-h2 { font-size: 1.5rem; font-weight: 500; line-height: 1.35; letter-spacing: -.01em; }
@media (min-width: 640px) { .about-h2 { font-size: 1.875rem; } }
.social-chip { width: 2.25rem; height: 2.25rem; display: grid; place-items: center; border-radius: var(--radius-pill); font-size: .875rem; transition: transform 0.35s cubic-bezier(.2,.8,.2,1); }
@media (hover: hover) { .social-link:hover .social-chip { transform: scale(1.18); } }

/* Create Band */
.create-band { background: #fff; }
.create-list { display: flex; flex-direction: column; gap: .75rem; padding: 2.5rem 1.25rem; }
@media (min-width: 640px) { .create-list { flex-direction: row; gap: 1rem; padding-inline: 2rem; } }
.create-item { flex: 1; }
.create-tile { display: grid; place-items: center; height: 6rem; border-radius: var(--radius-pill); font-size: 1.875rem; font-weight: 500; transition: transform 0.35s cubic-bezier(.2,.8,.2,1); }
@media (min-width: 640px) { .create-tile { height: 10rem; font-size: 2.25rem; } }
@media (hover: hover) { .create-item:hover .create-tile { transform: scale(1.03); } }
.create-tile.variant-light { background: var(--surface); color: #111; }
.create-tile.variant-accent { background: linear-gradient(to bottom right, #cf8047, #97501f); color: #fff; }
.create-tile.variant-dark { background: var(--ink); color: #fff; }
.create-tile.variant-ghost { background: rgba(241,240,238,.6); color: rgba(17,17,17,.35); }

/* Portfolio */
#works { background: #fff; }
.works-shell { padding: 2.5rem 1.25rem 5rem; }
@media (min-width: 640px) { .works-shell { padding-inline: 2rem; } }
@media (min-width: 1024px) { .works-shell { padding-bottom: 7rem; } }
.works-h2 { font-size: 2.25rem; font-weight: 600; letter-spacing: -.02em; }
@media (min-width: 640px) { .works-h2 { font-size: 3rem; } }
.works-grid { display: grid; grid-template-columns: 1fr; gap: 1.5rem; }
@media (min-width: 768px) { .works-grid { grid-template-columns: repeat(2, 1fr); } }
.work-card { position: relative; min-height: 22rem; overflow: hidden; border-radius: var(--radius-card); background: var(--ink); padding: 1.5rem; color: #fff; box-shadow: inset 0 0 0 1px rgba(255,255,255,.05); transition: transform 0.35s cubic-bezier(.2,.8,.2,1); }
@media (min-width: 640px) { .work-card { min-height: 26rem; padding: 2rem; } }
@media (hover: hover) { .work-item:hover .work-card { transform: translateY(-8px) scale(1.012); } .work-item:hover .work-badge { transform: rotate(45deg) scale(1.08); } }
.work-badge { width: 2.75rem; height: 2.75rem; display: grid; place-items: center; border-radius: var(--radius-pill); background: rgba(255,255,255,.1); color: #fff; box-shadow: inset 0 0 0 1px rgba(255,255,255,.15); transition: transform 0.35s cubic-bezier(.2,.8,.2,1); }

/* Services */
#services { background: #fff; }
.services-shell { padding: 5rem 1.25rem; }
@media (min-width: 640px) { .services-shell { padding-inline: 2rem; } }
@media (min-width: 1024px) { .services-shell { padding-block: 7rem; } }
.services-h2 { margin: 1.25rem 0 3rem; max-width: 16ch; font-size: 2.25rem; font-weight: 600; letter-spacing: -.02em; }
@media (min-width: 640px) { .services-h2 { margin-bottom: 3.5rem; font-size: 3rem; } }
.service-row-wrap { border-top: 1px solid var(--line); }
.service-row-wrap:first-child { border-top: none; }
.service-row { display: flex; align-items: center; gap: 1rem; border-radius: var(--radius-card-sm); padding-block: 1.5rem; background: rgba(241,240,238,0); padding-left: 0; padding-right: 0; transition: background 0.35s cubic-bezier(.22,1,.36,1), padding 0.35s cubic-bezier(.22,1,.36,1); }
@media (min-width: 640px) { .service-row { gap: 1.5rem; padding-block: 2rem; } }
@media (hover: hover) { .service-item:hover .service-row { background: rgba(241,240,238,1); padding-left: 2rem; padding-right: 1.25rem; } .service-item:hover .service-badge { transform: translateX(5px); } }
.service-badge { width: 2.5rem; height: 2.5rem; display: grid; place-items: center; border-radius: var(--radius-pill); background: var(--ink); color: #fff; transition: transform 0.35s cubic-bezier(.2,.8,.2,1); }
@media (min-width: 640px) { .service-badge { width: 3rem; height: 3rem; } }

/* Stats */
.stats-shell { padding: 0 1.25rem 5rem; }
@media (min-width: 640px) { .stats-shell { padding-inline: 2rem; } }
@media (min-width: 1024px) { .stats-shell { padding-bottom: 7rem; } }
.stats-panel { border-radius: var(--radius-card); background: var(--ink); padding: 3rem 1.5rem; color: #fff; }
@media (min-width: 640px) { .stats-panel { padding: 4rem 2rem; } }
@media (min-width: 768px) { .stats-panel { padding-inline: 4rem; } }
.stats-h2 { margin-top: 1rem; max-width: 20ch; font-size: 1.875rem; font-weight: 500; letter-spacing: -.01em; }
@media (min-width: 768px) { .stats-h2 { font-size: 2.25rem; } }
.stats-grid { margin-top: 3.5rem; display: grid; grid-template-columns: repeat(2, 1fr); column-gap: 2rem; row-gap: 3rem; }
@media (min-width: 1024px) { .stats-grid { grid-template-columns: repeat(4, 1fr); } }
.stat-num { font-size: 3rem; font-weight: 600; letter-spacing: -.02em; }
@media (min-width: 640px) { .stat-num { font-size: 3.75rem; } }
@media (min-width: 768px) { .stat-num { font-size: 4.5rem; } }

/* Footer */
footer { position: relative; overflow: hidden; border-radius: var(--radius-card) var(--radius-card) 0 0; background: var(--ink); color: #fff; }
.footer-shell { position: relative; z-index: 10; padding: 5rem 1.25rem 2.5rem; }
@media (min-width: 640px) { .footer-shell { padding-inline: 2rem; } }
@media (min-width: 1024px) { .footer-shell { padding-top: 6rem; } }
.footer-cta-row { display: flex; flex-direction: column; gap: 2rem; border-bottom: 1px solid rgba(255,255,255,.1); padding-bottom: 4rem; }
@media (min-width: 1024px) { .footer-cta-row { flex-direction: row; align-items: flex-end; justify-content: space-between; } }
.footer-h2 { max-width: 16ch; font-size: 2.25rem; font-weight: 600; letter-spacing: -.02em; }
@media (min-width: 640px) { .footer-h2 { font-size: 3rem; } }
@media (min-width: 768px) { .footer-h2 { font-size: 3.75rem; } }
.footer-cols { display: grid; grid-template-columns: 1fr; gap: 3rem; padding-block: 4rem; }
@media (min-width: 768px) { .footer-cols { grid-template-columns: repeat(2, 1fr); } }
@media (min-width: 1024px) { .footer-cols { grid-template-columns: repeat(4, 1fr); } }
.footer-legal-bar { display: flex; flex-direction: column; align-items: center; justify-content: space-between; gap: 1rem; border-top: 1px solid rgba(255,255,255,.1); padding-top: 2rem; font-size: .75rem; color: rgba(255,255,255,.45); }
@media (min-width: 640px) { .footer-legal-bar { flex-direction: row; } }
.footer-watermark { position: absolute; inset-inline: 0; bottom: -1.5rem; z-index: 0; text-align: center; pointer-events: none; user-select: none; font-weight: 700; line-height: 1; font-size: var(--text-watermark); color: rgba(255,255,255,.05); }

/* Overlays */
.nav-menu { position: fixed; inset: 0; z-index: 115; display: flex; flex-direction: column; background: var(--ink); color: #fff; opacity: 0; pointer-events: none; transition: opacity 0.4s cubic-bezier(.22,1,.36,1); }
.nav-menu.is-open { opacity: 1; pointer-events: auto; }
.nav-menu-item { display: flex; gap: 1rem; padding-block: .5rem; text-align: left; font-size: 2.25rem; font-weight: 600; letter-spacing: -.02em; transform: translateY(1rem); opacity: 0; transition: all .5s ease-out; }
@media (min-width: 640px) { .nav-menu-item { font-size: 3.75rem; } }
.nav-menu.is-open .nav-menu-item { transform: translateY(0); opacity: 1; }
.nav-menu-item-group { display: flex; flex: 1; gap: 1rem; transition: color .3s; color: rgba(255,255,255,.7); }
@media (hover: hover) { .nav-menu-item-group:hover { color: #fff; } .nav-menu-item-group:hover .nav-menu-index { color: #cf8047; } }
.nav-menu-index { font-size: 1rem; font-weight: 400; color: rgba(255,255,255,.3); transition: color .3s; }
.menu-close-btn { display: inline-flex; gap: .5rem; border: 1px solid rgba(255,255,255,.15); border-radius: var(--radius-control); padding: .5rem 1rem; font-size: .75rem; font-weight: 500; text-transform: uppercase; letter-spacing: .05em; color: rgba(255,255,255,.7); transition: border-color .3s, color .3s; }
@media (hover: hover) { .menu-close-btn:hover { border-color: rgba(255,255,255,.4); color: #fff; } }

.req-modal { position: fixed; inset: 0; z-index: 110; display: flex; align-items: flex-end; justify-content: center; padding: 1rem; background: rgba(17,17,17,.3); backdrop-filter: blur(16px); opacity: 0; pointer-events: none; transition: opacity 0.4s cubic-bezier(.22,1,.36,1); }
@media (min-width: 640px) { .req-modal { align-items: center; } }
.req-modal.is-open { opacity: 1; pointer-events: auto; }
.req-panel { position: relative; width: 100%; max-width: 32rem; overflow: hidden; border-radius: var(--radius-card); background: #fff; padding: 1.5rem; box-shadow: 0 25px 50px -12px rgba(0,0,0,0.25); box-shadow: inset 0 0 0 1px var(--line); transform: translateY(28px); transition: transform 0.4s cubic-bezier(.22,1,.36,1); }
@media (min-width: 640px) { .req-panel { padding: 2rem; } }
.req-modal.is-open .req-panel { transform: translateY(0); }
.req-close { position: absolute; right: 1rem; top: 1rem; width: 2.25rem; height: 2.25rem; display: grid; place-items: center; border-radius: var(--radius-pill); background: var(--surface); color: rgba(17,17,17,.6); transition: background .3s, color .3s; }
@media (hover: hover) { .req-close:hover { background: var(--surface-2); color: #111; } }
.req-input { width: 100%; border: 1px solid var(--line); background: rgba(241,240,238,.5); border-radius: var(--radius-control); padding: .75rem 1rem; font-size: .875rem; outline: none; transition: border-color .3s, background .3s; }
.req-input:focus { border-color: rgba(17,17,17,.3); background: #fff; }

/* Loader */
#loader { position: fixed; inset: 0; z-index: 120; display: flex; flex-direction: column; align-items: center; justify-content: center; gap: 2rem; background: var(--ink); color: #fff; border-radius: 0 0 var(--radius-card) var(--radius-card); transition: transform 0.7s cubic-bezier(.22,1,.36,1); }
#loader-content { display: flex; flex-direction: column; align-items: center; gap: 1.25rem; transition: opacity 0.6s cubic-bezier(.22,1,.36,1), transform 0.6s cubic-bezier(.22,1,.36,1); }
</style>
</head>
<body>
""")

html_parts.append("""
<svg style="display:none;">
  <defs>
    <path id="i-logo" d="M24 2c2.2 13.8 7.9 19.6 22 22-14.1 2.4-19.8 8.2-22 22-2.2-13.8-7.9-19.6-22-22 14.1-2.4 19.8-8.2 22-22Z"/>
    <path id="i-arrow-r" d="M5 12h14M13 6l6 6-6 6"/>
    <path id="i-arrow-ur" d="M7 17 17 7M8 7h9v9"/>
    <path id="i-star" d="M12 2.5l2.9 5.88 6.49.94-4.7 4.58 1.11 6.46L12 17.9l-5.8 3.05 1.1-6.46-4.69-4.58 6.49-.94L12 2.5z"/>
    <g id="i-globe"><circle cx="12" cy="12" r="9.25"/><path d="M12 2.75c2.6 2.3 4 5.8 4 9.25s-1.4 6.95-4 9.25c-2.6-2.3-4-5.8-4-9.25s1.4-6.95 4-9.25zM2.75 12h18.5"/></g>
    <path id="i-x" d="M4 4l16 16M20 4 4 20"/>
    <g id="i-circle-dot"><circle cx="12" cy="12" r="9" class="stroke-only"/><circle cx="12" cy="12" r="3.2" class="fill-only"/></g>
    <path id="i-grid" d="M4 6h16M4 12h16M4 18h16"/>
  </defs>
</svg>

<a href="#main" class="skip-link">Skip to content</a>

<div id="loader">
  <div id="loader-content">
    <div style="font-weight:600; font-size:1.5rem; display:flex; align-items:center; gap:0.5rem;" class="sm-text-xl">
      <svg viewBox="0 0 48 48" style="width:1.875rem; height:1.875rem; color:#cf8047;" class="fill-only"><use href="#i-logo"/></svg> Lumora
    </div>
    <p style="max-width:24ch; font-size:0.875rem; color:rgba(255,255,255,.55); text-align:center;">Bold ideas, shipped with quiet precision.</p>
  </div>
  <div style="width:min(22rem,72vw); display:flex; flex-direction:column; gap:0.75rem;">
    <div style="height:1px; background:rgba(255,255,255,.15); width:100%;">
      <div id="loader-progress" style="height:100%; background:#cf8047; width:0%; transition:width .1s ease-out;"></div>
    </div>
    <div style="display:flex; justify-content:space-between; font-size:0.75rem; font-weight:500; text-transform:uppercase; letter-spacing:.05em; color:rgba(255,255,255,.45);">
      <span>Loading</span>
      <span id="loader-count" style="font-variant-numeric:tabular-nums; color:rgba(255,255,255,.8);">000</span>
    </div>
  </div>
</div>

<header id="header" style="position:absolute; inset-inline:0; top:0; z-index:50;" class="rev-y" data-delay="150">
  <div class="shell" style="display:flex; align-items:center; justify-content:space-between; gap:1.5rem; padding:1.25rem;">
    <button class="brand-btn" onclick="scrollToId('home')">
      <svg viewBox="0 0 48 48" style="width:1.25rem; height:1.25rem; color:#b15f2c;" class="fill-only"><use href="#i-logo"/></svg>
      Lumora
    </button>
    <ul style="display:none; gap:2rem; font-size:.875rem; font-weight:500;" class="nav-links lg-flex">
      <li><button class="nav-link" aria-current="page" onclick="scrollToId('home')">Home</button></li>
      <li><button class="nav-link" onclick="scrollToId('works')">Work</button></li>
      <li><button class="nav-link" onclick="scrollToId('services')">Services <span style="font-size:.75rem; opacity:.6;">▾</span></button></li>
      <li><button class="nav-link" onclick="scrollToId('about')">Studio</button></li>
      <li><button class="nav-link" onclick="scrollToId('careers')">Careers</button></li>
      <li><button class="nav-link" onclick="openModal()">Contact</button></li>
    </ul>
    <div style="display:flex; align-items:center; gap:1rem;">
      <div class="clock-chip">
        <span style="color:rgba(17,17,17,.45);">Local time</span>
        <span class="clock-time">9:41am</span>
        <span class="clock-sep">•</span>
        <span class="clock-date">12 March, 2025</span>
      </div>
      <button class="menu-btn" onclick="openMenu()">
        <span class="menu-btn-inner">
          <svg viewBox="0 0 24 24" style="width:.875rem; height:.875rem; stroke-width:2; stroke-linecap:round;" class="stroke-only"><use href="#i-grid"/></svg>
          <span class="hidden sm-inline">Menu</span>
        </span>
      </button>
    </div>
  </div>
</header>
<style>
@media (min-width: 1024px) { .lg-flex { display: flex !important; } }
@media (max-width: 639px) { .sm-inline { display: none; } }
</style>

<main id="main">
  <section id="home">
    <div id="liquid-container" class="liquid-canvas">
      <img src="https://api.getlayers.ai/storage/v1/object/public/public/assets/lumora-e8b711fc68/hero/after.jpg" style="position:absolute; inset:0; width:100%; height:100%; object-fit:cover;" alt="Hero before" />
      <canvas id="liquid-canvas" class="liquid-canvas" aria-hidden="true"></canvas>
    </div>
    <div class="hero-vignette"></div>
    <div class="hero-watermark rev-y" data-delay="300" style="transform:translateY(20px);">LUMORA</div>
    <div class="hero-grid shell">
      <div class="hero-col-left">
        <div class="eyebrow tone-dark rev-y" data-delay="200" style="transform:translateY(10px);"><div class="eyebrow-dot"></div>Independent Studio</div>
        <h1 class="hero-h1">
          <span class="rev-y-line-wrap"><span class="rev-y-line hero-line-rev" data-stagger="0">Bold ideas,</span></span><br>
          <span class="rev-y-line-wrap"><span class="rev-y-line hero-line-rev" data-stagger="120">shipped with</span></span><br>
          <span class="rev-y-line-wrap"><span class="rev-y-line hero-line-rev" data-stagger="240">quiet precision</span></span>
        </h1>
        <div style="display:flex; align-items:center; gap:.75rem;" class="rev-y" data-delay="650">
          <span style="color:#b15f2c; display:flex; gap:0.25rem;">
            <svg viewBox="0 0 24 24" style="font-size:1rem;" class="fill-only"><use href="#i-star"/></svg>
            <svg viewBox="0 0 24 24" style="font-size:1rem;" class="fill-only"><use href="#i-star"/></svg>
            <svg viewBox="0 0 24 24" style="font-size:1rem;" class="fill-only"><use href="#i-star"/></svg>
            <svg viewBox="0 0 24 24" style="font-size:1rem;" class="fill-only"><use href="#i-star"/></svg>
            <svg viewBox="0 0 24 24" style="font-size:1rem;" class="fill-only"><use href="#i-star"/></svg>
          </span>
          <span style="font-size:.875rem; font-weight:500; color:rgba(17,17,17,.7);">200+ brands shipped</span>
        </div>
        <div style="display:flex; flex-wrap:wrap; gap:.75rem;" class="rev-y" data-delay="750">
          <button class="pill-button variant-dark has-arrow" onclick="openModal()">
            <span class="pill-inner">Let's Talk <span class="btn-badge"><svg viewBox="0 0 24 24" class="badge-icon right stroke-only" style="stroke-width:2; stroke-linecap:round; stroke-linejoin:round;"><use href="#i-arrow-r"/></svg></span></span>
          </button>
          <button class="pill-button variant-outline" onclick="scrollToId('works')">
            <span class="pill-inner">View Work</span>
          </button>
        </div>
      </div>
      <div class="hero-col-right">
        <div class="hero-card rev-scale" data-delay="400">
          <div class="hero-card-inner" id="hero-carousel" onclick="carouselNext()">
            <div class="hero-card-icon">
              <svg viewBox="0 0 48 48" style="width:1.875rem; height:1.875rem; color:#cf8047;" class="fill-only"><use href="#i-logo"/></svg>
            </div>
            <div class="hero-card-panel">
              <div style="position:relative; min-height:3.25rem;" id="carousel-slot">
                <!-- JS populated -->
              </div>
              <div style="display:flex; justify-content:space-between; align-items:flex-end;">
                <div class="hero-card-dots" id="carousel-dots">
                  <div class="hero-card-dot active"></div><div class="hero-card-dot"></div><div class="hero-card-dot"></div>
                </div>
                <div style="display:flex; gap:.25rem;">
                  <button class="hero-card-nav-btn" onclick="event.stopPropagation(); carouselPrev();"><svg viewBox="0 0 24 24" style="stroke-width:2; stroke-linecap:round; stroke-linejoin:round; transform:rotate(180deg);" class="stroke-only"><use href="#i-arrow-r"/></svg></button>
                  <button class="hero-card-nav-btn" onclick="event.stopPropagation(); carouselNext();"><svg viewBox="0 0 24 24" style="stroke-width:2; stroke-linecap:round; stroke-linejoin:round;" class="stroke-only"><use href="#i-arrow-r"/></svg></button>
                </div>
              </div>
            </div>
          </div>
        </div>
        <div class="partners-block rev-y" data-delay="550" style="transform:translateY(14px);">
          <div class="partners-label">Trusted by</div>
          <div class="partners-grid">
            <span class="partner-item"><svg viewBox="0 0 24 24" style="font-size:.875rem; color:rgba(17,17,17,.4);" class="stroke-only fill-only"><use href="#i-circle-dot"/></svg> Kaido</span>
            <span class="partner-item"><svg viewBox="0 0 24 24" style="font-size:.875rem; color:rgba(17,17,17,.4);" class="stroke-only fill-only"><use href="#i-circle-dot"/></svg> Northpeak</span>
            <span class="partner-item"><svg viewBox="0 0 24 24" style="font-size:.875rem; color:rgba(17,17,17,.4);" class="stroke-only fill-only"><use href="#i-circle-dot"/></svg> Vellum</span>
            <span class="partner-item"><svg viewBox="0 0 24 24" style="font-size:.875rem; color:rgba(17,17,17,.4);" class="stroke-only fill-only"><use href="#i-circle-dot"/></svg> Orbit</span>
            <span class="partner-item"><svg viewBox="0 0 24 24" style="font-size:.875rem; color:rgba(17,17,17,.4);" class="stroke-only fill-only"><use href="#i-circle-dot"/></svg> Brightline</span>
            <span class="partner-item"><svg viewBox="0 0 24 24" style="font-size:.875rem; color:rgba(17,17,17,.4);" class="stroke-only fill-only"><use href="#i-circle-dot"/></svg> Cobalt</span>
            <span class="partner-item"><svg viewBox="0 0 24 24" style="font-size:.875rem; color:rgba(17,17,17,.4);" class="stroke-only fill-only"><use href="#i-circle-dot"/></svg> Mesa</span>
          </div>
        </div>
      </div>
    </div>
    <div class="hero-status-bar shell rev-y" data-delay="900" style="transform:none;">
      <span>Working since 2014</span>
      <span class="hero-status-remote">Remote-first, worldwide</span>
      <span style="display:inline-flex; gap:.5rem;">Scroll to explore ↓</span>
    </div>
  </section>

  <section id="about">
    <div class="shell about-grid">
      <div class="about-globe">
        <svg viewBox="0 0 24 24" style="position:absolute; top:50%; transform:translateY(-50%); color:rgba(17,17,17,.1); stroke-width:1.4;" class="stroke-only globe-bg"><use href="#i-globe"/></svg>
        <style> .globe-bg { left: -1rem; font-size: 12rem; } @media (min-width: 640px) { .globe-bg { font-size: 16rem; } } @media (min-width: 1024px) { .globe-bg { left: -1.5rem; font-size: 20rem; } } </style>
        <div class="eyebrow tone-dark" style="position:relative;"><div class="eyebrow-dot"></div>The Studio</div>
        <div class="scroll-rev-y" style="position:absolute; bottom:0; display:flex; align-items:center; gap:.75rem; font-size:.875rem; color:rgba(17,17,17,.7);" data-tr="12">
          <svg viewBox="0 0 24 24" style="font-size:1.5rem; color:#111; stroke-width:1.4;" class="stroke-only"><use href="#i-globe"/></svg>
          <span style="max-width:14rem;">A distributed team building across every time zone.</span>
        </div>
      </div>
      <div style="display:flex; flex-direction:column; gap:2.5rem;">
        <h2 class="about-h2 scroll-rev-word-trigger" id="about-statement">
          <!-- JS injected word spans -->
        </h2>
        <div class="scroll-rev-y" data-tr="12" data-del="200" style="display:flex; flex-wrap:wrap; align-items:flex-end; justify-content:space-between; gap:1.5rem; border-top:1px solid #e6e5e2; padding-top:1.5rem;">
          <div>
            <div style="font-size:.875rem; color:rgba(17,17,17,.45); margin-bottom:.5rem;">Find us online</div>
            <div style="display:flex; gap:.5rem;">
              <a href="#" class="social-link" aria-label="X">
                <div class="social-chip" style="background:#b15f2c; color:#fff;">
                  <svg viewBox="0 0 24 24" style="width:1.25rem; height:1.25rem;" class="stroke-only fill-only"><use href="#i-x"/></svg>
                </div>
              </a>
              <a href="#" class="social-link" aria-label="Behance">
                <div class="social-chip" style="background:#f1f0ee; color:rgba(17,17,17,.7);">
                  <svg viewBox="0 0 24 24" style="width:1.25rem; height:1.25rem;" class="stroke-only fill-only"><use href="#i-circle-dot"/></svg>
                </div>
              </a>
              <a href="#" class="social-link" aria-label="Dribbble">
                <div class="social-chip" style="background:#f1f0ee; color:rgba(17,17,17,.7);">
                  <svg viewBox="0 0 24 24" style="width:1.25rem; height:1.25rem;" class="stroke-only fill-only"><use href="#i-circle-dot"/></svg>
                </div>
              </a>
            </div>
          </div>
          <button class="pill-button variant-outline has-arrow" onclick="scrollToId('about')">
            <span class="pill-inner">About Us <span class="btn-badge"><svg viewBox="0 0 24 24" class="badge-icon right stroke-only" style="stroke-width:2; stroke-linecap:round; stroke-linejoin:round;"><use href="#i-arrow-r"/></svg></span></span>
          </button>
        </div>
      </div>
    </div>
  </section>

  <section class="create-band">
    <ul class="shell create-list">
      <li class="create-item scroll-rev-y" data-tr="28" data-del="0">
        <div class="create-tile variant-light">We</div>
      </li>
      <li class="create-item scroll-rev-y" data-tr="28" data-del="120">
        <div class="create-tile variant-accent">Build</div>
      </li>
      <li class="create-item scroll-rev-y" data-tr="28" data-del="240">
        <div class="create-tile variant-dark">
          <svg viewBox="0 0 24 24" style="font-size:inherit; stroke-width:2; stroke-linecap:round; stroke-linejoin:round; width:1em; height:1em;" class="stroke-only"><use href="#i-arrow-r"/></svg>
        </div>
      </li>
      <li class="create-item scroll-rev-y" data-tr="28" data-del="360">
        <div class="create-tile variant-ghost">Better</div>
      </li>
    </ul>
  </section>

  <section id="works">
    <div class="shell works-shell">
      <div style="text-align:center;">
        <div class="eyebrow tone-dark scroll-rev-y" data-tr="14" style="border:1px solid #e6e5e2; border-radius:var(--radius-pill); padding:.375rem 1rem;"><div class="eyebrow-dot"></div>Portfolio</div>
      </div>
      <div style="text-align:center;">
        <h2 class="works-h2 scroll-rev-y-line-trigger" style="margin: 1.25rem auto 3rem; width:fit-content;" data-del="120">
          <span class="rev-y-line-wrap"><span class="rev-y-line">Selected Work</span></span>
        </h2>
      </div>
      <ul class="works-grid">
        <li class="work-item scroll-rev-y" data-tr="48" data-del="0">
          <a href="#" class="work-card" style="display:block;">
            <div style="display:flex; justify-content:space-between; font-size:.75rem; text-transform:uppercase; letter-spacing:.025em; color:rgba(255,255,255,.45); position:relative; z-index:10;">
              <span>Branding — 2025</span>
              <div class="work-badge"><svg viewBox="0 0 24 24" style="width:1.25rem; height:1.25rem; stroke-width:2; stroke-linecap:round; stroke-linejoin:round;" class="stroke-only"><use href="#i-arrow-ur"/></svg></div>
            </div>
            <div style="position:absolute; inset:0; display:grid; place-items:center; pointer-events:none;">
              <span style="font-size:4.5rem; color:rgba(255,255,255,.9); display:flex; align-items:flex-start;">
                <svg viewBox="0 0 48 48" class="fill-only"><use href="#i-logo"/></svg>
                <span style="font-size:.75rem; color:rgba(255,255,255,.6); margin-left:.125rem;">®</span>
              </span>
            </div>
            <div style="position:absolute; inset-inline:1.5rem; bottom:1.5rem;" class="sm-bottom-2rem">
              <h3 style="font-size:1.5rem; font-weight:500; letter-spacing:-.01em;" class="sm-text-xl">Aster Labs</h3>
              <p style="margin-top:.5rem; max-width:28rem; font-size:.875rem; color:rgba(255,255,255,.55);">A complete identity and go-to-market system for a fast-moving research startup.</p>
              <div style="margin-top:1.25rem; display:flex; flex-wrap:wrap; gap:.5rem;">
                <span class="tag-chip tone-light">Branding</span><span class="tag-chip tone-light">Strategy</span><span class="tag-chip tone-light">Design</span>
              </div>
            </div>
          </a>
        </li>
        <li class="work-item scroll-rev-y" data-tr="48" data-del="90">
          <a href="#" class="work-card" style="display:block;">
            <div style="display:flex; justify-content:space-between; font-size:.75rem; text-transform:uppercase; letter-spacing:.025em; color:rgba(255,255,255,.45); position:relative; z-index:10;">
              <span>Product — 2024</span>
              <div class="work-badge"><svg viewBox="0 0 24 24" style="width:1.25rem; height:1.25rem; stroke-width:2; stroke-linecap:round; stroke-linejoin:round;" class="stroke-only"><use href="#i-arrow-ur"/></svg></div>
            </div>
            <div style="position:absolute; inset:0; display:grid; place-items:center; pointer-events:none;">
              <span style="font-size:4.5rem; color:rgba(255,255,255,.9); display:flex; align-items:flex-start;">
                <svg viewBox="0 0 48 48" class="fill-only"><use href="#i-logo"/></svg>
                <span style="font-size:.75rem; color:rgba(255,255,255,.6); margin-left:.125rem;">®</span>
              </span>
            </div>
            <div style="position:absolute; inset-inline:1.5rem; bottom:1.5rem;" class="sm-bottom-2rem">
              <h3 style="font-size:1.5rem; font-weight:500; letter-spacing:-.01em;" class="sm-text-xl">Nova Finance</h3>
              <p style="margin-top:.5rem; max-width:28rem; font-size:.875rem; color:rgba(255,255,255,.55);">A finance platform reimagined — clear data, calm interfaces, and effortless flows.</p>
              <div style="margin-top:1.25rem; display:flex; flex-wrap:wrap; gap:.5rem;">
                <span class="tag-chip tone-light">Product Design</span><span class="tag-chip tone-light">Web App</span><span class="tag-chip tone-light">QA</span>
              </div>
            </div>
          </a>
        </li>
        <li class="work-item scroll-rev-y" data-tr="48" data-del="180">
          <a href="#" class="work-card" style="display:block;">
            <div style="display:flex; justify-content:space-between; font-size:.75rem; text-transform:uppercase; letter-spacing:.025em; color:rgba(255,255,255,.45); position:relative; z-index:10;">
              <span>Identity — 2023</span>
              <div class="work-badge"><svg viewBox="0 0 24 24" style="width:1.25rem; height:1.25rem; stroke-width:2; stroke-linecap:round; stroke-linejoin:round;" class="stroke-only"><use href="#i-arrow-ur"/></svg></div>
            </div>
            <div style="position:absolute; inset:0; display:grid; place-items:center; pointer-events:none;">
              <span style="font-size:4.5rem; color:rgba(255,255,255,.9); display:flex; align-items:flex-start;">
                <svg viewBox="0 0 48 48" class="fill-only"><use href="#i-logo"/></svg>
                <span style="font-size:.75rem; color:rgba(255,255,255,.6); margin-left:.125rem;">®</span>
              </span>
            </div>
            <div style="position:absolute; inset-inline:1.5rem; bottom:1.5rem;" class="sm-bottom-2rem">
              <h3 style="font-size:1.5rem; font-weight:500; letter-spacing:-.01em;" class="sm-text-xl">Helio Studio</h3>
              <p style="margin-top:.5rem; max-width:28rem; font-size:.875rem; color:rgba(255,255,255,.55);">A bold visual identity and art direction system built to scale across every surface.</p>
              <div style="margin-top:1.25rem; display:flex; flex-wrap:wrap; gap:.5rem;">
                <span class="tag-chip tone-light">Brand Identity</span><span class="tag-chip tone-light">Art Direction</span>
              </div>
            </div>
          </a>
        </li>
        <li class="work-item scroll-rev-y" data-tr="48" data-del="270">
          <a href="#" class="work-card" style="display:block;">
            <div style="display:flex; justify-content:space-between; font-size:.75rem; text-transform:uppercase; letter-spacing:.025em; color:rgba(255,255,255,.45); position:relative; z-index:10;">
              <span>Mobile — 2023</span>
              <div class="work-badge"><svg viewBox="0 0 24 24" style="width:1.25rem; height:1.25rem; stroke-width:2; stroke-linecap:round; stroke-linejoin:round;" class="stroke-only"><use href="#i-arrow-ur"/></svg></div>
            </div>
            <div style="position:absolute; inset:0; display:grid; place-items:center; pointer-events:none;">
              <span style="font-size:4.5rem; color:rgba(255,255,255,.9); display:flex; align-items:flex-start;">
                <svg viewBox="0 0 48 48" class="fill-only"><use href="#i-logo"/></svg>
                <span style="font-size:.75rem; color:rgba(255,255,255,.6); margin-left:.125rem;">®</span>
              </span>
            </div>
            <div style="position:absolute; inset-inline:1.5rem; bottom:1.5rem;" class="sm-bottom-2rem">
              <h3 style="font-size:1.5rem; font-weight:500; letter-spacing:-.01em;" class="sm-text-xl">Pulse Health</h3>
              <p style="margin-top:.5rem; max-width:28rem; font-size:.875rem; color:rgba(255,255,255,.55);">A wellness app grounded in research, shipped end to end from concept to release.</p>
              <div style="margin-top:1.25rem; display:flex; flex-wrap:wrap; gap:.5rem;">
                <span class="tag-chip tone-light">Mobile App</span><span class="tag-chip tone-light">UX Research</span><span class="tag-chip tone-light">Development</span>
              </div>
            </div>
          </a>
        </li>
      </ul>
    </div>
  </section>
  <style> @media (min-width: 640px) { .sm-bottom-2rem { inset-inline: 2rem !important; bottom: 2rem !important; } .sm-text-xl { font-size: 1.875rem !important; } } </style>
""")

html_parts.append("""
  <section id="services">
    <div class="shell services-shell">
      <div class="eyebrow tone-dark scroll-rev-y" data-tr="14"><div class="eyebrow-dot"></div>Services</div>
      <h2 class="services-h2 scroll-rev-y-line-trigger" data-del="120">
        <span class="rev-y-line-wrap"><span class="rev-y-line">What we do best</span></span>
      </h2>
      <ul>
        <li class="service-row-wrap scroll-rev-y" data-tr="24" data-del="0">
          <a href="#" class="service-item" style="display:block;">
            <div class="service-row">
              <div style="width:1.75rem; font-size:.875rem; font-weight:500; color:rgba(17,17,17,.4);" class="sm-w-2.5rem">01</div>
              <h3 style="flex:1; font-size:1.5rem; font-weight:500; letter-spacing:-.01em;" class="md-text-2xl">Software Development</h3>
              <p style="max-width:20rem; font-size:.875rem; color:rgba(17,17,17,.55);" class="hidden lg-block">Scalable web & mobile products built to last.</p>
              <div class="service-badge"><svg viewBox="0 0 24 24" style="width:1.25rem; height:1.25rem; stroke-width:2; stroke-linecap:round; stroke-linejoin:round;" class="stroke-only"><use href="#i-arrow-ur"/></svg></div>
            </div>
          </a>
        </li>
        <li class="service-row-wrap scroll-rev-y" data-tr="24" data-del="80">
          <a href="#" class="service-item" style="display:block;">
            <div class="service-row">
              <div style="width:1.75rem; font-size:.875rem; font-weight:500; color:rgba(17,17,17,.4);" class="sm-w-2.5rem">02</div>
              <h3 style="flex:1; font-size:1.5rem; font-weight:500; letter-spacing:-.01em;" class="md-text-2xl">Product Design</h3>
              <p style="max-width:20rem; font-size:.875rem; color:rgba(17,17,17,.55);" class="hidden lg-block">Interfaces that feel effortless and look sharp.</p>
              <div class="service-badge"><svg viewBox="0 0 24 24" style="width:1.25rem; height:1.25rem; stroke-width:2; stroke-linecap:round; stroke-linejoin:round;" class="stroke-only"><use href="#i-arrow-ur"/></svg></div>
            </div>
          </a>
        </li>
        <li class="service-row-wrap scroll-rev-y" data-tr="24" data-del="160">
          <a href="#" class="service-item" style="display:block;">
            <div class="service-row">
              <div style="width:1.75rem; font-size:.875rem; font-weight:500; color:rgba(17,17,17,.4);" class="sm-w-2.5rem">03</div>
              <h3 style="flex:1; font-size:1.5rem; font-weight:500; letter-spacing:-.01em;" class="md-text-2xl">Quality Assurance</h3>
              <p style="max-width:20rem; font-size:.875rem; color:rgba(17,17,17,.55);" class="hidden lg-block">Rigorous testing for flawless, confident releases.</p>
              <div class="service-badge"><svg viewBox="0 0 24 24" style="width:1.25rem; height:1.25rem; stroke-width:2; stroke-linecap:round; stroke-linejoin:round;" class="stroke-only"><use href="#i-arrow-ur"/></svg></div>
            </div>
          </a>
        </li>
        <li class="service-row-wrap scroll-rev-y" data-tr="24" data-del="240">
          <a href="#" class="service-item" style="display:block;">
            <div class="service-row">
              <div style="width:1.75rem; font-size:.875rem; font-weight:500; color:rgba(17,17,17,.4);" class="sm-w-2.5rem">04</div>
              <h3 style="flex:1; font-size:1.5rem; font-weight:500; letter-spacing:-.01em;" class="md-text-2xl">Consulting</h3>
              <p style="max-width:20rem; font-size:.875rem; color:rgba(17,17,17,.55);" class="hidden lg-block">Strategy and direction for ambitious teams.</p>
              <div class="service-badge"><svg viewBox="0 0 24 24" style="width:1.25rem; height:1.25rem; stroke-width:2; stroke-linecap:round; stroke-linejoin:round;" class="stroke-only"><use href="#i-arrow-ur"/></svg></div>
            </div>
          </a>
        </li>
      </ul>
    </div>
  </section>
  <style> @media (min-width: 640px) { .sm-w-2\\.5rem { width: 2.5rem !important; } } @media (min-width: 768px) { .md-text-2xl { font-size: 2.25rem !important; } } @media (max-width: 1023px) { .lg-block { display: none !important; } } </style>

  <section>
    <div class="shell stats-shell">
      <div class="stats-panel scroll-rev-scale" data-tr="40">
        <div class="eyebrow tone-light"><div class="eyebrow-dot"></div>By the numbers</div>
        <h2 class="stats-h2 scroll-rev-y-line-trigger" data-del="120">
          <span class="rev-y-line-wrap"><span class="rev-y-line">Proof in the work,</span></span><br>
          <span class="rev-y-line-wrap"><span class="rev-y-line">not the words.</span></span>
        </h2>
        <ul class="stats-grid">
          <li class="scroll-rev-y" data-tr="20" data-del="0">
            <div class="stat-num stat-count" data-target="150" data-suf="+">0+</div>
            <div style="margin-top:.75rem; font-size:.875rem; color:rgba(255,255,255,.55);">Projects delivered</div>
          </li>
          <li class="scroll-rev-y" data-tr="20" data-del="90">
            <div class="stat-num stat-count" data-target="98" data-suf="%">0%</div>
            <div style="margin-top:.75rem; font-size:.875rem; color:rgba(255,255,255,.55);">Client retention</div>
          </li>
          <li class="scroll-rev-y" data-tr="20" data-del="180">
            <div class="stat-num stat-count" data-target="12" data-suf="">0</div>
            <div style="margin-top:.75rem; font-size:.875rem; color:rgba(255,255,255,.55);">Years of craft</div>
          </li>
          <li class="scroll-rev-y" data-tr="20" data-del="270">
            <div class="stat-num stat-count" data-target="40" data-suf="+">0+</div>
            <div style="margin-top:.75rem; font-size:.875rem; color:rgba(255,255,255,.55);">Team members</div>
          </li>
        </ul>
      </div>
    </div>
  </section>
</main>

<footer>
  <div class="shell footer-shell">
    <div class="footer-cta-row">
      <h2 class="footer-h2 scroll-rev-y-line-trigger" data-del="0" data-stagger="100">
        <span class="rev-y-line-wrap"><span class="rev-y-line foot-line-rev" data-stagger="0">Have a project in</span></span><br>
        <span class="rev-y-line-wrap"><span class="rev-y-line foot-line-rev" data-stagger="100">mind? Let's get to work.</span></span>
      </h2>
      <button class="pill-button variant-light has-arrow" onclick="openModal()">
        <span class="pill-inner">Start a project <span class="btn-badge"><svg viewBox="0 0 24 24" class="badge-icon up-right stroke-only" style="stroke-width:2; stroke-linecap:round; stroke-linejoin:round;"><use href="#i-arrow-ur"/></svg></span></span>
      </button>
    </div>
    <div class="footer-cols">
      <div>
        <div style="font-size:1.125rem; font-weight:600; display:flex; align-items:center; gap:0.5rem; margin-bottom:1rem;">
          <svg viewBox="0 0 48 48" style="width:1.25rem; height:1.25rem;" class="fill-only"><use href="#i-logo"/></svg>
          Lumora
        </div>
        <p style="max-width:20rem; font-size:.875rem; color:rgba(255,255,255,.55);">An independent studio crafting brands, products, and the systems that connect them.</p>
      </div>
      <div>
        <div style="font-size:.75rem; text-transform:uppercase; letter-spacing:.025em; color:rgba(255,255,255,.4); margin-bottom:1.5rem;">Company</div>
        <ul style="display:flex; flex-direction:column; gap:.75rem; font-size:.875rem;">
          <li><a class="anim-link" onclick="scrollToId('about')"><span class="anim-link-inner">About</span></a></li>
          <li><a class="anim-link" onclick="scrollToId('careers')"><span class="anim-link-inner">Careers</span></a></li>
          <li><a class="anim-link" onclick="scrollToId('partners')"><span class="anim-link-inner">Partners</span></a></li>
          <li><a class="anim-link" onclick="openModal()"><span class="anim-link-inner">Contact</span></a></li>
        </ul>
      </div>
      <div>
        <div style="font-size:.75rem; text-transform:uppercase; letter-spacing:.025em; color:rgba(255,255,255,.4); margin-bottom:1.5rem;">Services</div>
        <ul style="display:flex; flex-direction:column; gap:.75rem; font-size:.875rem;">
          <li><a class="anim-link" onclick="scrollToId('development')"><span class="anim-link-inner">Development</span></a></li>
          <li><a class="anim-link" onclick="scrollToId('design')"><span class="anim-link-inner">Design</span></a></li>
          <li><a class="anim-link" onclick="scrollToId('qa')"><span class="anim-link-inner">Quality Assurance</span></a></li>
          <li><a class="anim-link" onclick="scrollToId('consulting')"><span class="anim-link-inner">Consulting</span></a></li>
        </ul>
      </div>
      <div>
        <div style="font-size:.75rem; text-transform:uppercase; letter-spacing:.025em; color:rgba(255,255,255,.4); margin-bottom:1.5rem;">Social</div>
        <ul style="display:flex; flex-direction:column; gap:.75rem; font-size:.875rem;">
          <li><a href="#" class="anim-link"><span class="anim-link-inner">X / Twitter</span></a></li>
          <li><a href="#" class="anim-link"><span class="anim-link-inner">Behance</span></a></li>
          <li><a href="#" class="anim-link"><span class="anim-link-inner">Dribbble</span></a></li>
          <li><a href="#" class="anim-link"><span class="anim-link-inner">LinkedIn</span></a></li>
        </ul>
      </div>
    </div>
    <div class="footer-legal-bar">
      <div>© 2025 Lumora Studio. All rights reserved.</div>
      <div style="display:flex; gap:1.5rem;">
        <a class="anim-link legal-link" onclick="scrollToId('privacy')"><span class="anim-link-inner">Privacy</span></a>
        <a class="anim-link legal-link" onclick="scrollToId('terms')"><span class="anim-link-inner">Terms</span></a>
      </div>
    </div>
  </div>
  <div class="footer-watermark">LUMORA</div>
</footer>
""")

html_parts.append("""
<div class="nav-menu" id="nav-menu" role="dialog" aria-modal="true">
  <div class="shell" style="display:flex; align-items:center; justify-content:space-between; padding:1.25rem;" id="nav-menu-top">
    <div style="font-size:1.125rem; font-weight:600; display:flex; align-items:center; gap:0.5rem;">
      <svg viewBox="0 0 48 48" style="width:1.25rem; height:1.25rem; color:#cf8047;" class="fill-only"><use href="#i-logo"/></svg> Lumora
    </div>
    <button class="menu-close-btn" onclick="closeMenu()">
      <svg viewBox="0 0 24 24" style="width:.875rem; height:.875rem; stroke-width:2; stroke-linecap:round;" class="stroke-only"><use href="#i-x"/></svg> Close
    </button>
  </div>
  <style> @media (min-width: 640px) { #nav-menu-top { padding: 1.5rem 2rem !important; } } </style>
  <div class="shell" style="flex:1; display:flex; flex-direction:column; justify-content:center;">
    <ul style="display:flex; flex-direction:column; gap:.25rem;">
      <li><button class="nav-menu-item" style="width:100%; transition-delay:80ms;" onclick="handleMenuNav('home')"><span class="nav-menu-item-group"><span class="nav-menu-index">01</span> Home</span></button></li>
      <li><button class="nav-menu-item" style="width:100%; transition-delay:125ms;" onclick="handleMenuNav('works')"><span class="nav-menu-item-group"><span class="nav-menu-index">02</span> Work</span></button></li>
      <li><button class="nav-menu-item" style="width:100%; transition-delay:170ms;" onclick="handleMenuNav('services')"><span class="nav-menu-item-group"><span class="nav-menu-index">03</span> Services</span></button></li>
      <li><button class="nav-menu-item" style="width:100%; transition-delay:215ms;" onclick="handleMenuNav('about')"><span class="nav-menu-item-group"><span class="nav-menu-index">04</span> Studio</span></button></li>
      <li><button class="nav-menu-item" style="width:100%; transition-delay:260ms;" onclick="handleMenuNav('careers')"><span class="nav-menu-item-group"><span class="nav-menu-index">05</span> Careers</span></button></li>
      <li><button class="nav-menu-item" style="width:100%; transition-delay:305ms;" onclick="closeMenu(); openModal();"><span class="nav-menu-item-group"><span class="nav-menu-index">06</span> Contact</span></button></li>
    </ul>
  </div>
  <div class="shell nav-menu-bottom" style="display:flex; flex-direction:column; gap:.75rem; border-top:1px solid rgba(255,255,255,.1); padding:1.5rem 1.25rem; font-size:.75rem; text-transform:uppercase; letter-spacing:.025em; color:rgba(255,255,255,.45);">
    <div style="flex:1;">Local time — <span class="clock-time" style="color:inherit; font-weight:normal;"></span></div>
    <button style="color:rgba(255,255,255,.7); text-align:left; transition:color .3s;" onmouseover="this.style.textDecoration='underline'; this.style.color='#fff';" onmouseout="this.style.textDecoration='none'; this.style.color='rgba(255,255,255,.7)';" onclick="closeMenu(); openModal();">Start a project →</button>
  </div>
  <style> @media (min-width: 640px) { .nav-menu-bottom { flex-direction: row !important; justify-content: space-between !important; padding-inline: 2rem !important; } .nav-menu-bottom button { text-align: right !important; } } </style>
</div>

<div class="req-modal" id="req-modal" role="dialog" aria-modal="true" onclick="closeModal()">
  <div class="req-panel" id="req-panel" onclick="event.stopPropagation()">
    <button class="req-close" aria-label="Close" onclick="closeModal()"><svg viewBox="0 0 24 24" style="width:1.25rem; height:1.25rem; stroke-width:2; stroke-linecap:round;" class="stroke-only"><use href="#i-x"/></svg></button>
    <div id="req-form-state">
      <div style="margin-bottom:1.5rem; display:flex; flex-direction:column; gap:.375rem;">
        <div style="display:inline-flex; align-items:center; gap:.5rem; font-size:.875rem; font-weight:500; color:rgba(17,17,17,.6);">
          <div style="width:.375rem; height:.375rem; border-radius:var(--radius-pill); background:#b15f2c;"></div>Start a project
        </div>
        <h2 style="font-size:1.5rem; font-weight:600; letter-spacing:-.01em;" class="sm-text-xl">Tell us what you're building.</h2>
      </div>
      <form id="req-form" style="display:flex; flex-direction:column; gap:1rem;" onsubmit="handleFormSubmit(event)">
        <label>
          <div style="font-size:.75rem; font-weight:500; text-transform:uppercase; letter-spacing:.025em; color:rgba(17,17,17,.5); margin-bottom:.375rem;">Name</div>
          <input type="text" class="req-input" required placeholder="Your name">
        </label>
        <label>
          <div style="font-size:.75rem; font-weight:500; text-transform:uppercase; letter-spacing:.025em; color:rgba(17,17,17,.5); margin-bottom:.375rem;">Email</div>
          <input type="email" class="req-input" required placeholder="you@company.com">
        </label>
        <label>
          <div style="font-size:.75rem; font-weight:500; text-transform:uppercase; letter-spacing:.025em; color:rgba(17,17,17,.5); margin-bottom:.375rem;">Project</div>
          <textarea class="req-input" rows="4" required style="resize:none;" placeholder="A few words about your project, timeline, and budget."></textarea>
        </label>
        <div style="margin-top:.5rem; display:flex; align-items:center; justify-content:space-between; gap:1rem;">
          <div style="font-size:.75rem; color:rgba(17,17,17,.45);">We reply within one business day.</div>
          <button class="pill-button variant-dark has-arrow" type="submit" id="req-submit-btn">
            <span class="pill-inner"><span id="req-submit-lbl">Send request</span> <span class="btn-badge"><svg viewBox="0 0 24 24" class="badge-icon up-right stroke-only" style="stroke-width:2; stroke-linecap:round; stroke-linejoin:round;"><use href="#i-arrow-ur"/></svg></span></span>
          </button>
        </div>
      </form>
    </div>
    <div id="req-success-state" style="display:none; flex-direction:column; align-items:center; text-align:center; padding-block:2rem; gap:1rem;">
      <div style="width:3.5rem; height:3.5rem; display:grid; place-items:center; border-radius:var(--radius-pill); background:var(--ink); color:#cf8047; font-size:1.5rem;">
        <svg viewBox="0 0 48 48" class="fill-only"><use href="#i-logo"/></svg>
      </div>
      <h2 style="font-size:1.5rem; font-weight:600;">Request received</h2>
      <p style="max-width:32ch; font-size:.875rem; color:rgba(17,17,17,.6);">Thanks for reaching out — we'll get back to you within one business day.</p>
      <button class="pill-button variant-dark" onclick="closeModal()">
        <span class="pill-inner">Close</span>
      </button>
    </div>
  </div>
</div>
""")

html_parts.append("""
<script type="importmap">
{ "imports": { "lenis": "https://unpkg.com/lenis@1.3.23/dist/lenis.mjs" } }
</script>
<script type="module">
import Lenis from 'lenis';

// Adaptive Grid
function applyAdaptiveGrid(){
  const FONT_BASE = 16, baseWidth = 1920, coef = 0.6666;
  const w = window.innerWidth;
  const widthReduction = ((baseWidth - w) / baseWidth) * 100;
  const size = FONT_BASE - (FONT_BASE * (widthReduction * coef)) / 100;
  if (size > FONT_BASE) document.documentElement.style.fontSize = size + 'px';
  else document.documentElement.style.removeProperty('font-size');
}
applyAdaptiveGrid(); window.addEventListener('resize', applyAdaptiveGrid);

// Lenis
window.scrollTo(0, 0);
const lenis = new Lenis({ smoothWheel: true });
function raf(t){ lenis.raf(t); requestAnimationFrame(raf); }
requestAnimationFrame(raf);

let scrollEnabled = true;
window.stopScroll = function() {
  if(!scrollEnabled) return;
  scrollEnabled = false;
  lenis.stop();
  document.documentElement.style.position = 'relative';
  document.documentElement.style.overflow = 'hidden';
  document.documentElement.style.height = '100%';
}
window.startScroll = function() {
  if(scrollEnabled) return;
  scrollEnabled = true;
  lenis.start();
  document.documentElement.style.position = '';
  document.documentElement.style.overflow = '';
  document.documentElement.style.height = '';
}

window.scrollToId = function(id) {
  const el = document.getElementById(id);
  if (!el) return;
  const top = el.getBoundingClientRect().top + window.pageYOffset;
  stopScroll();
  setTimeout(() => {
    window.scrollTo({ top, behavior: 'smooth' });
    setTimeout(startScroll, 100);
  }, 50);
}

// Global Ready State
let introReady = false;

// Loader
window.stopScroll();
const FILL_MS = 1300;
const pTrack = document.getElementById('loader-progress');
const pCount = document.getElementById('loader-count');
const lEl = document.getElementById('loader');
const lContent = document.getElementById('loader-content');
let startTime = null;

function easeInOutCubic(t) { return t < .5 ? 4 * t * t * t : 1 - Math.pow(-2 * t + 2, 3) / 2; }

function loaderStep(timestamp) {
  if (!startTime) startTime = timestamp;
  let t = Math.min((timestamp - startTime) / FILL_MS, 1);
  let p = Math.round(easeInOutCubic(t) * 100);
  pTrack.style.width = p + '%';
  pCount.textContent = p.toString().padStart(3, '0');
  
  if (t < 1) requestAnimationFrame(loaderStep);
  else {
    lEl.style.transform = 'translateY(-100%)';
    lContent.style.opacity = '0';
    lContent.style.transform = 'translateY(-12px)';
    setTimeout(() => {
      introReady = true;
      window.startScroll();
      lEl.remove();
      document.dispatchEvent(new CustomEvent('introReady'));
    }, 700);
  }
}
requestAnimationFrame(loaderStep);

// Clock
function updateClock() {
  const d = new Date();
  let h = d.getHours();
  const m = d.getMinutes().toString().padStart(2, '0');
  const ampm = h >= 12 ? 'pm' : 'am';
  h = h % 12 || 12;
  const timeStr = `${h}:${m}${ampm}`;
  const months = ["January","February","March","April","May","June","July","August","September","October","November","December"];
  const dateStr = `${d.getDate()} ${months[d.getMonth()]}, ${d.getFullYear()}`;
  document.querySelectorAll('.clock-time').forEach(el => el.textContent = timeStr);
  document.querySelectorAll('.clock-date').forEach(el => el.textContent = dateStr);
}
setInterval(updateClock, 1000);
// Don't initialize until ready or just let it init? 
// The fallback should show until the first tick, but we can do it now:
// updateClock(); // if we want immediate, but spec says "Until first tick show fallbacks" so we wait 1s.

// Reveals
const isReduced = window.matchMedia('(prefers-reduced-motion: reduce)').matches;

// Text word split for About statement
const aboutEl = document.getElementById('about-statement');
const aboutText = "We partner with ambitious teams to ship digital products, brand systems, and the strategy that holds them together.";
const words = aboutText.split(' ');
let html = '';
words.forEach((w, i) => {
  const colorStyle = i >= 8 ? 'color:#8d8d8d;' : '';
  const delay = i * 35;
  html += `<span class="word-wrap"><span class="word-inner rev-word" style="${colorStyle} transition-delay:${delay}ms;">${w}</span></span> `;
});
aboutEl.innerHTML = html;

function applyDelaysAndInit(elements) {
  elements.forEach(el => {
    if (isReduced) { el.classList.add('is-ready'); return; }
    const del = el.getAttribute('data-delay') || el.getAttribute('data-del') || '0';
    if(el.classList.contains('rev-y') || el.classList.contains('rev-scale')) {
      el.style.transitionDelay = del + 'ms';
    }
  });
}

function initReveals() {
  const observer = new IntersectionObserver((entries) => {
    entries.forEach(ent => {
      if(ent.isIntersecting) {
        const el = ent.target;
        el.classList.add('is-ready');
        observer.unobserve(el);
      }
    });
  }, { threshold: 0.1, rootMargin: '0px 0px -50px 0px' });
  
  // Elements gated on ready that are in hero or header
  const heroEls = document.querySelectorAll('.rev-y, .rev-scale');
  applyDelaysAndInit(heroEls);
  document.addEventListener('introReady', () => {
    heroEls.forEach(el => {
      if(!el.classList.contains('scroll-rev-y')) el.classList.add('is-ready');
    });
    // Staggered hero lines
    document.querySelectorAll('.hero-line-rev').forEach(el => {
      if (!isReduced) el.style.transitionDelay = (250 + parseInt(el.getAttribute('data-stagger'))) + 'ms';
      el.closest('.rev-y-line-wrap').classList.add('is-ready');
    });
  });

  // Scroll revealed elements
  document.querySelectorAll('.scroll-rev-y').forEach(el => {
    if(!isReduced) {
      el.classList.add('rev-y');
      let tr = el.getAttribute('data-tr') || '14';
      el.style.transform = `translateY(${tr}px)`;
      if(el.getAttribute('data-del')) el.style.transitionDelay = el.getAttribute('data-del') + 'ms';
    }
    observer.observe(el);
  });
  
  document.querySelectorAll('.scroll-rev-scale').forEach(el => {
    if(!isReduced) {
      el.classList.add('rev-scale');
      let tr = el.getAttribute('data-tr') || '16';
      el.style.transform = `translateY(${tr}px) scale(0.96)`;
    }
    observer.observe(el);
  });

  document.querySelectorAll('.scroll-rev-y-line-trigger').forEach(el => {
    let del = parseInt(el.getAttribute('data-del') || '0');
    el.querySelectorAll('.rev-y-line').forEach(line => {
      if(!isReduced) {
        let stagger = parseInt(line.getAttribute('data-stagger') || '0');
        line.style.transitionDelay = (del + stagger) + 'ms';
      }
    });
    observer.observe(el);
  });

  document.querySelectorAll('.scroll-rev-word-trigger').forEach(el => {
    observer.observe(el);
  });
}
initReveals();

// Carousel
const carouselItems = [
  {caption:"Conversion design", title:"Crafted to convert."},
  {caption:"Engineering", title:"Built to scale."},
  {caption:"Brand systems", title:"Designed to last."}
];
let cIdx = 0;
const slot = document.getElementById('carousel-slot');
const dots = document.querySelectorAll('.hero-card-dot');

function renderCarousel(idx, dir=0) {
  const it = carouselItems[idx];
  const oldEl = slot.firstElementChild;
  const newEl = document.createElement('div');
  newEl.style.position = 'absolute';
  newEl.style.inset = '0';
  newEl.style.display = 'flex';
  newEl.style.flexDirection = 'column';
  newEl.style.justifyContent = 'space-between';
  newEl.innerHTML = `<div class="hero-card-caption">${it.caption}</div><div class="hero-card-title">${it.title}</div>`;
  
  if (isReduced || !oldEl) {
    if (oldEl) oldEl.remove();
    slot.appendChild(newEl);
  } else {
    // animate swap
    const offset = 14;
    newEl.style.opacity = '0';
    newEl.style.transform = `translateY(${dir>0 ? offset : -offset}px)`;
    newEl.style.transition = 'opacity 0.4s cubic-bezier(.22,1,.36,1), transform 0.4s cubic-bezier(.22,1,.36,1)';
    slot.appendChild(newEl);
    
    oldEl.style.transition = 'opacity 0.4s cubic-bezier(.22,1,.36,1), transform 0.4s cubic-bezier(.22,1,.36,1)';
    
    requestAnimationFrame(() => {
      newEl.style.opacity = '1';
      newEl.style.transform = 'translateY(0)';
      oldEl.style.opacity = '0';
      oldEl.style.transform = `translateY(${dir>0 ? -offset : offset}px)`;
      setTimeout(() => oldEl.remove(), 400);
    });
  }
  
  dots.forEach((d, i) => d.classList.toggle('active', i === idx));
}
renderCarousel(cIdx);
window.carouselNext = () => { cIdx = (cIdx + 1) % carouselItems.length; renderCarousel(cIdx, 1); };
window.carouselPrev = () => { cIdx = (cIdx - 1 + carouselItems.length) % carouselItems.length; renderCarousel(cIdx, -1); };

// Stats Count-up
const statObserver = new IntersectionObserver((entries) => {
  entries.forEach(ent => {
    if(ent.isIntersecting) {
      // It's in view, let scroll handler deal with it
    }
  });
}, { threshold: 0 });

const statCounters = document.querySelectorAll('.stat-count');
statCounters.forEach(el => statObserver.observe(el));

lenis.on('scroll', () => {
  const wh = window.innerHeight;
  let now = Date.now();
  statCounters.forEach(el => {
    let lastTime = el.dataset.lastTime || 0;
    if (now - lastTime < 30) return; // throttle
    const rect = el.getBoundingClientRect();
    const start = wh; 
    const end = wh / 2;
    // progress: 0 at start (top hits bottom), 1 at end (center hits center)
    const top = rect.top;
    const center = rect.top + rect.height/2;
    let p = 0;
    if (top < start && center > end) {
      p = (start - top) / (start - end);
      // center offset adjust: when top hits start, p=0. when center hits end, p=1
      // Top hits start: rect.top = wh.
      // Center hits end: rect.top + h/2 = wh/2 => rect.top = wh/2 - h/2.
      const dist = wh - (wh/2 - rect.height/2);
      p = (wh - rect.top) / dist;
    } else if (center <= end) { p = 1; }
    
    p = Math.max(0, Math.min(1, p));
    const target = parseFloat(el.getAttribute('data-target'));
    const suf = el.getAttribute('data-suf');
    const val = Math.round(p * target);
    
    if (el.dataset.val != val) {
      el.textContent = val + suf;
      el.dataset.val = val;
      el.dataset.lastTime = now;
    }
  });
});

// Liquid Reveal
const dpr = Math.min(window.devicePixelRatio || 1, 2);
const canvas = document.getElementById('liquid-canvas');
const container = document.getElementById('liquid-container');
const brushRadius = 143;
const decay = 0.016;

if (!isReduced && canvas && container) {
  const ctx = canvas.getContext('2d', { willReadFrequently: true });
  let coverCanvas = document.createElement('canvas');
  let coverCtx = coverCanvas.getContext('2d');
  let brushCanvas = document.createElement('canvas');
  let brushCtx = brushCanvas.getContext('2d');
  
  const diam = Math.ceil(brushRadius * dpr * 2);
  brushCanvas.width = diam;
  brushCanvas.height = diam;
  
  let w = 0, h = 0;
  const afterImg = new Image();
  afterImg.crossOrigin = "anonymous";
  afterImg.src = "https://api.getlayers.ai/storage/v1/object/public/public/assets/lumora-e8b711fc68/hero/before.jpg";
  
  function resize() {
    const rect = container.getBoundingClientRect();
    w = rect.width * dpr;
    h = rect.height * dpr;
    canvas.width = w; canvas.height = h;
    coverCanvas.width = w; coverCanvas.height = h;
    
    if(afterImg.complete && afterImg.naturalWidth) drawCover();
  }
  
  function drawCover() {
    coverCtx.clearRect(0,0,w,h);
    const imgRatio = afterImg.naturalWidth / afterImg.naturalHeight;
    const boxRatio = w / h;
    let dw, dh, dx=0, dy=0;
    if(imgRatio > boxRatio) {
      dh = h; dw = h * imgRatio; dx = (w - dw)/2;
    } else {
      dw = w; dh = w / imgRatio; dy = (h - dh)/2;
    }
    coverCtx.drawImage(afterImg, dx, dy, dw, dh);
  }
  
  afterImg.onload = drawCover;
  
  const resizeObs = new ResizeObserver(resize);
  resizeObs.observe(container);
  resize();
  
  let points = [];
  let idle = 0;
  let lastPos = null;
  
  window.addEventListener('pointermove', (e) => {
    if (!introReady) return;
    const rect = canvas.getBoundingClientRect();
    const cx = (e.clientX - rect.left) * dpr;
    const cy = (e.clientY - rect.top) * dpr;
    
    const rad = brushRadius * dpr;
    if (cx < -rad || cx > w+rad || cy < -rad || cy > h+rad) {
      lastPos = null; return;
    }
    
    if (!lastPos) {
      points.push({x:cx, y:cy});
    } else {
      const dx = cx - lastPos.x;
      const dy = cy - lastPos.y;
      const dist = Math.sqrt(dx*dx + dy*dy);
      const step = Math.max(rad * 0.3, 1);
      const n = Math.min(Math.ceil(dist / step), 60);
      for(let i=1; i<=n; i++) {
        points.push({ x: lastPos.x + dx*(i/n), y: lastPos.y + dy*(i/n) });
      }
    }
    lastPos = {x:cx, y:cy};
  });
  
  function tick() {
    if (points.length > 0) idle = 0;
    else idle++;
    
    if (idle <= 120) {
      const drawing = points.length > 0;
      const fade = drawing ? decay : Math.min(decay + idle*0.004, 0.5);
      
      ctx.globalCompositeOperation = 'destination-out';
      ctx.fillStyle = `rgba(0,0,0,${fade})`;
      ctx.fillRect(0,0,w,h);
      
      if (drawing) {
        const rad = brushRadius * dpr;
        const pts = [...points];
        points = [];
        
        for (const pt of pts) {
          brushCtx.clearRect(0,0,diam,diam);
          brushCtx.globalCompositeOperation = 'source-over';
          
          const grad = brushCtx.createRadialGradient(rad, rad, 0, rad, rad, rad);
          grad.addColorStop(0, 'rgba(255,255,255,1)');
          grad.addColorStop(0.55, 'rgba(255,255,255,.82)');
          grad.addColorStop(1, 'rgba(255,255,255,0)');
          
          brushCtx.fillStyle = grad;
          brushCtx.fillRect(0,0,diam,diam);
          
          brushCtx.globalCompositeOperation = 'source-in';
          brushCtx.drawImage(coverCanvas, pt.x-rad, pt.y-rad, diam, diam, 0, 0, diam, diam);
          
          ctx.globalCompositeOperation = 'source-over';
          ctx.drawImage(brushCanvas, pt.x-rad, pt.y-rad);
        }
      }
      
      if (idle === 120) ctx.clearRect(0,0,w,h);
    }
    requestAnimationFrame(tick);
  }
  requestAnimationFrame(tick);
}

// Nav Menu
const navMenu = document.getElementById('nav-menu');
window.openMenu = function() {
  window.stopScroll();
  navMenu.classList.add('is-open');
  document.addEventListener('keydown', menuKeyHandler);
}
window.closeMenu = function() {
  navMenu.classList.remove('is-open');
  window.startScroll();
  document.removeEventListener('keydown', menuKeyHandler);
}
function menuKeyHandler(e) { if(e.key === 'Escape') window.closeMenu(); }
window.handleMenuNav = function(id) {
  window.closeMenu();
  setTimeout(() => window.scrollToId(id), 400);
}

// Request Modal
const modal = document.getElementById('req-modal');
const formState = document.getElementById('req-form-state');
const successState = document.getElementById('req-success-state');
const form = document.getElementById('req-form');
const submitBtn = document.getElementById('req-submit-btn');
const submitLbl = document.getElementById('req-submit-lbl');

window.openModal = function() {
  window.stopScroll();
  modal.classList.add('is-open');
  document.addEventListener('keydown', modalKeyHandler);
}
window.closeModal = function() {
  modal.classList.remove('is-open');
  window.startScroll();
  document.removeEventListener('keydown', modalKeyHandler);
  setTimeout(() => {
    formState.style.display = 'block';
    successState.style.display = 'none';
    form.reset();
  }, 400);
}
function modalKeyHandler(e) { if(e.key === 'Escape') window.closeModal(); }

window.handleFormSubmit = function(e) {
  e.preventDefault();
  submitLbl.textContent = 'Sending...';
  submitBtn.style.opacity = '0.7';
  submitBtn.style.pointerEvents = 'none';
  
  setTimeout(() => {
    submitLbl.textContent = 'Send request';
    submitBtn.style.opacity = '1';
    submitBtn.style.pointerEvents = 'auto';
    
    formState.style.display = 'none';
    successState.style.display = 'flex';
  }, 600);
}
</script>
</body>
</html>
""")

with open('/Users/davronnazira/.gemini/antigravity-ide/scratch/lumora/index.html', 'w') as f:
    f.write("".join(html_parts))


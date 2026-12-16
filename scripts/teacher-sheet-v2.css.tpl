/* Teacher sheet design (Dec 6, 2026): the master template for every website For Teachers section (all languages).
   Tokens follow the AERO 101 course page: SPMont/Montserrat, #171717 text, #111 headings, #0a4f78 accent, #f1f1f1 pane,
   1.12rem h3, and the AERO 101 Earth watermark (24%, multiply, same size and placement).
   Source: scripts/teacher-sheet-v2.css.tpl. scripts/teacher-sheet-v2.py (sync_css) expands it into batchb.css; the PDF script inlines it,
   so the website and the teacher PDFs share one design. @P@ = html body.pranjay.soln-page .teacher-box */
@P@ { --ts-ink:#171717; --ts-head:#111; --ts-accent:#0a4f78; --ts-tint:#e8f0f5; --ts-line:#8a9aa6; --ts-soft:#eceff1;
  position:relative; isolation:isolate; overflow:hidden; margin-block:1rem;
  font-family:SPMont, Montserrat, "Segoe UI", sans-serif; font-size:1rem; line-height:1.4; color:var(--ts-ink) !important;
  background:#f1f1f1 !important; border:1px solid rgba(23,23,23,.14) !important; border-radius:14px; padding:.75rem 1rem .85rem !important; }
@P@::before { content:"" !important; position:absolute; z-index:-1; pointer-events:none; width:min(86vw,860px); height:min(86vw,860px); aspect-ratio:1; max-width:none;
  inset-inline-end:-8%; top:0; opacity:.24; mix-blend-mode:multiply; border:0 solid transparent; background:none;
  border-image:url("assets/hero/earth-watermark.webp?v=20261129a") 0 fill / 1 / 0 stretch; }
@P@ :is(p,li,td,th,dd,figcaption,label,legend,span,strong) { font-family:inherit; }
@P@ :is(p,li,td,th,dd,figcaption,label,legend) { color:var(--ts-ink) !important; line-height:1.4; }
@P@ p { margin:.2rem 0 .45rem; }
@P@ ul, @P@ ol { margin:.15rem 0 .5rem; padding-inline-start:1.3rem; }
@P@ li { margin:.08rem 0; }
@P@ > h2 { margin:0 0 .3rem !important; font-size:1.5rem !important; line-height:1.2; font-weight:700; color:var(--ts-head) !important; }
@P@ .sol-top { margin:0; }
@P@ .ts-kicker { margin:.1rem 0 0; font-size:.75rem; font-weight:700; letter-spacing:.07em; text-transform:uppercase; color:var(--ts-accent) !important; }
@P@ .ts-title, @P@ h1 { margin:.1rem 0 .4rem; padding-bottom:.3rem; font-size:1.4rem !important; line-height:1.2; font-weight:700; color:var(--ts-head) !important; border-bottom:2px solid var(--ts-accent); }
@P@ .ts-title strong { font-weight:700; color:inherit !important; }
@P@ .ts-lead { margin:.25rem 0 .5rem; font-size:1.05rem; }
@P@ h3 { margin:1.1rem 0 .35rem !important; padding:0 0 .18rem; font-size:1.12rem !important; line-height:1.25; font-weight:700; color:var(--ts-head) !important; border-bottom:2px solid var(--ts-accent); background:none !important; }
@P@ h4 { margin:.75rem 0 .15rem !important; font-size:1rem !important; line-height:1.3; font-weight:700; color:var(--ts-head) !important; }
@P@ a { color:var(--ts-accent); }
@P@ .ts-made, @P@ .ts-review { margin:.55rem 0; padding:.4rem .8rem .45rem; background:var(--ts-tint); border:1px solid #b9cdd9; border-inline-start:4px solid var(--ts-accent); border-radius:6px; }
@P@ .ts-made h3, @P@ .ts-review h3 { margin:.05rem 0 .2rem !important; padding:0; border:0; font-size:1rem !important; color:var(--ts-accent) !important; }
@P@ .ts-made p, @P@ .ts-review p { margin:.15rem 0 .3rem; }
@P@ .ts-meta { font-size:.9em; }
@P@ .ts-planet { margin:.15rem 0; padding:.35rem .8rem; background:var(--ts-tint); border:1px solid #b9cdd9; border-inline-start:4px solid var(--ts-accent); border-radius:6px; }
@P@ .ts-table-wrap { margin:.3rem 0 .65rem; overflow-x:auto; max-width:100%; }
@P@ table.ts-table { width:100%; border-collapse:collapse; margin:0; font-size:.95em; line-height:1.35; }
@P@ table.ts-table caption { text-align:start; font-weight:700; padding:0 0 .2rem; }
@P@ table.ts-table :is(th,td) { padding:.28rem .5rem; border:1px solid var(--ts-line); text-align:start; vertical-align:top; background:transparent; }
@P@ table.ts-table thead th { background:#dfe6ea; color:var(--ts-head) !important; font-size:.9em; font-weight:700; }
@P@ table.ts-table tbody th { background:var(--ts-soft); font-weight:700; }
@P@ table.ts-table tr { break-inside:avoid; }
@P@ table.ts-glance thead th { background:var(--ts-accent); color:#fff !important; }
@P@ table.ts-glance tbody th { width:9.5rem; background:var(--ts-tint); font-size:.95em; }
@P@ table.ts-glance :is(th,td) { padding:.32rem .65rem; }
@P@ .ts-cite-cell a.ts-ref { position:relative; display:inline-block; padding:0 .2rem; font-weight:600; text-decoration:none; color:var(--ts-accent); }
@P@ .ts-cite-cell a.ts-ref::after { content:""; position:absolute; inset:-.7rem -.4rem; }
@P@ sup.ts-cite { position:relative; top:-.05em; font-size:.72em; line-height:0; vertical-align:super; font-weight:600; white-space:nowrap; }
@P@ sup.ts-cite a.ts-ref { position:relative; display:inline-block; min-width:.7em; padding:0 .12em; color:var(--ts-accent); text-decoration:none; font:inherit; background:none; border:0; }
@P@ sup.ts-cite a.ts-ref::after { content:""; position:absolute; inset:-1.1rem -.7rem; }
@P@ sup.ts-cite a.ts-ref:hover, @P@ sup.ts-cite a.ts-ref:focus-visible { text-decoration:underline; }
@P@ sup.ts-cite .ts-comma { padding:0 .02em; }
@P@ .ts-sources { margin:.25rem 0 .5rem; font-size:.92em; line-height:1.35; }
@P@ .ts-sources li { margin:.22rem 0; padding:.04rem .3rem; border-radius:4px; overflow-wrap:anywhere; scroll-margin-top:calc(var(--spn-h, 96px) + 3.5rem); }
@P@ .ts-sources li:target { background:#fff6cc; }
@P@ a.ts-back { position:relative; display:inline-block; margin-inline-start:.35rem; padding:0 .25rem; color:var(--ts-accent); text-decoration:none; font-weight:700; }
@P@ a.ts-back::after { content:""; position:absolute; inset:-.8rem -.6rem; }
@P@ .std-box { margin:.55rem 0; padding:.4rem .8rem .5rem !important; background:rgba(255,255,255,.55) !important; border:1px solid rgba(23,23,23,.18) !important; border-radius:8px; }
@P@ .std-box h3 { margin:.05rem 0 .15rem !important; padding:0; border:0; font-size:1rem !important; }
@P@ .std-box .std-note, @P@ .teacher-src { margin:.1rem 0 .3rem; font-size:.9em; }
@P@ .std-list { margin:0; padding-inline-start:1.2rem; }
@P@ .std-list li { margin:.15rem 0; }
@P@ :is(.ts-student,.ts-cards,.ts-key) { margin-top:1.3rem; padding-top:.05rem; border-top:2px dashed var(--ts-line); }
@P@ :is(.ts-student,.ts-cards,.ts-key) > h3 { margin-top:.55rem !important; }
@P@ .ts-fig, @P@ .ts-card { margin:.4rem 0; }
@P@ .ts-card { padding:.35rem .55rem .45rem; background:rgba(255,255,255,.55); border:1px solid rgba(23,23,23,.18); border-radius:8px; }
@P@ .ts-card-h { margin:0 0 .15rem; }
@P@ .ts-card p { margin:.15rem 0; }
@P@ .ts-credit { font-size:.85em; }
@P@ .ts-namedate { margin:.15rem 0 .5rem; }
@P@ .ts-lines p { margin:.7rem 0; border-bottom:1px solid var(--ts-line); }
@P@ .ts-download { margin:.25rem 0 .4rem; }
@P@ .ts-site-links { margin:.15rem 0 .4rem; }
@P@ .teacher-actions { margin:.2rem 0 .1rem; }
@P@ .gc-panel { display:flex !important; flex-wrap:wrap; align-items:center; gap:0 .9rem; margin:.25rem 0 .35rem !important; padding:.05rem .8rem !important; max-width:none; background:rgba(255,255,255,.55) !important; border:1px solid rgba(23,23,23,.18) !important; border-radius:8px !important; }
@P@ .gc-panel p { margin:0; }
@P@ .gc-panel .gc-h { margin:0; font-size:.95em; }
@P@ .gc-panel fieldset { display:flex; flex-wrap:wrap; align-items:center; gap:0 .8rem; margin:0; padding:0; border:0; min-width:0; }
@P@ .gc-panel legend { float:left; margin:0 .6rem 0 0; padding:0; font-weight:400; }
@P@ .gc-panel .gc-official { margin:.2rem 0; flex:1 1 100%; }
@P@ .gc-panel .gc-copy { flex:1 1 100%; margin:0 0 .4rem; font-size:.9em; }
@P@ .teacher-related { margin:.25rem 0; }
@media (max-width:640px) {
  @P@ { padding:.65rem .7rem .8rem !important; }
  @P@ > h2 { font-size:1.3rem !important; }
  @P@ .ts-title, @P@ h1 { font-size:1.2rem !important; }
  @P@ :is(.ts-glance,.ts-plan,.ts-align,.ts-rubric,.ts-log,.ts-dims,.ts-teachit) thead { position:absolute; width:1px; height:1px; overflow:hidden; clip:rect(0 0 0 0); }
  @P@ :is(.ts-glance,.ts-plan,.ts-align,.ts-rubric,.ts-log,.ts-dims,.ts-teachit) :is(tbody,tr,th,td) { display:block; width:auto; }
  @P@ :is(.ts-glance,.ts-plan,.ts-align,.ts-rubric,.ts-log,.ts-dims,.ts-teachit) tr { margin:0 0 .4rem; border:1px solid var(--ts-line); border-radius:6px; overflow:hidden; background:rgba(255,255,255,.6); }
  @P@ :is(.ts-glance,.ts-plan,.ts-align,.ts-rubric,.ts-log,.ts-dims,.ts-teachit) :is(th,td) { border:0 !important; padding:.15rem .6rem; }
  @P@ table.ts-table tbody th, @P@ table.ts-glance tbody th { width:auto; padding-top:.3rem; }
  @P@ :is(.ts-plan,.ts-align,.ts-rubric,.ts-log,.ts-dims) td[data-label]::before { content:attr(data-label) ": "; font-weight:700; color:var(--ts-head); }
}
@media print {
  @P@ { font-size:10.5pt; overflow:visible; }
  @P@::before { display:none !important; }
  @P@ :is(.ts-student,.ts-cards,.ts-key) { margin-top:0; border-top:0; padding-top:0; }
  @P@ a.ts-ref::after, @P@ a.ts-back::after { display:none; }
  @P@, @P@ * { text-shadow:none !important; }
}
@media screen {
  html body.pranjay.soln-page.sheet-view .teacher-box { position:relative !important; background:transparent !important; border:0 !important; overflow:visible; isolation:auto; }
  html body.pranjay.soln-page.sheet-view .teacher-box::before { display:none !important; }
  html body.pranjay.soln-page.sheet-view main { position:relative !important; isolation:isolate; overflow:clip !important; }
  html body.pranjay.soln-page.sheet-view main::before { display:block !important; content:"" !important; position:absolute; z-index:-1; pointer-events:none; width:min(86vw,860px); height:min(86vw,860px); aspect-ratio:1; max-width:none;
    inset-inline-end:-8%; top:0; opacity:.24; mix-blend-mode:multiply; border:0 solid transparent; background:none;
    border-image:url("assets/hero/earth-watermark.webp?v=20261129a") 0 fill / 1 / 0 stretch; }
}

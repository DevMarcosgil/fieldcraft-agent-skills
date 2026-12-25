# Motion Craft — Pattern Reference

Copy-paste vanilla CSS/JS. No build step, no dependencies. Every pattern animates `transform`/`opacity` only, is mobile-first, and ships its `prefers-reduced-motion` fallback.

**House tokens (your brand cover style navy/amber)** — used in every example:

```css
:root{
  --navy:#0B1F3A; --ink:#10233B; --amber:#F5A623; --cta:#E8890C;
  --ease:cubic-bezier(0.22,1,0.36,1); /* house curve */
}
```

**Global reduced-motion kill switch** — include once per page, in addition to per-pattern fallbacks:

```css
@media (prefers-reduced-motion: reduce){
  *,*::before,*::after{ animation-duration:.01ms !important; animation-iteration-count:1 !important; transition-duration:.01ms !important; scroll-behavior:auto !important; }
}
```

---

## Pattern 1 — Scroll-reveal (IntersectionObserver)

Sections fade/rise into view once, as they enter the viewport. The reveal start state is applied **by JS** (via the `js` class), so a JS failure never blanks the page.

**CSS**

```css
.js .reveal{ opacity:0; transform:translateY(18px); }
.js .reveal.in{ opacity:1; transform:none; transition:opacity .55s var(--ease), transform .55s var(--ease); }
.reveal.d1{ transition-delay:.08s } .reveal.d2{ transition-delay:.16s } .reveal.d3{ transition-delay:.24s }
@media (prefers-reduced-motion: reduce){ .js .reveal{ opacity:1; transform:none } }
```

**JS** (once per page, bottom of body)

```html
<script>
document.documentElement.classList.add('js');
(function(){
  var els=document.querySelectorAll('.reveal');
  if(!('IntersectionObserver' in window)){ els.forEach(function(e){e.classList.add('in')}); return; }
  var io=new IntersectionObserver(function(entries){
    entries.forEach(function(en){ if(en.isIntersecting){ en.target.classList.add('in'); io.unobserve(en.target); } });
  },{threshold:.12, rootMargin:'0px 0px -40px 0px'});
  els.forEach(function(e){ io.observe(e); });
})();
</script>
```

**Usage:** add `class="reveal"` to below-fold sections/cards; stagger siblings with `d1 d2 d3`. Never put `reveal` on the hero's primary headline if it is above the fold on mobile — it must be visible instantly (hero cascade is Pattern 9's job).

---

## Pattern 2 — Hover/tap micro-interactions

Tactile feedback on links, tiles, rows. Decorative lift only — nothing essential hides behind hover.

**CSS**

```css
.u-link{ position:relative; text-decoration:none; }
.u-link::after{ content:""; position:absolute; left:0; bottom:-2px; height:2px; width:100%;
  background:var(--amber); transform:scaleX(0); transform-origin:right; transition:transform .25s var(--ease); }
.u-link:hover::after,.u-link:focus-visible::after{ transform:scaleX(1); transform-origin:left; }

.tile{ transition:transform .18s var(--ease), box-shadow .18s var(--ease); }
.tile:hover{ transform:translateY(-2px); box-shadow:0 8px 20px rgba(11,31,58,.12); }
.tile:active{ transform:translateY(0) scale(.99); } /* tap equivalent */
@media (hover:none){ .tile:hover{ transform:none; box-shadow:none } }
```

---

## Pattern 3 — Button + card states

Primary CTA press feedback and card selection/hover states.

**CSS**

```css
.btn{ display:inline-flex; align-items:center; gap:.5rem; background:var(--cta); color:#fff;
  padding:.85rem 1.4rem; border-radius:10px; font-weight:700; border:0; cursor:pointer;
  transition:transform .15s var(--ease), box-shadow .15s var(--ease), background .15s var(--ease); }
.btn:hover{ transform:translateY(-1px); box-shadow:0 6px 16px rgba(232,137,12,.35); }
.btn:active{ transform:translateY(0) scale(.98); box-shadow:none; }
.btn:focus-visible{ outline:3px solid var(--amber); outline-offset:2px; }

.card{ border:1px solid #DCE3EC; border-radius:14px; padding:1.25rem; background:#fff;
  transition:transform .2s var(--ease), box-shadow .2s var(--ease), border-color .2s var(--ease); }
.card:hover{ transform:translateY(-3px); border-color:var(--amber); box-shadow:0 10px 24px rgba(11,31,58,.10); }
```

---

## Pattern 4 — Page / section transitions

A short fade on page load, and crossfades for tab-like section swaps. Keep the load fade ≤300ms — longer feels like a splash screen.

**CSS + inline script (head, before render)**

```html
<style>
  .page-in{ animation:pageIn .3s var(--ease) both; }
  @keyframes pageIn{ from{opacity:0} to{opacity:1} }
  .swap{ transition:opacity .22s var(--ease); }
  .swap.out{ opacity:0; }
  @media (prefers-reduced-motion: reduce){ .page-in{ animation:none } }
</style>
<script>document.documentElement.classList.add('page-in');</script>
```

**JS (section swap)**

```js
function swapSection(hideEl, showEl){
  hideEl.classList.add('out');
  setTimeout(function(){
    hideEl.hidden=true; hideEl.classList.remove('out');
    showEl.hidden=false;
    requestAnimationFrame(function(){ showEl.classList.remove('out'); });
  }, 220);
}
```

---

## Pattern 5 — Animated counters

Stat numerals count up once when scrolled into view (proof strips: years, review count, jobs done). The final value is the element's text content in HTML — JS only animates toward it, so no-JS still shows the real number.

**HTML**

```html
<div class="stat"><span class="count" data-count="26">26</span><label>Five-star reviews</label></div>
```

**CSS**

```css
.stat .count{ font-size:2rem; font-weight:800; color:var(--cta); font-variant-numeric:tabular-nums; }
```

**JS**

```js
(function(){
  var reduce=window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  var els=document.querySelectorAll('.count[data-count]');
  if(reduce || !('IntersectionObserver' in window)) return; // HTML already shows final values
  var io=new IntersectionObserver(function(entries){
    entries.forEach(function(en){
      if(!en.isIntersecting) return; io.unobserve(en.target);
      var el=en.target, target=parseFloat(el.dataset.count), t0=null, dur=1100;
      function tick(t){ if(!t0)t0=t; var p=Math.min((t-t0)/dur,1);
        el.textContent=Math.round(target*(1-Math.pow(1-p,3)));
        if(p<1) requestAnimationFrame(tick); }
      requestAnimationFrame(tick);
    });
  },{threshold:.4});
  els.forEach(function(e){ io.observe(e); });
})();
```

---

## Pattern 6 — FAQ / accordion motion

Smooth open/close without animating `height` directly — animate a grid-template-rows wrapper (compositor-friendly enough and no JS measuring).

**HTML**

```html
<div class="acc">
  <button class="acc-btn" aria-expanded="false">How fast can you tarp a leak?<span class="acc-ic">+</span></button>
  <div class="acc-panel"><div class="acc-inner"><p>…answer…</p></div></div>
</div>
```

**CSS**

```css
.acc-panel{ display:grid; grid-template-rows:0fr; transition:grid-template-rows .35s var(--ease); }
.acc.open .acc-panel{ grid-template-rows:1fr; }
.acc-inner{ overflow:hidden; }
.acc-ic{ display:inline-block; transition:transform .3s var(--ease); }
.acc.open .acc-ic{ transform:rotate(45deg); }
```

**JS**

```js
document.querySelectorAll('.acc-btn').forEach(function(btn){
  btn.addEventListener('click',function(){
    var acc=btn.closest('.acc'), open=acc.classList.toggle('open');
    btn.setAttribute('aria-expanded', open);
  });
});
```

---

## Pattern 7 — Sticky call-bar entrance (mobile)

The mobile call bar slides up once after the visitor scrolls past the hero, then stays put. Hidden (not just off-screen) until triggered, so it never traps focus or screen readers early.

**CSS**

```css
.callbar{ position:fixed; left:0; right:0; bottom:0; z-index:50; display:flex; gap:.5rem;
  padding:.6rem .75rem calc(.6rem + env(safe-area-inset-bottom)); background:var(--navy);
  transform:translateY(110%); transition:transform .45s var(--ease); visibility:hidden; }
.callbar.show{ transform:none; visibility:visible; }
@media (min-width:768px){ .callbar{ display:none } }
@media (prefers-reduced-motion: reduce){ .callbar{ transition:none } }
```

**JS**

```js
(function(){
  var bar=document.querySelector('.callbar'); if(!bar) return;
  function onScroll(){ if(window.scrollY>420){ bar.classList.add('show'); window.removeEventListener('scroll',onScroll); } }
  window.addEventListener('scroll',onScroll,{passive:true}); onScroll();
})();
```

---

## Pattern 8 — Skeleton / shimmer loading

Placeholder panels for async app surfaces (dashboards, your app). Shimmer animates a background-position gradient — cheap and clearly "loading," never mistaken for real data. Label with `aria-busy` and remove the skeleton when data lands; never leave a shimmer running over an error state.

**CSS**

```css
.skel{ border-radius:10px; background:linear-gradient(100deg,#E7EDF4 40%,#F4F7FB 50%,#E7EDF4 60%);
  background-size:200% 100%; animation:shimmer 1.3s linear infinite; }
.skel.line{ height:14px; margin:.5rem 0; } .skel.block{ height:96px; }
@keyframes shimmer{ to{ background-position:-200% 0 } }
@media (prefers-reduced-motion: reduce){ .skel{ animation:none } }
```

**HTML**

```html
<div aria-busy="true" aria-label="Loading">
  <div class="skel block"></div><div class="skel line"></div><div class="skel line" style="width:60%"></div>
</div>
```

---

## Pattern 9 — Subtle hero motion (pick ONE)

One treatment per hero. Both are slow, low-contrast, and stop under reduced motion.

**Option A — gradient drift (navy hero, no photo)**

```css
.hero{ background:linear-gradient(120deg,var(--navy) 0%,#12325E 45%,var(--navy) 90%);
  background-size:220% 220%; animation:drift 14s ease-in-out infinite alternate; }
@keyframes drift{ from{ background-position:0% 40% } to{ background-position:100% 60% } }
@media (prefers-reduced-motion: reduce){ .hero{ animation:none } }
```

**Option B — headline cascade (photo or plain hero)**

```css
.js .rise{ opacity:0; transform:translateY(14px); }
.js .rise.go{ opacity:1; transform:none; transition:opacity .7s var(--ease), transform .7s var(--ease); }
.rise.r2{ transition-delay:.12s } .rise.r3{ transition-delay:.24s }
@media (prefers-reduced-motion: reduce){ .js .rise{ opacity:1; transform:none } }
```

```html
<script>
document.documentElement.classList.add('js');
window.addEventListener('DOMContentLoaded',function(){
  document.querySelectorAll('.rise').forEach(function(e){ e.classList.add('go'); });
});
</script>
```

Apply `rise`, `rise r2`, `rise r3` to the hero headline, subhead, and CTA row in order. Do not combine Option A and B on the same hero — pick one (budget rule).

---

## Pre-ship checklist

- [ ] ≤3 motion types on the page; hero has exactly ≤1 treatment
- [ ] Only `transform`/`opacity` animated (accordion grid-rows is the one sanctioned exception)
- [ ] `prefers-reduced-motion` fallback present for every pattern used + global kill switch included
- [ ] Page fully readable with JS disabled (reveal/counter start states are JS-applied)
- [ ] Checked at 390px: no horizontal overflow, call bar doesn't cover the footer CTA
- [ ] Screenshot-verified desktop + mobile before calling it done

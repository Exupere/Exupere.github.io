/* Axel Hounkpe · Portfolio — interactions & animations */
(() => {
  const html = document.documentElement;
  const hasGSAP = typeof window.gsap !== "undefined";
  const reduce = matchMedia("(prefers-reduced-motion: reduce)").matches;
  const fine = matchMedia("(hover: hover) and (pointer: fine)").matches;
  const $ = (s, c = document) => c.querySelector(s);
  const $$ = (s, c = document) => [...c.querySelectorAll(s)];

  if (!hasGSAP || reduce) { html.classList.remove("js"); }

  /* ---------- boutons : petites étoiles ---------- */
  document.querySelectorAll(".btn--primary").forEach(b => {
    const box = b.querySelector(".btn__dots"); if (!box) return;
    const shine = document.createElement("span"); shine.className = "btn__shine"; b.appendChild(shine);
    const n = Math.max(7, Math.round(b.offsetWidth / 18));
    for (let i = 0; i < n; i++) {
      const st = document.createElement("i");
      const big = Math.random() < 0.4;
      st.className = "star" + (big ? "" : " star--dot");
      const r = (a, z) => a + Math.random() * (z - a);
      st.style.cssText = `--x:${r(4, 94)}%;--y:${r(10, 82)}%;--s:${big ? r(5, 8) : r(1.5, 2.6)}px;--o:${r(.6, 1)};` +
        `--d:${r(1.6, 3.4)}s;--dd:${r(5, 9)}s;--delay:-${r(0, 4)}s;--dx:${r(-14, 14)}px;--dy:${r(-6, 6)}px`;
      box.appendChild(st);
    }
  });

  /* ---------- défilement fluide ---------- */
  let lenis = null;
  if (hasGSAP) gsap.registerPlugin(ScrollTrigger);
  if (hasGSAP && !reduce && window.Lenis) {
    lenis = new Lenis({ duration: 1.15, smoothWheel: true });
    lenis.on("scroll", ScrollTrigger.update);
    gsap.ticker.add(t => lenis.raf(t * 1000));
    gsap.ticker.lagSmoothing(0);
  }
  const scrollTo = (target) => {
    const el = typeof target === "string" ? $(target) : target;
    if (!el) return;
    if (lenis) lenis.scrollTo(el, { offset: 0, duration: 1.6 });
    else el.scrollIntoView({ behavior: "smooth" });
  };
  $$("[data-to-contact]").forEach(a => a.addEventListener("click", e => { e.preventDefault(); scrollTo("#contact"); }));
  $$("[data-scrollto]").forEach(a => a.addEventListener("click", e => { e.preventDefault(); scrollTo(a.dataset.scrollto); }));
  $$("[data-top]").forEach(a => a.addEventListener("click", e => { e.preventDefault(); lenis ? lenis.scrollTo(0, { duration: 1.8 }) : scrollTo("#top"); }));
  $$('a[href^="#"]').forEach(a => {
    if (a.hasAttribute("data-to-contact") || a.hasAttribute("data-scrollto") || a.hasAttribute("data-top")) return;
    const id = a.getAttribute("href"); if (id.length < 2) return;
    a.addEventListener("click", e => { if ($(id)) { e.preventDefault(); scrollTo(id); } });
  });
  // arrivée depuis une autre page avec une ancre (#projets, #a-propos)
  if (location.hash && $(location.hash)) {
    window.addEventListener("load", () => setTimeout(() => scrollTo(location.hash), 150));
  }

  /* ---------- navbar : se cache en descendant ---------- */
  const nav = $("[data-nav]");
  let lastY = 0;
  const onScroll = () => {
    const y = window.scrollY;
    if (nav) nav.classList.toggle("is-hidden", y > 200 && y > lastY + 2);
    if (y < lastY - 2 || y < 200) nav && nav.classList.remove("is-hidden");
    lastY = y;
  };
  window.addEventListener("scroll", onScroll, { passive: true });

  /* ---------- curseur ---------- */
  const cur = $(".cursor");
  if (cur && fine) {
    html.classList.add("has-cursor");
    const ring = $(".cursor__ring", cur), dot = $(".cursor__dot", cur), label = $(".cursor__label", cur);
    let mx = innerWidth / 2, my = innerHeight / 2, rx = mx, ry = my;
    window.addEventListener("mousemove", e => { mx = e.clientX; my = e.clientY; cur.classList.remove("is-hidden"); }, { passive: true });
    document.addEventListener("mouseleave", () => cur.classList.add("is-hidden"));
    const loop = () => {
      rx += (mx - rx) * 0.18; ry += (my - ry) * 0.18;
      dot.style.transform = `translate(${mx}px,${my}px) translate(-50%,-50%)`;
      ring.style.transform = `translate(${rx}px,${ry}px) translate(-50%,-50%)`;
      label.style.transform = `translate(${rx}px,${ry}px) translate(-50%,-50%)`;
      requestAnimationFrame(loop);
    };
    loop();
    document.addEventListener("mouseover", e => {
      const v = e.target.closest("[data-cursor]");
      if (v) { label.textContent = v.dataset.cursor; cur.classList.add("is-view"); cur.classList.remove("is-link"); return; }
      cur.classList.remove("is-view");
      cur.classList.toggle("is-link", !!e.target.closest("a,button,input,textarea,label"));
    });
  } else if (cur) cur.remove();

  /* ---------- découpage des titres en mots ---------- */
  const splitWords = (el, inner = true) => {
    const words = el.textContent.trim().split(/\s+/);
    el.setAttribute("aria-label", el.textContent.trim());
    el.innerHTML = words.map(w => inner
      ? `<span class="split-word" aria-hidden="true"><span>${w}</span></span>`
      : `<span class="split-w" aria-hidden="true">${w}</span>`).join(" ");
    return $$(inner ? ".split-word>span" : ".split-w", el);
  };

  if (hasGSAP && !reduce) {
    // titres : les mots montent un par un
    $$("[data-split]").forEach(el => {
      const words = splitWords(el);
      gsap.set(words, { yPercent: 110 });
      const go = () => gsap.to(words, { yPercent: 0, duration: 1.1, ease: "expo.out", stagger: 0.06 });
      if (el.closest(".hero")) gsap.delayedCall(0.25, go);
      else ScrollTrigger.create({ trigger: el, start: "top 88%", once: true, onEnter: go });
    });
    // texte du défi : les mots s'allument au fil du scroll (façon Nalu)
    $$("[data-split-lines]").forEach(el => {
      const words = splitWords(el, false);
      gsap.fromTo(words, { opacity: 0.15 }, {
        opacity: 1, ease: "none", stagger: 0.05,
        scrollTrigger: { trigger: el, start: "top 80%", end: "bottom 45%", scrub: true }
      });
    });
    // éléments qui apparaissent un par un
    ScrollTrigger.batch("[data-reveal]", {
      start: "top 92%", once: true,
      onEnter: els => gsap.to(els, { opacity: 1, y: 0, duration: 1, ease: "expo.out", stagger: 0.08, overwrite: true })
    });
    // médias : rideau + léger zoom
    $$("[data-reveal-media]").forEach(el => {
      const inner = el.querySelector("img, video, .phone");
      const tl = gsap.timeline({ scrollTrigger: { trigger: el, start: "top 90%", once: true } });
      tl.to(el, { clipPath: "inset(0% 0 0 0 round 24px)", opacity: 1, duration: 1.3, ease: "expo.out" });
      if (inner) tl.from(inner, { scale: 1.12, duration: 1.6, ease: "expo.out" }, 0);
      tl.add(() => { el.style.clipPath = "none"; });
    });
    // filet de sécurité : rien ne reste caché
    setTimeout(() => ScrollTrigger.refresh(), 600);
  }

  /* ---------- hero : une image posée sous le curseur (façon Nalu) ---------- */
  const hero = $(".hero[data-trail]");
  if (hero && fine && hasGSAP && !reduce) {
    const srcs = hero.dataset.trail.split(",");
    srcs.forEach(s => { const i = new Image(); i.src = s; });
    let k = 0, last = null, lx = -9999, ly = -9999;
    hero.addEventListener("mousemove", e => {
      const r = hero.getBoundingClientRect();
      const x = e.clientX - r.left, y = e.clientY - r.top;
      const el = document.createElement("img");
      el.className = "trail"; el.alt = "";
      hero.appendChild(el);
      const w = el.offsetWidth, h = el.offsetHeight;
      // une nouvelle image seulement quand on s'est éloigné d'une largeur d'image : pas de chevauchement
      if (Math.hypot(x - lx, y - ly) < w * 1.05) { el.remove(); return; }
      el.src = srcs[k++ % srcs.length];
      lx = x; ly = y;
      el.style.left = (x - w / 2) + "px"; el.style.top = (y - h / 2) + "px";
      if (last) { const old = last; gsap.to(old, { opacity: 0, duration: 0.35, ease: "power1.out", overwrite: true, onComplete: () => old.remove() }); }
      last = el;
      gsap.timeline({ onComplete: () => { el.remove(); if (last === el) last = null; } })
        .fromTo(el, { opacity: 0, scale: 0.9 }, { opacity: 1, scale: 1, duration: 0.25, ease: "power2.out" })
        .to(el, { opacity: 0, duration: 0.5, ease: "power1.in" }, 0.75);
    });
    hero.addEventListener("mouseleave", () => { lx = ly = -9999; });
  }

  /* ---------- projets : défilement horizontal épinglé + filtres ---------- */
  const work = $(".work");
  if (work && hasGSAP) {
    const track = $(".work__track", work), pin = $(".work__pin", work);
    const count = $("[data-count]", work), bar = $("[data-bar]", work);
    const pad = n => String(n).padStart(2, "0");
    let st = null, tween = null;
    const visible = () => $$(".card:not(.is-hidden)", track);
    const update = (p) => {
      const cards = visible(), n = cards.length;
      const i = Math.min(n - 1, Math.round(p * (n - 1)));
      if (count) count.textContent = `${pad(i + 1)} / ${pad(n)}`;
      if (bar) bar.style.transform = `scaleX(${(i + 1) / n})`;
      // la carte active (la plus proche de la marge gauche) reste à 100 % ; les suivantes sont légèrement atténuées
      const left = parseFloat(getComputedStyle(track).paddingLeft) || 0;
      cards.forEach(c => {
        const r = c.getBoundingClientRect();
        const d = Math.abs(r.left - left) / r.width;
        c.style.opacity = Math.max(0.55, 1 - d * 0.45).toFixed(3);
      });
    };
    const build = () => {
      if (st) { st.kill(); tween && tween.kill(); st = null; gsap.set(track, { x: 0 }); }
      visible().forEach(c => c.style.opacity = "");
      if (innerWidth <= 900) { visible().forEach(c => c.style.opacity = ""); return; }
      const dist = () => Math.max(0, track.scrollWidth - innerWidth);
      tween = gsap.to(track, { x: () => -dist(), ease: "none" });
      st = ScrollTrigger.create({
        trigger: work, pin: pin, start: "top top", end: () => "+=" + dist(),
        scrub: 0.8, animation: tween, invalidateOnRefresh: true, anticipatePin: 1,
        onUpdate: s => update(s.progress)
      });
      update(0);
    };
    build();
    let rt; window.addEventListener("resize", () => { clearTimeout(rt); rt = setTimeout(() => { build(); ScrollTrigger.refresh(); }, 200); });

    $$("[data-filter]", work).forEach(btn => btn.addEventListener("click", () => {
      $$("[data-filter]", work).forEach(b => { b.classList.toggle("is-on", b === btn); b.setAttribute("aria-pressed", b === btn); });
      const f = btn.dataset.filter;
      gsap.to(track, { opacity: 0, duration: 0.25, onComplete: () => {
        $$(".card", track).forEach(c => c.classList.toggle("is-hidden", f !== "all" && c.dataset.tag !== f));
        build(); ScrollTrigger.refresh();
        const top = work.getBoundingClientRect().top + window.scrollY;
        lenis ? lenis.scrollTo(top, { immediate: true }) : window.scrollTo(0, top);
        gsap.to(track, { opacity: 1, duration: 0.5 });
      }});
    }));
  }

  /* ---------- vidéos : lecture à l'écran + son ---------- */
  const vids = $$("video[data-autoplay]");
  if ("IntersectionObserver" in window) {
    const io = new IntersectionObserver(es => es.forEach(e => {
      const v = e.target;
      if (e.isIntersecting) v.play().catch(() => {}); else v.pause();
    }), { threshold: 0.25 });
    vids.forEach(v => io.observe(v));
  }
  $$(".vctrl").forEach(b => b.addEventListener("click", () => {
    const v = b.parentElement.querySelector("video");
    const on = v.muted;
    vids.forEach(o => { if (o !== v) o.muted = true; });
    $$(".vctrl").forEach(o => { if (o !== b) { o.classList.remove("is-on"); o.querySelector(".vctrl__lbl").textContent = o.dataset.on; } });
    v.muted = !on; if (on) { v.currentTime = 0; v.play().catch(() => {}); }
    b.classList.toggle("is-on", on);
    b.querySelector(".vctrl__lbl").textContent = on ? b.dataset.off : b.dataset.on;
  }));

  /* ---------- formulaire de contact ---------- */
  $$(".chip").forEach(c => c.addEventListener("click", () => {
    c.classList.toggle("is-on"); c.setAttribute("aria-pressed", c.classList.contains("is-on"));
  }));
  const form = $("[data-form]");
  if (form) form.addEventListener("submit", e => {
    e.preventDefault();
    let ok = true;
    $$("input[required]", form).forEach(i => {
      const bad = !i.value.trim() || (i.type === "email" && !/^\S+@\S+\.\S+$/.test(i.value));
      i.closest(".field").classList.toggle("is-error", bad); if (bad) ok = false;
    });
    if (!ok) return;
    const topics = $$(".chip.is-on", form).map(c => c.textContent).join(", ");
    const F = form.elements, name = F.name.value.trim(), mail = F.email.value.trim(), msg = F.msg.value.trim();
    const subject = `Portfolio · ${topics || "Projet"} · ${name}`;
    const body = `${msg}\n\n${name}\n${mail}${topics ? "\n\n(" + topics + ")" : ""}`;
    $(".foot__ok", form).textContent = form.dataset.ok;
    window.location.href = `mailto:${form.dataset.mail}?subject=${encodeURIComponent(subject)}&body=${encodeURIComponent(body)}`;
  });
})();

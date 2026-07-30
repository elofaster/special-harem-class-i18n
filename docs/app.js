(() => {
  document.documentElement.classList.remove("no-js");

  // injected by build.py -> site-data.js
  const CFG = window.__SITE__ || {};
  const I18N = window.__I18N__ || {};
  const DEFAULT_LANG = CFG.defaultLang || Object.keys(I18N)[0] || "en";

  const SUPPORTED = Object.keys(I18N);
  const STORAGE_KEY = (CFG.storageKeyPrefix || "site") + "-site-lang";

  const t = (lang, key) =>
    (I18N[lang] && I18N[lang][key]) || (I18N[DEFAULT_LANG] || {})[key] || key;

  const applyLang = (lang) => {
    if (!I18N[lang]) lang = DEFAULT_LANG;
    document.documentElement.lang = lang;
    try { localStorage.setItem(STORAGE_KEY, lang); } catch (e) { /* sandboxed view */ }

    document.querySelectorAll("[data-i18n]").forEach((el) => {
      const key = el.getAttribute("data-i18n");
      const val = t(lang, key);
      if (val != null) el.textContent = val;
    });

    document.querySelectorAll("[data-i18n-content]").forEach((el) => {
      const key = el.getAttribute("data-i18n-content");
      const val = t(lang, key);
      if (val != null) el.setAttribute("content", val);
    });

    document.querySelectorAll("[data-i18n-aria]").forEach((el) => {
      const key = el.getAttribute("data-i18n-aria");
      const val = t(lang, key);
      if (val != null) el.setAttribute("aria-label", val);
    });

    document.querySelectorAll("#langSwitch [data-lang]").forEach((btn) => {
      const on = btn.getAttribute("data-lang") === lang;
      btn.setAttribute("aria-pressed", on ? "true" : "false");
      btn.classList.toggle("is-active", on);
    });

    if (window.__vnSync) window.__vnSync(lang);
  };

  const detectLang = () => {
    let saved = null;
    try { saved = localStorage.getItem(STORAGE_KEY); } catch (e) { /* sandboxed view */ }
    if (saved && I18N[saved]) return saved;

    const candidates = [];
    if (Array.isArray(navigator.languages)) candidates.push(...navigator.languages);
    if (navigator.language) candidates.push(navigator.language);
    if (navigator.userLanguage) candidates.push(navigator.userLanguage);

    for (const raw of candidates) {
      const code = String(raw || "").toLowerCase().replace(/_/g, "-");
      if (!code) continue;
      const short = code.slice(0, 2);
      // uk-UA / uk, zh etc. — only our supported packs
      if (SUPPORTED.includes(short)) return short;
      if (SUPPORTED.includes(code)) return code;
    }
    return "en";
  };

  // language switcher — cinematic pill morph on change
  const switchRoot = document.getElementById("langSwitch");
  const pillEl = document.getElementById("pill");
  let langMorphBusy = false;
  const applyLangCinematic = (lang) => {
    if (!I18N[lang]) lang = DEFAULT_LANG;
    const reduced = window.matchMedia && window.matchMedia("(prefers-reduced-motion: reduce)").matches;
    if (!pillEl || reduced || langMorphBusy || lang === document.documentElement.lang) {
      applyLang(lang);
      return;
    }
    langMorphBusy = true;
    const w0 = pillEl.getBoundingClientRect().width;
    // old labels quietly dissolve
    pillEl.classList.add("is-lang-morph", "is-lang-fading");
    setTimeout(() => {
      applyLang(lang);
      const w1 = pillEl.getBoundingClientRect().width;
      const settle = (delay) => setTimeout(() => {
        pillEl.style.width = "";
        pillEl.style.transition = "";
        pillEl.classList.remove("is-lang-morph");
        langMorphBusy = false;
      }, delay);
      if (Math.abs(w1 - w0) < 1) {
        // same width — a plain gentle crossfade is enough
        pillEl.classList.remove("is-lang-fading");
        settle(260);
        return;
      }
      // one continuous glide to the new width, labels fade back in mid-motion
      pillEl.style.width = w0 + "px";
      pillEl.style.transition = "width .55s cubic-bezier(.33,1,.68,1)";
      void pillEl.offsetWidth;
      pillEl.style.width = w1 + "px";
      setTimeout(() => pillEl.classList.remove("is-lang-fading"), 140);
      settle(620);
    }, 200);
  };
  if (switchRoot) {
    switchRoot.addEventListener("click", (e) => {
      const btn = e.target.closest("[data-lang]");
      if (!btn) return;
      applyLangCinematic(btn.getAttribute("data-lang"));
    });
  }

  applyLang(detectLang());


  // pack authors from i18n-meta.json
  const applyPackAuthors = (meta) => {
    if (!meta || typeof meta !== "object") return;
    document.querySelectorAll("[data-pack-author]").forEach((el) => {
      const code = el.getAttribute("data-pack-author");
      const info = meta[code] || {};
      const name = (info.author || "").trim();
      if (name) {
        el.textContent = name;
        el.classList.remove("none");
      } else {
        el.textContent = "—";
        el.classList.add("none");
      }
    });
  };

  fetch(new URL("i18n-meta.json", window.location.href).toString(), { cache: "no-cache" })
    .then((r) => (r.ok ? r.json() : null))
    .then((meta) => applyPackAuthors(meta))
    .catch(() => {});

  // author-pack instructions
  const offerToggle = document.getElementById("packsOfferToggle");
  const offerPanel = document.getElementById("packsOfferPanel");
  if (offerToggle && offerPanel) {
    offerToggle.addEventListener("click", () => {
      const open = offerPanel.hasAttribute("hidden");
      if (open) offerPanel.removeAttribute("hidden");
      else offerPanel.setAttribute("hidden", "");
      offerToggle.setAttribute("aria-expanded", open ? "true" : "false");
    });
  }

  const REDUCED = window.matchMedia && window.matchMedia("(prefers-reduced-motion: reduce)").matches;

  // VN dialogue — one line, typed across all languages
  (() => {
    const box = document.getElementById("vnDialog");
    const nameEl = document.getElementById("vnName");
    const textEl = document.getElementById("vnText");
    const srEl = document.getElementById("vnSr");
    if (!box || !nameEl || !textEl) return;

    const ORDER = (CFG.vnOrder && CFG.vnOrder.length) ? CFG.vnOrder : SUPPORTED;
    const NATIVE = CFG.native || {};
    const TYPE_MS = CFG.vnTypeMs || 34;
    const HOLD_MS = CFG.vnHoldMs || 2600;
    let idx = 0;
    let timer = null;
    let visible = true;

    const stop = () => { if (timer) { clearTimeout(timer); timer = null; } };

    const render = (code, animate) => {
      const line = t(code, "dialog.line");
      nameEl.textContent = NATIVE[code] || code;
      if (srEl) srEl.textContent = line;
      stop();
      box.classList.remove("is-done");
      if (!animate || REDUCED) {
        textEl.textContent = line;
        box.classList.add("is-done");
        if (!REDUCED) timer = setTimeout(next, HOLD_MS);
        return;
      }
      textEl.textContent = "";
      let i = 0;
      const tick = () => {
        i += 1;
        textEl.textContent = line.slice(0, i);
        if (i < line.length) {
          timer = setTimeout(tick, TYPE_MS);
        } else {
          box.classList.add("is-done");
          timer = setTimeout(next, HOLD_MS);
        }
      };
      timer = setTimeout(tick, TYPE_MS);
    };

    const next = () => {
      if (!visible) return;
      idx = (idx + 1) % ORDER.length;
      render(ORDER[idx], true);
    };

    window.__vnSync = (code) => {
      idx = Math.max(0, ORDER.indexOf(code));
      render(ORDER[idx], !REDUCED);
    };

    box.addEventListener("click", next);
    box.addEventListener("keydown", (e) => {
      if (e.key === "Enter" || e.key === " ") { e.preventDefault(); next(); }
    });

    if ("IntersectionObserver" in window) {
      new IntersectionObserver((entries) => {
        entries.forEach((en) => {
          visible = en.isIntersecting;
          if (!visible) stop();
          else if (!timer) render(ORDER[idx], !REDUCED);
        });
      }, { threshold: 0.2 }).observe(box);
    }

    window.__vnSync(document.documentElement.lang || DEFAULT_LANG);
  })();

  // gallery lightbox
  (() => {
    const lightbox = document.getElementById("lightbox");
    const lbImg = document.getElementById("lbImg");
    const lbCap = document.getElementById("lbCap");
    const lbCount = document.getElementById("lbCount");
    const shots = [...document.querySelectorAll(".shot-btn")];
    if (!lightbox || !lbImg || !shots.length) return;

    let index = 0;
    let opener = null;

    const render = () => {
      const btn = shots[index];
      const img = btn.querySelector("img");
      const lang = document.documentElement.lang || DEFAULT_LANG;
      const cap = btn.getAttribute("data-cap");
      lbImg.src = img.currentSrc || img.src;
      lbImg.alt = cap ? t(lang, cap) : "";
      if (lbCap) lbCap.textContent = cap ? t(lang, cap) : "";
      if (lbCount) lbCount.textContent = (index + 1) + " / " + shots.length;
    };
    const open = (i) => {
      index = i;
      opener = document.activeElement;
      render();
      lightbox.removeAttribute("hidden");
      requestAnimationFrame(() => lightbox.classList.add("is-open"));
      document.body.style.overflow = "hidden";
      const closeBtn = document.getElementById("lbClose");
      if (closeBtn) closeBtn.focus();
    };
    const close = () => {
      lightbox.classList.remove("is-open");
      const done = () => {
        lightbox.setAttribute("hidden", "");
        document.body.style.overflow = "";
        if (opener && opener.focus) opener.focus();
      };
      if (REDUCED) done(); else setTimeout(done, 250);
    };
    const step = (d) => {
      index = (index + d + shots.length) % shots.length;
      render();
    };

    shots.forEach((btn, i) => btn.addEventListener("click", () => open(i)));
    const closeBtn = document.getElementById("lbClose");
    const prevBtn = document.getElementById("lbPrev");
    const nextBtn = document.getElementById("lbNext");
    if (closeBtn) closeBtn.addEventListener("click", close);
    if (prevBtn) prevBtn.addEventListener("click", () => step(-1));
    if (nextBtn) nextBtn.addEventListener("click", () => step(1));
    lightbox.addEventListener("click", (e) => { if (e.target === lightbox) close(); });
    document.addEventListener("keydown", (e) => {
      if (lightbox.hasAttribute("hidden")) return;
      if (e.key === "Escape") close();
      else if (e.key === "ArrowLeft") step(-1);
      else if (e.key === "ArrowRight") step(1);
    });
  })();

  // cinematic tilt: the game frame settles flat as it scrolls into view
  (() => {
    const frame = document.querySelector(".hero-frame");
    if (!frame || REDUCED) return;
    let raf = null;
    const update = () => {
      raf = null;
      const r = frame.getBoundingClientRect();
      const vh = window.innerHeight || 1;
      const p = Math.min(1, Math.max(0, 1 - (r.top - vh * 0.1) / (vh * 0.65)));
      const tilt = (1 - p) * 7;
      frame.style.transform = tilt > 0.05
        ? "perspective(1200px) rotateX(" + tilt.toFixed(2) + "deg)"
        : "";
    };
    const onTiltScroll = () => { if (!raf) raf = requestAnimationFrame(update); };
    window.addEventListener("scroll", onTiltScroll, { passive: true });
    window.addEventListener("resize", onTiltScroll, { passive: true });
    update();
  })();

  // RU progress bar fills and the big percentage counts up on reveal
  (() => {
    const fill = document.querySelector(".hero-strip-bar > span[data-fill]");
    const pct = document.querySelector(".hero-strip-pct");
    if (!fill || REDUCED || !("IntersectionObserver" in window)) return;
    fill.style.width = "0%";
    if (pct) pct.textContent = "0%";
    const countPct = () => {
      if (!pct) return;
      const D = 1150;
      const t0 = performance.now();
      const step = (now) => {
        const p = Math.min(1, (now - t0) / D);
        const eased = 1 - Math.pow(1 - p, 3);
        pct.textContent = Math.round(eased * 100) + "%";
        if (p < 1) requestAnimationFrame(step);
      };
      requestAnimationFrame(step);
    };
    const fio = new IntersectionObserver((entries) => {
      entries.forEach((en) => {
        if (!en.isIntersecting) return;
        requestAnimationFrame(() => {
          fill.style.width = fill.getAttribute("data-fill") + "%";
        });
        countPct();
        fio.unobserve(en.target);
      });
    }, { threshold: 0.35 });
    fio.observe(fill.closest(".hero-strip") || fill);
  })();

  // pointer parallax inside the game frame (dialogue stays put — depth)
  (() => {
    const frame = document.querySelector(".hero-frame");
    const img = frame && frame.querySelector("img");
    if (!frame || !img || REDUCED) return;
    if (!window.matchMedia("(hover: hover) and (pointer: fine)").matches) return;
    let raf = null;
    frame.addEventListener("pointermove", (e) => {
      const r = frame.getBoundingClientRect();
      const tx = ((e.clientX - r.left) / r.width - 0.5) * -14;
      const ty = ((e.clientY - r.top) / r.height - 0.5) * -10;
      if (!raf) raf = requestAnimationFrame(() => {
        raf = null;
        img.style.transform = "translate(" + tx.toFixed(1) + "px," + ty.toFixed(1) + "px) scale(1.06)";
      });
    });
    frame.addEventListener("pointerleave", () => {
      if (raf) { cancelAnimationFrame(raf); raf = null; }
      img.style.transform = "";
    });
  })();

  // finale download — cinematic celebration: ripple, morphing button, petal burst
  (() => {
    const btn = document.getElementById("finaleDownload");
    if (!btn) return;
    let busy = false;

    const celebrate = (cx, cy) => {
      const canvas = document.createElement("canvas");
      canvas.className = "fx-canvas";
      const dpr = Math.min(2, window.devicePixelRatio || 1);
      canvas.width = window.innerWidth * dpr;
      canvas.height = window.innerHeight * dpr;
      document.body.appendChild(canvas);
      const ctx = canvas.getContext("2d");
      ctx.scale(dpr, dpr);

      const COLORS = ["#f0c2b0", "#e8a48c", "#de8fae", "#b48cff", "#8fd0b5", "#fff1e6"];
      const parts = [];
      for (let i = 0; i < 84; i++) {
        const ang = (-90 + (Math.random() * 140 - 70)) * Math.PI / 180;
        const speed = 6.5 + Math.random() * 9.5;
        parts.push({
          x: cx, y: cy,
          vx: Math.cos(ang) * speed,
          vy: Math.sin(ang) * speed,
          g: 0.2 + Math.random() * 0.14,
          drag: 0.986,
          rot: Math.random() * Math.PI * 2,
          vr: (Math.random() - 0.5) * 0.32,
          w: 5 + Math.random() * 7,
          h: 3 + Math.random() * 4.5,
          color: COLORS[i % COLORS.length],
          spark: Math.random() < 0.28,
          sway: Math.random() * Math.PI * 2,
          life: 1,
          decay: 0.0075 + Math.random() * 0.008
        });
      }

      let raf = null;
      const step = () => {
        ctx.clearRect(0, 0, window.innerWidth, window.innerHeight);
        let alive = 0;
        for (const p of parts) {
          if (p.life <= 0) continue;
          alive++;
          p.vx *= p.drag;
          p.vy = p.vy * p.drag + p.g;
          p.sway += 0.08;
          p.x += p.vx + Math.sin(p.sway) * 0.6;
          p.y += p.vy;
          p.rot += p.vr;
          p.life -= p.decay;
          ctx.save();
          ctx.globalAlpha = Math.max(0, Math.min(1, p.life * 1.5));
          ctx.translate(p.x, p.y);
          ctx.rotate(p.rot);
          ctx.fillStyle = p.color;
          ctx.beginPath();
          if (p.spark) ctx.arc(0, 0, p.h * 0.45, 0, Math.PI * 2);
          else ctx.ellipse(0, 0, p.w * 0.5, p.h * 0.5, 0, 0, Math.PI * 2);
          ctx.fill();
          ctx.restore();
        }
        if (alive > 0) raf = requestAnimationFrame(step);
        else { if (raf) cancelAnimationFrame(raf); canvas.remove(); }
      };
      raf = requestAnimationFrame(step);
      setTimeout(() => canvas.remove(), 4500);
    };

    btn.addEventListener("click", (e) => {
      if (busy) return;
      busy = true;
      if (REDUCED) {
        btn.classList.add("is-done");
        setTimeout(() => { btn.classList.remove("is-done"); busy = false; }, 2600);
        return;
      }
      const r = btn.getBoundingClientRect();
      const px = e.clientX && e.clientY ? e.clientX - r.left : r.width / 2;
      const py = e.clientX && e.clientY ? e.clientY - r.top : r.height / 2;

      const rip = document.createElement("span");
      rip.className = "fb-ripple";
      const size = Math.max(r.width, r.height) * 2.3;
      rip.style.width = rip.style.height = size + "px";
      rip.style.left = px + "px";
      rip.style.top = py + "px";
      btn.appendChild(rip);
      setTimeout(() => rip.remove(), 750);

      btn.classList.add("is-firing", "is-done");
      celebrate(r.left + r.width / 2, r.top + r.height * 0.35);
      setTimeout(() => btn.classList.remove("is-firing"), 550);
      setTimeout(() => { btn.classList.remove("is-done"); busy = false; }, 3200);
    });
  })();

  // nav scroll
  const pill = document.getElementById("pill");
  const progressBar = document.getElementById("progressBar");
  const navLinks = [...document.querySelectorAll("[data-nav]")];
  const sections = ["languages", "install", "gallery", "contribute"]
    .map((id) => document.getElementById(id))
    .filter(Boolean);

  const onScroll = () => {
    const scrolled = window.scrollY > 24;
    if (pill) pill.classList.toggle("is-compact", scrolled);
    if (switchRoot) switchRoot.classList.toggle("is-hidden", scrolled);
    if (progressBar) {
      const max = document.documentElement.scrollHeight - window.innerHeight;
      progressBar.style.width = (max > 0 ? (window.scrollY / max) * 100 : 0) + "%";
    }
    const y = window.scrollY + 120;
    let current = null;
    for (const sec of sections) if (sec.offsetTop <= y) current = sec.id;
    navLinks.forEach((a) => {
      const href = a.getAttribute("href") || "";
      a.classList.toggle("is-active", !!current && href === `#${current}`);
    });
  };
  onScroll();
  window.addEventListener("scroll", onScroll, { passive: true });

  const nodes = document.querySelectorAll("[data-reveal]");
  if (!("IntersectionObserver" in window)) {
    nodes.forEach((n) => n.classList.add("is-in"));
    return;
  }
  const io = new IntersectionObserver(
    (entries) => {
      for (const entry of entries) {
        if (!entry.isIntersecting) continue;
        entry.target.classList.add("is-in");
        io.unobserve(entry.target);
      }
    },
    { threshold: 0.12, rootMargin: "0px 0px -8% 0px" }
  );

  nodes.forEach((el, i) => {
    el.style.transitionDelay = `${Math.min(i % 7, 6) * 50}ms`;
    io.observe(el);
  });
})();
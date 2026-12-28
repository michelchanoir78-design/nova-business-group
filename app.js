(() => {
  // Numéro WhatsApp : chiffres seulement, indicatif compris (ex. 243XXXXXXXXX).
  // Vide = WhatsApp laisse choisir le destinataire (aucun inconnu contacté en démo).
  const WHATSAPP = "243826521068";
  const wa = text => "https://wa.me/" + WHATSAPP + "?text=" + encodeURIComponent(text);
  const $ = (s, c = document) => c.querySelector(s), $$ = (s, c = document) => [...c.querySelectorAll(s)];

  $$("[data-wa]").forEach(a => { a.href = wa(a.dataset.wa); a.target = "_blank"; a.rel = "noopener"; });

  const burger = $(".burger"), menu = $("#menu");
  const setMenu = o => { menu.classList.toggle("open", o); burger.setAttribute("aria-expanded", o); };
  burger.addEventListener("click", () => setMenu(!menu.classList.contains("open")));
  addEventListener("keydown", e => { if (e.key === "Escape") setMenu(false); });

  // Apparition au défilement : uniquement pour les blocs encore hors écran
  if ("IntersectionObserver" in window) {
    const io = new IntersectionObserver(es => es.forEach(e => { if (e.isIntersecting) { e.target.classList.add("in"); io.unobserve(e.target); } }), { rootMargin: "0px 0px -40px" });
    const below = $$(".card, .split, .points > div, ol.steps li").filter(el => el.getBoundingClientRect().top > innerHeight);
    below.forEach(el => { el.classList.add("reveal"); io.observe(el); });
    document.documentElement.classList.add("js");
  }

  // Galerie : filtres + visionneuse
  const dlg = $("#viewer");
  if (dlg) {
    let current = 0;
    const shots = $$(".shot"), visible = () => shots.filter(s => !s.hidden);
    $$(".filters button").forEach(b => b.addEventListener("click", () => {
      $$(".filters button").forEach(x => x.setAttribute("aria-pressed", x === b));
      shots.forEach(s => { s.hidden = b.dataset.f !== "all" && s.dataset.cat !== b.dataset.f; s.classList.add("in"); });
    }));
    const show = i => {
      const list = visible(); current = (i + list.length) % list.length; const s = list[current];
      $("img", dlg).src = $("img", s).getAttribute("src"); $("img", dlg).alt = $("img", s).alt;
      $(".tag", dlg).textContent = $(".tag", s).textContent; $("h2", dlg).textContent = $("h3", s).textContent;
      $("p", dlg).textContent = s.dataset.long;
    };
    shots.forEach(s => s.addEventListener("click", () => { show(visible().indexOf(s)); dlg.showModal(); }));
    $("[data-prev]", dlg).onclick = () => show(current - 1);
    $("[data-next]", dlg).onclick = () => show(current + 1);
    $("[data-close]", dlg).onclick = () => dlg.close();
    dlg.addEventListener("keydown", e => { if (e.key === "ArrowLeft") show(current - 1); if (e.key === "ArrowRight") show(current + 1); });
  }

  // Formulaires : validation puis message WhatsApp (aucun serveur, aucune donnée stockée)
  const rules = {
    nom: v => v.length >= 3 || "Indiquez votre nom complet (3 caractères minimum).",
    telephone: v => (/^\+?[\d\s().-]+$/.test(v) && v.replace(/\D/g, "").length >= 9 && v.replace(/\D/g, "").length <= 15) || "Numéro invalide. Exemple : +243 81 000 0000.",
    email: v => /^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/.test(v) || "Adresse e-mail invalide. Exemple : nom@domaine.com.",
    service: v => !!v || "Choisissez un service.",
    message: v => v.length >= 15 || "Décrivez votre besoin en 15 caractères minimum."
  };
  $$("form[data-kind]").forEach(form => {
    const out = $(".result", form);
    const check = el => {
      const r = rules[el.name]; if (!r) return true;
      const res = r(el.value.trim()), ok = res === true;
      el.setAttribute("aria-invalid", !ok); $("#" + el.id + "-err").textContent = ok ? "" : res; return ok;
    };
    const fields = $$("input,select,textarea", form);
    fields.forEach(el => el.addEventListener("input", () => { out.hidden = true; if (el.getAttribute("aria-invalid") === "true") check(el); }));
    form.addEventListener("submit", e => {
      e.preventDefault();
      const bad = fields.filter(el => !check(el));
      if (bad.length) { bad[0].focus(); return; }
      const text = [form.dataset.kind + " — NOVA BUSINESS GROUP", ...fields.filter(el => el.value.trim()).map(el => el.labels[0].textContent.replace(" (facultatif)", "") + " : " + el.value.trim())].join("\n");
      $("pre", out).textContent = text; $("a", out).href = wa(text); out.hidden = false;
      out.scrollIntoView({ block: "nearest" });
    });
    $("[data-copy]", out).addEventListener("click", ev => {
      const t = $("pre", out).textContent, b = ev.currentTarget;
      const fail = () => { getSelection().selectAllChildren($("pre", out)); b.textContent = "Texte sélectionné, copiez-le"; };
      navigator.clipboard ? navigator.clipboard.writeText(t).then(() => b.textContent = "Message copié", fail) : fail();
    });
  });

  // Pré-sélection du service : devis.html#digital
  const sel = $("#service"), pick = () => { const o = sel && $(`option[data-slug="${location.hash.slice(1)}"]`, sel); if (o) sel.value = o.value; };
  pick(); addEventListener("hashchange", pick);
})();

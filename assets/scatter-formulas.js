/* One component for the scattered formula links.
   About and Home already ship their own field and are skipped.
   Placement stays inside the gutter reserved before first paint. */
(function () {
  try {
    if (document.querySelector(".af-field")) return;
    var body = document.body;
    if (!body) return;
    var cls = " " + (body.className || "") + " ";
    var page = (location.pathname.split("/").pop() || "index.html");
    var dense = cls.indexOf(" af-earth ") !== -1;
    var on = dense || cls.indexOf(" soln-page ") !== -1 || cls.indexOf(" myth-page ") !== -1 || page === "Undergraduate_Studies.html";
    if (!on) return;
    var main = document.querySelector("main");
    if (!main) return;
    var mcs = getComputedStyle(main);
    var gutter = Math.min(parseFloat(mcs.paddingLeft) || 0, parseFloat(mcs.paddingRight) || 0);
    if (!(gutter >= 56)) return;

    var lang = (document.documentElement.getAttribute("lang") || "en").slice(0, 2);
    var NOTE = {
      en: "Each formula opens a worked example.",
      fr: "Chaque formule ouvre un exemple résolu.",
      es: "Cada fórmula abre un ejemplo resuelto.",
      it: "Ogni formula apre un esempio svolto.",
      ar: "كل معادلة تفتح مثالًا محلولًا.",
      he: "כל נוסחה פותחת דוגמה פתורה."
    };
    var note = NOTE[lang] || NOTE.en;
    var GENERAL = [
      ["vorbit", "v = √(μ/r)"],
      ["period", "T = 2π√(a³/μ)"],
      ["visviva", "v² = μ(2/r − 1/a)"],
      ["hohmann", "Δv Hohmann"],
      ["lift", "L = ½ρV²SC_L"],
      ["drag", "D = ½ρV²SC_D"],
      ["rocket", "Δv = v_e ln(m₀/m_f)"],
      ["weight", "W = mg"]
    ];
    var SPACE = [
      ["vorbit", "v = √(μ/r)"],
      ["period", "T = 2π√(a³/μ)"],
      ["visviva", "v² = μ(2/r − 1/a)"],
      ["hohmann", "Δv Hohmann"],
      ["rocket", "Δv = v_e ln(m₀/m_f)"],
      ["weight", "W = mg"]
    ];
    var WATER = [
      ["density", "ρ = p / [0.2869 (T + 273.1)]"],
      ["bernoulli", "p + ½ρV² = constant"],
      ["reynolds", "Re = ρVc/μ"],
      ["drag", "D = ½ρV²SC_D"],
      ["weight", "W = mg"]
    ];
    var AERO = [
      ["lift", "L = ½ρV²SC_L"],
      ["drag", "D = ½ρV²SC_D"],
      ["weight", "W = mg"],
      ["rocket", "Δv = v_e ln(m₀/m_f)"],
      ["bernoulli", "p + ½ρV² = constant"],
      ["reynolds", "Re = ρVc/μ"]
    ];
    var stick = body.getAttribute("data-stick") || "";
    var set = GENERAL;
    if (stick === "space" || /hp-space|hp-galileo|hp-planetary-defense|hp-earth-observation|hp-space-weather|hp-space-disposal/.test(cls)) set = SPACE;
    else if (stick === "water" || /hp-oceans|hp-lakes|hp-rivers|hp-polar/.test(cls)) set = WATER;
    else if (stick === "aero" || page === "Undergraduate_Studies.html") set = AERO;

    var phone = window.matchMedia("(max-width: 800px)").matches;
    var budget = gutter - (phone ? 12 : 36);
    var ctx = document.createElement("canvas").getContext("2d");
    function widthOf(text, px) {
      ctx.font = "500 " + px + "px Georgia, 'Times New Roman', serif";
      return ctx.measureText(text).width;
    }
    function fit(text, prefer) {
      var px = prefer;
      var min = 11;
      while (px > min && widthOf(text, px) > budget) px -= 0.5;
      if (widthOf(text, px) > budget) return 0;
      return px;
    }

    var nav = document.getElementById("topnav");
    var navH = nav ? Math.ceil(nav.getBoundingClientRect().height || 0) : 0;
    if (!(navH >= 72)) navH = 140;
    var vh = window.innerHeight || 800;
    var top0 = navH + 22;
    var usable = vh - top0 - 36;
    if (usable < 160) return;

    var rots = [-11, 7, 10, -8, -5, 9, 4, -12, 6, -7];
    var field = document.createElement("div");
    field.className = "af-field";
    field.setAttribute("role", "navigation");
    field.setAttribute("aria-label", note);
    field.style.position = "fixed";
    field.style.inset = "0";
    field.style.zIndex = "4";
    field.style.pointerEvents = "none";

    function add(eq, i, topPx, side, kind, prefer) {
      var px = fit(eq[1], prefer);
      if (!px) return;
      var a = document.createElement("a");
      a.className = "af-eq " + kind;
      a.href = "Formula_Help.html#" + eq[0];
      a.title = note;
      a.style.setProperty("--i", String(i));
      a.style.setProperty("--lr", rots[i % rots.length] + "deg");
      a.style.fontSize = px + "px";
      a.style.top = Math.round(topPx) + "px";
      a.style.color = "#243038";
      a.style.fontFamily = "Georgia, 'Times New Roman', serif";
      a.style.textDecoration = "none";
      a.style.whiteSpace = "nowrap";
      a.style.position = "absolute";
      a.style.textShadow = "0 0 8px #ebebeb, 0 0 2px #fff";
      if (side === "end") a.style.insetInlineEnd = ".45rem";
      else a.style.insetInlineStart = ".45rem";
      var bdi = document.createElement("bdi");
      bdi.setAttribute("dir", "ltr");
      bdi.textContent = eq[1];
      a.appendChild(bdi);
      field.appendChild(a);
    }

    var nDesk = dense ? Math.max(14, Math.min(22, Math.floor(usable / 70))) : Math.max(6, Math.min(8, Math.floor(usable / 110)));
    var i, top;
    for (i = 0; i < nDesk; i++) {
      top = top0 + (usable * (i + 0.35)) / nDesk;
      add(set[i % set.length], i, top, i % 2 ? "end" : "start", "af-d", dense ? 17 : 19);
    }
    var shorts = [["weight", "W = mg"], ["hohmann", "Δv Hohmann"], ["vorbit", "v = √(μ/r)"], ["lift", "L = ½ρV²SC_L"]];
    var nPh = dense ? 4 : 3;
    for (i = 0; i < nPh; i++) {
      top = top0 + (usable * (i + 0.45)) / nPh;
      add(shorts[i % shorts.length], i, top, i % 2 ? "end" : "start", "af-ph", 12);
    }
    if (!field.childElementCount) return;
    document.body.appendChild(field);
  } catch (e) {}
})();

// The method page. index.html carries the complete English page and works without
// JavaScript. This module adds the German text (?lang=de), the language link, the dark-scheme
// toggle and the current section in the navigation. Copy buttons come from the shared
// assets/dhcraft/dhcraft-copy.js, which reads <html lang> after this module has set it, because
// module scripts run in document order. Prompts, commands and file names stay English, as the
// rule documents they address are, and carry lang="en" in the markup.

const LANG_STORE = "grounded-vault-lang";
const THEME_STORE = "grounded-vault-theme";
const TERMS = "https://github.com/DigitalHumanitiesCraft/grounded-vault/blob/main/knowledge/index.md";
const REPO = "https://github.com/DigitalHumanitiesCraft/grounded-vault/blob/main";

const SWITCH = {
  en: { to: "Deutsch", label: "Seite auf Deutsch anzeigen" },
  de: { to: "English", label: "Show this page in English" },
};

// German text by the data-t key of its element. Elements marked data-t-html receive inline
// markup (code, links) from this file only, never from data or the URL.
const PAGE_DE = {
  "meta.description": `Wissenschaftliche Aussagen bis zur Quelle zurückverfolgen und beim Überarbeiten wichtige Einschränkungen bewahren. Grounded Vault mit Beispiel und Prompts für KI-Agenten.`,
  "skip": "Zum Inhalt",
  "nav.label": "Abschnitte",
  "nav.origin": "Herkunft",
  "nav.reuse": "Nachnutzung",
  "nav.example": "Beispiel",
  "nav.limits": `Befunde und Grenzen`,
  "nav.citation": "Zitation",
  "head.github": "Repository auf GitHub",
  "head.theme": "Dunkles Farbschema",

  "intro.lead": `Grounded Vault ist eine Vorlage für Forschungsprojekte, in denen Menschen mit KI-Agenten schreiben. Von einem Satz im fertigen Text lässt sich der Weg bis zur Quellstelle, Datenzeile oder Berechnung zurückverfolgen. So können Sie prüfen, ob beim Kürzen eine Bedingung verloren ging, die für die Aussage entscheidend ist.`,
  "figure.region": "Grafik der Provenienzkette, auf schmalen Bildschirmen seitlich scrollbar",
  "figure.alt": "Fünf Schichten, von einem Agenten gebaut, von oben nach unten Output, Assertions, Destillate, Markdown-Fassungen und Quellen, jede in der darunterliegenden verankert. Daneben drei Prüfungen, Validierung durch ein Skript, Maschinenprüfung durch ein zweites LLM und Verifikation durch einen Menschen, und die Statusleiter grounded, validated, verified. Die Beschriftung der Grafik ist englisch.",
  "figure.p1": `Am Anfang steht die <a href="${TERMS}#source">Quelle</a>. Aus einem lokalen Dokument erstellt der Agent eine <a href="${TERMS}#markdown-representation">Markdown-Fassung</a> mit einer festen <a href="${TERMS}#block-id">Block-ID</a> je Passage. Original und Fassung bleiben danach unverändert. Für extern aufbewahrte Publikationen verweist ein bibliografischer Eintrag auf das Werk. Im <a href="${TERMS}#distillate">Destillat</a> hält der Agent die Kernaussagen einer Quelle fest, jeweils mit eigener ID und Fundstelle. Eine <a href="${TERMS}#assertion">Assertion</a> stützt sich auf eine oder mehrere Kernaussagen. Im <a href="${TERMS}#chapter">Kapitel</a> verbindet eine Fußnote jede wesentliche quellenbasierte Aussage mit einer Assertion. Wer einen eigenen Schluss zieht, kennzeichnet ihn als <a href="${TERMS}#posit">Posit</a> und nennt die Begründung und die offene Belegfrage.`,
  "figure.p2": `Diese maschinell auflösbaren Verknüpfungen heißen <a href="${TERMS}#grounding">Grounding</a>. Die <span class="cat cat-validation">Validierung</span> prüft die Dokumentstruktur und die Ziele der Verweise. Bei der <span class="cat cat-review">Maschinenprüfung</span> vergleicht ein Sprachmodell eine Kernaussage mit der Quelle oder eine Assertion mit den zugehörigen Kernaussagen. Erst die für die <span class="cat cat-verification">Verifikation</span> zuständige Person entscheidet, ob die jeweilige Verbindung als <a href="${TERMS}#evidence">Beleg</a> gilt.`,
  "figure.p3": `Jede Datei dokumentiert die abgeschlossenen Prüfungen mit Datum. Für den Status <code>validated</code> brauchen Destillate und Assertions sowohl die Validierung als auch die Maschinenprüfung. Ein Kapitel kann diesen Status nach der Validierung erreichen, sobald alle zitierten Assertions ihn erreicht haben. Nur die menschliche Verifikation führt zu <code>verified</code>. Auf der <a href="${TERMS}#status-ladder">Statusleiter</a> begrenzt der niedrigste Prüfstand der verknüpften Grundlagen den Status des Dokuments. Die <a href="${REPO}/knowledge/operations.md#check">Prüfverfahren</a> sind im Repository beschrieben.`,

  "origin.title": "Herkunft",
  "origin.p": `Grounded Vault erweitert <a href="https://dhcraft.org/Promptotyping/">Promptotyping</a> für Texte, deren Aussagen sich an Quellen prüfen lassen müssen. Beim Promptotyping entwickeln Forschende und KI-Agenten einen Prototyp auf Grundlage des Projektwissens in <code>knowledge/</code>. Was sie beim Testen lernen, arbeiten sie dort wieder ein. Die Assertion in Grounded Vault folgt dem Prinzip der Nanopublikation. Sie dokumentiert eine einzelne Aussage zusammen mit ihrer Herkunft. Das <a href="${REPO}/docs/concept.md">Konzeptpapier</a> erläutert die Bezüge zur historischen Quellenkritik, zur digitalen Edition und zum Datenmodell W3C PROV.`,
  "origin.terms": `Die Prüfung durch ein Skript heißt bei Grounded Vault Validierung, im Promptotyping-Manuskript <span lang="en">verification</span>. Das fachliche Urteil eines Menschen heißt hier Verifikation, dort <span lang="en">scholarly validation</span>. Die Maschinenprüfung ist eine Form der Prüfung durch einen Agenten (<span lang="en">agentic review</span>). Dabei beurteilt ein großes Sprachmodell (LLM) eine Aussage anhand des vorgelegten Materials.`,

  "reuse.title": "Nachnutzung",
  "reuse.lead": "Für die Arbeit mit der Vorlage benötigen Sie <a href=\"https://git-scm.com/downloads\">Git</a>, <a href=\"https://docs.astral.sh/uv/getting-started/installation/\">uv</a> für die Python-Umgebung und einen Coding-Agenten, der Dateien liest und schreibt, etwa <a href=\"https://code.claude.com/docs/en/setup\">Claude Code</a> oder Codex. <a href=\"https://obsidian.md\">Obsidian</a> erleichtert das Öffnen der Verweise und ist optional.",
  "reuse.s1": "Repository anlegen",
  "reuse.s1.text": "Auf GitHub die Schaltfläche <a href=\"https://github.com/DigitalHumanitiesCraft/grounded-vault/generate\">„Use this template“</a> wählen und das neue Repository klonen.",
  "reuse.s2": "Installieren und validieren",
  "reuse.s2.text": "Ein frisches Template meldet <code>W-EMPTY</code>, <code>W-NO-OUTPUT</code> und <code>W-PLACEHOLDER</code>, bis Parameter und Inhalt eingetragen sind.",
  "reuse.s3": "Parameter mit dem Agenten setzen",
  "reuse.s3.text": "Der Agent fragt nach Zweck, Themen, Quellen, Textsorte, Sprache und Stil. Legen Sie fest, wer die Belege prüft, welche Prüfverfahren gelten und welche Regeln der Agent in Ihrer Arbeitsumgebung beachten soll.",
  "reuse.s4": "Eine Quelle durch alle Schichten führen",
  "reuse.s4.text": `Legen Sie ein Original in <code>00_sources/</code> ab. Es bleibt standardmäßig außerhalb von Git. Für die optionale <a href="${REPO}/knowledge/operations.md#optional-chapter-readback">Schlussprüfung des Kapitels</a> lesen Sie den Entwurf zunächst ohne Fußnoten. Welchen Schluss würden Sie ziehen? Verfolgen Sie ihn zurück zur Quelle und prüfen Sie, ob eine ausgelassene Bedingung seine Bedeutung verändert.`,
  "label.shell": "Shell, in der Wurzel des Repositorys",
  "label.prompt": "Prompt",
  "label.reviewer": "Prompt für das prüfende LLM",

  "dl.title": "Dateien zum Herunterladen",
  "dl.svg": "die Grafik, für Paper und Folien",
  "dl.png": "die Grafik als Bild, 1600 mal 900",
  "dl.entry": "diese Seite, Titel und Grafik, 1600 mal 900",
  "dl.example": "das Beispiel, 1600 mal 900",
  "dl.all": "Alle Dateien mit dem Template-Repository (ZIP)",

  "example.title": "Beispiel an der Entity-Definition von PROV-DM",
  "example.lead": "Das Beispiel führt eine öffentliche Quelle, die Entity-Definition der <a href=\"https://www.w3.org/TR/2013/REC-prov-dm-20130430/#term-entity\">W3C-Empfehlung PROV-DM</a>, durch alle Schichten. Die Prompts der Reihe nach in einer frischen Kopie des Templates ausführen und jedes Ergebnis mit den Dateien in <a href=\"https://github.com/DigitalHumanitiesCraft/grounded-vault/tree/main/examples/prov-entity\"><code>examples/prov-entity/</code></a> vergleichen, deren IDs und Wortlaut die Dateien des eigenen Agenten nicht treffen müssen.",
  "ex.s1": "Für das Beispiel instanziieren",
  "ex.r1": "<code>knowledge/specification.md</code> mit den Vorgaben des Beispiels und <code>30_assertions/MOC-Provenance.md</code> als Verzeichnis der Assertions zum Thema Provenienz.",
  "ex.s2": "Die Quelle aufnehmen",
  "ex.r2": "<code>10_markdown/documents/prov-entity.md</code>, die Definition als ein Absatz, der mit seiner Block-ID endet, im Beispiel <code>^entity-definition</code>.",
  "ex.s3": "Destillieren",
  "ex.r3": "<code>20_distillates/documents/prov-entity.md</code> mit einer Kernaussage, ihrem Anker <code>[[10_markdown/documents/prov-entity#^entity-definition]]</code> und der Statement-ID <code>^s1</code>.",
  "ex.s4": "Die Assertion bilden",
  "ex.r4": "<code>30_assertions/prov-entity-definition.md</code>, mit Verweis auf <code>[[20_distillates/documents/prov-entity#^s1]]</code> und im Themenverzeichnis verzeichnet.",
  "ex.s5": `Das Kapitel schreiben und die Reichweite der Aussage prüfen`,
  "ex.r5": `In <a href="${REPO}/examples/prov-entity/40_output/01-entity-definition.md"><code>40_output/01-entity-definition.md</code></a> verweist die Fußnote auf <code>[[30_assertions/prov-entity-definition]]</code>. Laut <a href="${REPO}/examples/prov-entity/00_sources/prov-entity.txt">Quelle</a> müssen nur <em>einige</em> Eigenschaften einer Entität feststehen. Wer daraus „alle Eigenschaften“ macht, verändert die Definition. Der Validator könnte trotzdem <code>CHAPTER FORM-CLEAN</code> melden, denn die Fußnote führt weiterhin zum richtigen Dokument.`,
  "ex.s6": "Die Paare exportieren",
  "ex.r6": "<code>prompts.jsonl</code> mit zwei Paaren, der Passage mit der Kernaussage und der Kernaussage mit der Assertion.",
  "ex.s7": "In einer eigenen Sitzung prüfen",
  "ex.s7.text": "<code>prompts.jsonl</code> in einen leeren Ordner außerhalb des Repositorys kopieren und dort eine Sitzung eines LLM einer anderen Modellfamilie starten.",
  "ex.r7": "<code>verdicts.jsonl</code>, eine Zeile je Paar, im Beispiel beide <code>fully supports</code>.",
  "ex.s8": "Die Urteile verbuchen",
  "ex.s8.text": "<code>verdicts.jsonl</code> in die Wurzel des Repositorys kopieren. Den ersten Befehl ausführen. Lautet ein Urteil anders als <code>fully supports</code>, Aussage und Quelle vergleichen, die Lücke beheben und die Schritte 6 und 7 wiederholen. <code>--apply</code> erst verwenden, wenn der erste Befehl für jedes Paar die vollständige Übereinstimmung bestätigt.",
  "ex.r8": "<code>checked.machine-review</code> mit Datum an Destillat und Assertion. Status und <code>checked.validation</code> bleiben unverändert.",
  "ex.s9": "Den Status eintragen",
  "ex.r9": "Destillat und Assertion auf <code>validated</code> mit beiden Daten, das Kapitel auf <code>validated</code> mit seinem Validierungsdatum und die Urteile unter <code>checks/</code>, wie im Beispiel <code>checks/review-2026-10-03.jsonl</code>.",
  "ex.s10": "Verifikation",
  "ex.s10.text": "Die Verifikationsrolle liest die Assertion neben ihrer Passage und setzt, wo die Begründung stimmt, <code>status: verified</code> mit <code>checked.verification</code>. Im eingecheckten Beispiel ist dieser Schritt nicht erfolgt.",
  "ex.check": "Das eingecheckte Beispiel prüfen, in der Wurzel dieses Repositorys",

  "limits.title": `Befunde, Grenzen, Lizenz und Zitation`,
  "limits.design": `In einem explorativen Vergleich überarbeiteten KI-Agenten dieselben wissenschaftlichen Entwürfe bei gleichem Quellenzugang und gleicher Wortgrenze. Weitere Agenten prüften, welche vorab ausgewählten Angaben jeder Text vollständig und korrekt wiedergab. Sie kannten die jeweilige Schreibanweisung nicht.`,
  "limits.results": `Im ersten Versuch gingen bei einer umfassenden Prüfung der Argumentation Einzelheiten verloren, die bei der gewöhnlichen Überarbeitung erhalten blieben. Im zweiten Versuch sollten die Agenten gezielt korrigieren und das Ergebnis mit dem Entwurf vergleichen. Bei der gezielten wie bei der gewöhnlichen Überarbeitung blieben alle bereits vollständigen Angaben erhalten. Die gezielte Korrektur schloss mehr Lücken.`,
  "limits.uncertainty": `Die zweite Anweisung entstand anhand derselben kleinen Aufgabenauswahl. Schreibende und bewertende Agenten nutzten dieselbe Modellfamilie. Die Unterschiede waren statistisch unsicher. Ob die Argumentation besser wird und das Verfahren bei neuen Themen hilft, bleibt offen.`,
  "limits.repair": `Einige Ergänzungen standen im fertigen Absatz, fehlten aber weiterhin in der Assertion. Steht ein Detail nur in der Quelle, ergänzen Sie zuerst Destillat und Assertion. Prüfen Sie die betroffenen Stellen erneut. Die Schlusslektüre allein ändert keinen Prüfstatus.`,
  "limits.scope": `Die Maschinenprüfung kann Fehler übersehen. Eine andere Modellfamilie garantiert keine Unabhängigkeit. Bei einer Stichprobe gelten nur die von einem Menschen bestätigten Verbindungen als Belege. Für nichttextliche Bilder und Code als Ergebnis sind die Anker noch offen.`,
  "limits.licence": "Eigene Texte stehen unter <a href=\"https://github.com/DigitalHumanitiesCraft/grounded-vault/blob/main/LICENSE\">CC BY 4.0</a>, Code in <code>tools/</code>, <code>tests/</code> und ausführbaren Beispielen unter <a href=\"https://github.com/DigitalHumanitiesCraft/grounded-vault/blob/main/LICENSE-MIT\">MIT</a>, und der Auszug aus PROV-DM behält die W3C-Dokumentlizenz. Die gemeinsamen DHCraft-Dateien, das DHCraft-Logo und die Schriften behalten <a href=\"assets/dhcraft/LICENSE.md\">ihre eigenen Bedingungen</a>.",
  "limits.cite": "Zitation, Metadaten in <a href=\"https://github.com/DigitalHumanitiesCraft/grounded-vault/blob/main/CITATION.cff\"><code>CITATION.cff</code></a>",

  "foot.by": "Veröffentlicht von",
  "foot.licence": "Text CC BY 4.0, Code MIT, ausgenommen das DHCraft-Logo",
  "foot.source": "Quelle auf GitHub",
  "foot.imprint": "Impressum:",
};

function stored(key) {
  try {
    return localStorage.getItem(key);
  } catch {
    return null;
  }
}

function store(key, value) {
  try {
    localStorage.setItem(key, value);
  } catch {
    // Storage can be blocked; the choice then holds for this visit only.
  }
}

function currentLang() {
  const asked = new URLSearchParams(location.search).get("lang");
  if (asked === "de" || asked === "en") return asked;
  return stored(LANG_STORE) === "de" ? "de" : "en";
}

function translate() {
  const description = document.querySelector('meta[name="description"]');
  if (description && PAGE_DE["meta.description"]) {
    description.setAttribute("content", PAGE_DE["meta.description"]);
  }
  for (const node of document.querySelectorAll("[data-t]")) {
    const text = PAGE_DE[node.dataset.t];
    if (text === undefined) continue;
    if (node.hasAttribute("data-t-html")) node.innerHTML = text;
    else node.textContent = text;
  }
  for (const node of document.querySelectorAll("[data-t-label]")) {
    const text = PAGE_DE[node.dataset.tLabel];
    if (text !== undefined) node.setAttribute("aria-label", text);
  }
  for (const node of document.querySelectorAll("[data-t-alt]")) {
    const text = PAGE_DE[node.dataset.tAlt];
    if (text !== undefined) node.setAttribute("alt", text);
  }
}

function initLanguage(lang) {
  const other = lang === "en" ? "de" : "en";
  const link = document.getElementById("lang-switch");
  const url = new URL(location.href);
  url.searchParams.set("lang", other);
  const updateTarget = () => { link.href = url.search + location.hash; };
  updateTarget();
  window.addEventListener("hashchange", updateTarget);
  link.hreflang = other;
  link.lang = other;
  link.textContent = SWITCH[lang].to;
  link.setAttribute("aria-label", SWITCH[lang].label);
  link.hidden = false;
  link.addEventListener("click", () => store(LANG_STORE, other));
}

// The head script has already applied a stored choice; the toggle only flips and stores it.
function initTheme() {
  const root = document.documentElement;
  const button = document.getElementById("theme-toggle");
  const sync = () => button.setAttribute("aria-pressed", String(root.dataset.theme === "dark"));
  sync();
  button.addEventListener("click", () => {
    root.dataset.theme = root.dataset.theme === "dark" ? "light" : "dark";
    store(THEME_STORE, root.dataset.theme);
    sync();
  });
}

function initNavState() {
  const links = new Map([...document.querySelectorAll(".site-nav a")].map((link) => [link.hash.slice(1), link]));
  const ids = ["top", ...links.keys()];
  const setActive = (activeId) => {
    for (const [id, link] of links) {
      if (id === activeId) link.setAttribute("aria-current", "true");
      else link.removeAttribute("aria-current");
    }
  };
  const observer = new IntersectionObserver((entries) => {
    for (const entry of entries) {
      if (entry.isIntersecting) setActive(entry.target.id);
    }
  }, { rootMargin: "-30% 0px -60% 0px" });
  for (const id of ids) {
    const section = document.getElementById(id);
    if (section) observer.observe(section);
  }
  const lastId = ids.at(-1);
  if (lastId) {
    window.addEventListener("scroll", () => {
      if (window.scrollY + window.innerHeight >= document.documentElement.scrollHeight - 4) {
        setActive(lastId);
      }
    }, { passive: true });
  }
}

const lang = currentLang();
document.documentElement.lang = lang;
if (lang === "de") translate();
initLanguage(lang);
initTheme();
initNavState();

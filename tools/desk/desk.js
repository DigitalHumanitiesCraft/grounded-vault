"use strict";
const el = id => document.getElementById(id);
async function loadData(path) {
  const snapshot = el("snapshot");
  if (snapshot) return JSON.parse(snapshot.textContent)[path];
  const response = await fetch(path);
  if (!response.ok) throw Error("Unavailable resource");
  return response.json();
}
const form = el("decision");
const key = "grounded-vault.decisions.v1";
let cases, current, index, dirty = false, selected = "";
function add(parent, tag, text, lang) {
  const node = document.createElement(tag);
  node.textContent = text;
  if (lang) node.lang = lang;
  parent.append(node);
  return node;
}
function log() {
  const records = JSON.parse(localStorage.getItem(key) ?? "[]");
  if (!Array.isArray(records)) throw Error("Invalid history");
  return records;
}
function changed() {
  dirty = true;
  const revise = form.elements.choice.value === "Überarbeiten";
  el("revision").hidden = !revise;
  el("draft").required = revise;
  el("reason").setCustomValidity("");
  el("draft").setCustomValidity("");
}
function restore() {
  form.reset(); el("version").value = selected;
  changed();
  dirty = false;
}
function safeToLeave() {
  return !dirty || confirm("Ungespeicherte Eingabe verwerfen?");
}
function historyView() {
  const history = el("history");
  history.replaceChildren();
  const list = log().filter(r => r.chapter === current.chapter && r.sentence === index + 1).reverse();
  el("historyTitle").textContent = "Verlauf für diesen Satz (" + list.length + ")";
  const picker = el("version");
  picker.replaceChildren(new Option("Original", ""));
  for (const r of list.filter(r=>r.version === current.version && r.draft)) {
    picker.add(new Option("Vorschlag vom " + new Date(r.date).toLocaleString("de-AT"),r.id));
  }
  picker.value = selected;
  if (picker.selectedIndex < 0) selected = picker.value = "";
  el("examined").hidden = !selected;
  el("examined").textContent = selected ? list.find(r=>r.id===selected).draft : current.sentences[index];
  el("suggest").hidden = !!selected || !!current.original || index !== current.sentences.length-1;
  const latest = list.find(r=>r.parent===selected);
  const followup = latest?.draft && list.find(r=>r.parent===latest.id);
  el("status").textContent = !latest ? "Noch offen" : latest.version === current.version ?
    latest.choice + (followup ? " / Neufassung beurteilt" : latest.draft ? " / Neufassung offen" : "") : "Belege oder Text geändert. Erneut prüfen.";
  for (const r of list) {
    add(history,"strong",r.choice + " / " + new Date(r.date).toLocaleString("de-AT"));
    if (r.version !== current.version) add(history,"p","Früherer Stand der Belegkette");
    add(history,"blockquote",r.original,"en");
    add(history,"p",r.reason);
    if (r.draft) add(history,"blockquote",r.draft,"en");
  }
}
function selectSentence(i) {
  selected = ""; index = i;
  restore();
  [...el("paragraph").children].forEach((b,j) => b.setAttribute("aria-pressed", String(j === i)));
  el("target").textContent = "Satz " + (i+1) + " beurteilen";
  el("reading").open = false;
  el("comment").textContent = current.original ?
    "Im Auszug steht „some fixed aspects“. Prüfe, ob die Kurzfassung deutlich macht, dass nur einzelne Aspekte festliegen müssen." :
    i === 0 ? "Die Zahlen stammen aus Agentenberichten. Jede Zeile steht für ein Dokument. Vergleiche die Zahl der Zeilen und die Summe der Prüfpaare getrennt." :
    i === 1 ? "Vergleiche für jede Ebene die Zahl der Dokumente mit der Summe der gemeldeten Prüfpaare." :
    "Der Anteil bezieht sich auf die gemeldeten Prüfpaare. Wie viel Zeit ihre Prüfung beanspruchte, wurde hier nicht erfasst.";
  historyView();
}
function totals() {
  const rows = Object.entries(current.counts);
  const sum = n => rows.reduce((a,[,values]) => a+values[n],0);
  const percent = n => (100*n/sum(1)).toLocaleString("de-AT",{maximumFractionDigits:1})+" %";
  const labels = {distillate:"Verdichtung",assertion:"Assertion",chapter:"Kapitel"};
  const table = add(el("evidence"),"table","");
  const head = table.createTHead().insertRow();
  for (const title of ["Ebene","Dokumente","Paare","Anteil"]) add(head,"th",title);
  const body = table.createTBody();
  for (const [layer,[docs,pairs]] of rows) {
    const row = body.insertRow();
    add(row,"th",labels[layer]).scope = "row";
    add(row,"td",docs);
    add(row,"td",pairs);
    add(row,"td",percent(pairs));
  }
  const foot = table.createTFoot().insertRow();
  for (const v of ["Gesamt",sum(0),sum(1),"100 %"]) add(foot,"th",v);
  const n = current.counts.distillate[1];
  add(el("evidence"),"p",n+" von "+sum(1)+" gemeldeten Prüfpaaren entfallen auf die Verdichtung.").className = "finding";
  add(el("evidence"),"p","Ein Agent hat die Zahlen aus Einzelberichten übertragen. Ein vollständiges Protokoll zum Gegenprüfen fehlt.").className = "hint";
  el("rawtitle").textContent = "Übernommene Daten ansehen ("+current.rows.length+" Zeilen)";
  add(el("records"),"code",current.path);
  add(el("records"),"p",current.scope,"en");
  const data = add(el("records"),"table","");
  const h = data.insertRow();
  for (const name of ["Ebene","Dokument","Paare"]) add(h,"th",name);
  for (const r of current.rows) {
    const row = data.insertRow();
    for (const v of [labels[r.layer],r.document,r.pairs_reviewed]) add(row,"td",v);
  }
  el("suggest").onclick = () => {
    if (el("draft").value && !confirm("Neufassung ersetzen?")) return;
    form.elements.choice.value = "Überarbeiten";
    el("draft").value = "Of the "+sum(1)+" pairs reported by the reviewing agents in this pass, "+n+" ("+
      (100*n/sum(1)).toFixed(1)+"%) were at the distillate layer.";
    changed();
    el("draft").focus();
  };
}
function showCase() {
  current = cases[Number(el("case").value)];
  for (const id of ["paragraph","steps","reviews","evidence","records"]) el(id).replaceChildren();
  document.querySelectorAll("details").forEach(d => d.open = false);
  const example = !!current.original;
  el("label").textContent = (example ? "Kontrollfall" : "Methodenmanuskript") + " / Fußnote " + current.note;
  el("title").textContent = example ? "Entity definition" : "Findings from the first review pass";
  current.sentences.forEach((s,i) => {
    const b = add(el("paragraph"),"button",s+" ","en");
    b.onclick = () => { if (index !== i && safeToLeave()) selectSentence(i); };
  });
  el("hint").textContent = example ? "Der Satz ist zur Prüfung ausgewählt." : "Wähle einen Satz. Alle verweisen auf dieselbe Assertion.";
  let matches = 0;
  current.checks.forEach((c,i) => {
    const name = i ? "Verdichtung "+i : "Assertion";
    add(el("steps"),"strong",name);
    add(el("steps"),"p",c.statement,"en");
    add(el("steps"),"code",c.id.split("<-")[0]);
    add(el("steps"),"code",c.anchor);
    if (c.review) {
      matches++;
      add(el("reviews"),"strong",name+" / "+c.review.recorded_at.slice(0,10));
      add(el("reviews"),"p",c.review.response,"en");
      add(el("reviews"),"small",c.review.reviewer);
    }
  });
  el("reviewTitle").textContent = "Maschineller Review ("+matches+" von "+current.checks.length+" Paaren)";
  add(el("reviews"),"p",matches ? "Die Urteile gelten für die jeweils verglichenen Texte. Der Satz im Kapitel wurde dabei nicht geprüft." :
    "Für diese Paare liegt hier kein passendes Einzelurteil vor. Die historischen Zahlen beschreiben einen früheren Prüflauf.");
  el("origin").textContent = example ? "W3C / PROV-DM / 5.1.1" : "Agentenberichte / 10. August 2026";
  el("question").textContent = example ? "Welche Aspekte sind festgelegt?" : "Was wurde gezählt?";
  if (example) {
    add(el("evidence"),"blockquote",current.original.split("\n").at(-1),"en");
    el("rawtitle").textContent = "Quellenauszug und Lizenz";
    add(el("records"),"pre",current.original,"en");
  } else totals();
  selectSentence(current.sentences.length-1);
  el("workspace").hidden = !el("practice").hidden;
}
form.oninput = e => { if (e.target !== el("version")) changed(); };
el("version").onchange = () => {
  if (!safeToLeave()) { el("version").value = selected; return; }
  selected = el("version").value;
  restore();
  historyView();
};
el("discard").onclick = () => { if (safeToLeave()) restore(); };
el("case").onchange = () => {
  if (safeToLeave()) showCase();
  else el("case").value = String(cases.indexOf(current));
};
form.onsubmit = event => {
  event.preventDefault();
  const choice = form.elements.choice.value;
  const original = el("examined").textContent;
  const reason = el("reason").value.trim();
  const draft = choice === "Überarbeiten" ? el("draft").value.trim() : "";
  if (!reason) el("reason").setCustomValidity("Bitte begründe dein Urteil.");
  if (choice === "Überarbeiten" && (!draft || draft === original))
    el("draft").setCustomValidity("Bitte formuliere den Satz neu.");
  if (!form.reportValidity()) return;
  try {
    const record = {id:crypto.randomUUID(),parent:selected,snapshot:current,chapter:current.chapter,note:current.note,sentence:index+1,original,choice,reason,draft,
      date:new Date().toISOString(),version:current.version,checks:current.checks.map(c=>[c.id,c.hash])};
    localStorage.setItem(key,JSON.stringify([...log(),record]));
    if (draft) selected = record.id;
    restore();
    historyView();
    el("alert").textContent = "";
  } catch {
    el("alert").textContent = "Speichern fehlgeschlagen. Prüfe den lokalen Browserspeicher.";
    el("alert").scrollIntoView();
  }
};
el("export").onclick = () => {
  if (dirty && !confirm("Nur gespeicherte Urteile exportieren? Die Eingabe bleibt offen.")) return;
  const a = document.createElement("a");
  a.href = URL.createObjectURL(new Blob([JSON.stringify({cases,decisions:log(),practice:attempts()},null,2)],{type:"application/json"}));
  a.download = "grounded-vault-review.json";
  a.click();
  setTimeout(()=>URL.revokeObjectURL(a.href),1000);
};
window.onbeforeunload = e => { if (dirty) { e.preventDefault(); e.returnValue = true; } };
window.onstorage = e => { if (current && e.key === key) historyView(); };
const ready = loadData("/cases").then(data=>{cases=data;showCase();el("case").disabled=false;el("export").disabled=false;return true;}).catch(()=>{
  el("alert").textContent = "Belegkette oder lokaler Verlauf nicht lesbar. Bitte prüfe Quelldateien und Browserspeicher.";return false;
});

"use strict";
const practiceKey = "grounded-vault.practice.v1";
const answer = el("answer");
let tasks, position = 0;
function attempts() {
  return JSON.parse(localStorage.getItem(practiceKey) ?? "[]");
}
function firstAnswers() {
  const saved = attempts();
  return tasks.map(t => saved.find(a => a.task.id === t.id && a.task.source === t.source && a.task.claim === t.claim));
}
function renderTask(i) {
  position = i;
  const task = tasks[i];
  const answers = firstAnswers();
  const prior = answers[i];
  dirty = false;
  answer.reset();
  el("explain").setCustomValidity("");
  el("progress").textContent = "Fall " + (i+1) + " von " + tasks.length;
  for (const field of ["source","claim"]) el(field).textContent = task[field];
  el("subject").textContent = task.title;
  el("options").disabled = !!prior;
  el("explain").readOnly = !!prior;
  el("compare").hidden = !!prior;
  el("back").disabled = !i;
  el("next").textContent = i === tasks.length-1 ? "Zur Auswertung" : "Weiter";
  const feedback = el("feedback");
  feedback.replaceChildren();
  if (prior) {
    answer.elements.rating.value = prior.choice;
    el("explain").value = prior.reason;
    add(feedback,"strong","Dein Urteil lautet „"+prior.choice+"“. Das Referenzurteil lautet „"+prior.task.expected+"“.");
    add(feedback,"p",prior.task.why);
  }
  const done = answers.filter(Boolean);
  const hits = done.filter(a => a.choice === a.task.expected);
  el("results").replaceChildren();
  add(el("results"),"p",hits.length+" von "+done.length+" abgegebenen Ersturteilen stimmen überein. Noch offen bleiben "+(tasks.length-done.length)+" Fälle.");
  answers.forEach((a,j)=>{
    const state = !a ? "Unbearbeitet" : a.choice === a.task.expected ? "Übereinstimmung" : "Abweichung";
    const b = add(el("results"),"button",(j+1)+". "+tasks[j].title+" / "+state);
    b.type = "button";
    b.onclick = () => navigate(j);
  });
}
function navigate(i) {
  if (!safeToLeave()) return;
  el("score").open = false;
  renderTask(i);
  el("subject").focus();
}
el("back").onclick = () => navigate(position-1);
el("next").onclick = () => {
  if (position < tasks.length-1) navigate(position+1);
  else {
    el("score").open = true;
    el("score").querySelector("summary").focus();
  }
};
answer.oninput = () => {
  dirty = true;
  el("explain").setCustomValidity("");
};
answer.onsubmit = event => {
  event.preventDefault();
  const reason = el("explain").value.trim();
  if (!reason) {
    el("explain").setCustomValidity("Bitte begründe dein Urteil.");
    answer.reportValidity();
    return;
  }
  try {
    if (firstAnswers()[position]) {
      el("feedback").textContent = "Inzwischen wurde ein Ersturteil gespeichert. Deine Eingabe ist noch sichtbar und wurde nicht gespeichert.";
      return;
    } else {
      const row = {task:tasks[position],choice:answer.elements.rating.value,reason,date:new Date().toISOString()};
      localStorage.setItem(practiceKey,JSON.stringify([...attempts(),row]));
    }
    renderTask(position);
  } catch {
    el("feedback").textContent = "Speichern fehlgeschlagen. Die Eingabe bleibt im Formular.";
  }
};
el("mode").onclick = () => {
  if (!safeToLeave()) return;
  const practice = el("practice").hidden;
  el("practice").hidden = !practice;
  el("workspace").hidden = el("case").hidden = practice;
  el("mode").textContent = practice ? "Textprüfung" : "Prüffälle";
  if (practice) {
    restore();
    navigate(position);
  } else {
    dirty = false;
    historyView();
    el("case").focus();
  }
};
Promise.all([ready,loadData("/tasks.json")]).then(([loaded,data])=>{
  tasks = data;
  firstAnswers();
  if (!loaded) {
    el("practice").hidden = false; el("case").hidden = true; el("mode").hidden = true;
    renderTask(0); el("export").disabled = false;
  } else el("mode").disabled = false;
}).catch(()=>{el("alert").textContent = "Die Prüffälle oder frühere Antworten konnten nicht geladen werden.";});

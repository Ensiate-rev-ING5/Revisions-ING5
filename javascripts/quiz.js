// Quiz interactifs : une question = un élément de liste numérotée dans <div class="quiz">,
// ses choix = une liste « - [ ] » / « - [x] » (la ou les bonnes réponses sont cochées [x]),
// l'explication = une citation « > » sous les choix. Le meilleur score est gardé dans le navigateur.
document$.subscribe(() => {
  const page = location.pathname.replace(/index\.html$/, "");
  document.querySelectorAll(".md-typeset .quiz").forEach((quiz, qi) => {
    if (quiz.dataset.pret) return;
    quiz.dataset.pret = "1";
    const key = "quiz:" + page + ":" + qi;
    const questions = [...quiz.querySelectorAll(":scope > ol > li")];
    let repondues = 0, bonnes = 0;

    const barre = document.createElement("div");
    barre.className = "quiz-barre";
    const score = document.createElement("span");
    const record = document.createElement("span");
    record.className = "quiz-record";
    const reset = document.createElement("button");
    reset.type = "button";
    reset.className = "quiz-reset";
    reset.textContent = "Recommencer";
    barre.append(score, record, reset);
    quiz.after(barre);

    const majScore = () => {
      score.textContent = "Score : " + bonnes + " / " + questions.length +
        (repondues < questions.length ? " (" + repondues + " répondue" + (repondues > 1 ? "s" : "") + ")" : "");
      let best = parseInt(localStorage.getItem(key) || "-1", 10);
      if (repondues === questions.length && bonnes > best) {
        best = bonnes;
        try { localStorage.setItem(key, String(best)); } catch (e) {}
      }
      record.textContent = best >= 0 ? "Meilleur score sur cet appareil : " + best + " / " + questions.length : "";
      barre.classList.toggle("quiz-fini", repondues === questions.length);
    };

    const etats = [];
    questions.forEach((q) => {
      const liste = q.querySelector(":scope > ul.task-list");
      if (!liste) return;
      const expl = q.querySelector(":scope > blockquote");
      if (expl) { expl.classList.add("quiz-explication"); expl.hidden = true; }
      const choix = [...liste.querySelectorAll(":scope > li")];
      const juste = choix.map((li) => { const c = li.querySelector("input[type=checkbox]"); return !!(c && c.checked); });
      const boutons = choix.map((li) => {
        const b = document.createElement("button");
        b.type = "button";
        b.className = "quiz-choix";
        li.querySelectorAll("label.task-list-control, input[type=checkbox], .task-list-indicator").forEach((x) => x.remove());
        while (li.firstChild) b.append(li.firstChild);
        li.append(b);
        li.classList.remove("task-list-item");
        return b;
      });
      liste.classList.remove("task-list");
      liste.classList.add("quiz-liste");
      q.classList.add("quiz-question");
      const etat = { fait: false };
      const reinit = () => {
        etat.fait = false;
        boutons.forEach((b) => { b.disabled = false; b.classList.remove("quiz-bon", "quiz-faux", "quiz-solution"); });
        if (expl) expl.hidden = true;
      };
      boutons.forEach((b, i) => b.addEventListener("click", () => {
        if (etat.fait) return;
        etat.fait = true;
        repondues++;
        if (juste[i]) bonnes++;
        boutons.forEach((x, j) => {
          x.disabled = true;
          if (juste[j]) x.classList.add(j === i ? "quiz-bon" : "quiz-solution");
          else if (j === i) x.classList.add("quiz-faux");
        });
        if (expl) expl.hidden = false;
        majScore();
      }));
      etats.push(reinit);
    });
    reset.addEventListener("click", () => {
      repondues = 0; bonnes = 0;
      etats.forEach((f) => f());
      majScore();
      quiz.scrollIntoView({ behavior: "smooth", block: "start" });
    });
    majScore();
  });

  document.querySelectorAll(".bouton-imprimer").forEach((b) => {
    if (b.dataset.pret) return;
    b.dataset.pret = "1";
    b.addEventListener("click", (ev) => { ev.preventDefault(); window.print(); });
  });
});

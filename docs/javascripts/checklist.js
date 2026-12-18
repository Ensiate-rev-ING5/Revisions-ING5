// Coches des check-lists gardées dans le navigateur (localStorage), sans compte.
document$.subscribe(() => {
  const page = location.pathname.replace(/index\.html$/, "");
  document.querySelectorAll(".md-typeset ul.task-list").forEach((list, i) => {
    if (list.parentElement.closest("ul.task-list") || list.closest(".quiz")) return;
    const boxes = [...list.querySelectorAll(":scope > li.task-list-item input[type=checkbox]")];
    if (!boxes.length) return;
    const key = "coches:" + page + ":" + i;
    let saved = [];
    try { saved = JSON.parse(localStorage.getItem(key) || "[]"); } catch (e) {}

    const bar = document.createElement("p");
    bar.className = "coches-barre";
    const count = document.createElement("span");
    const reset = document.createElement("button");
    reset.type = "button";
    reset.className = "coches-reset";
    reset.textContent = "Tout décocher";
    bar.append(count, reset);
    list.after(bar);

    const update = () => {
      const n = boxes.filter(b => b.checked).length;
      count.textContent = n + " / " + boxes.length + " coché" + (n > 1 ? "s" : "") + " · gardé sur cet appareil";
      bar.classList.toggle("coches-fini", n === boxes.length);
      try { localStorage.setItem(key, JSON.stringify(boxes.map(b => b.checked))); } catch (e) {}
    };
    boxes.forEach((b, j) => {
      b.disabled = false;
      b.checked = !!saved[j];
      b.addEventListener("change", update);
      // Un clic sur le texte de la ligne coche aussi la case.
      b.closest("li").addEventListener("click", (e) => {
        if (e.target.closest("label, a, button, input") || getSelection().toString()) return;
        b.checked = !b.checked;
        update();
      });
    });
    reset.addEventListener("click", () => { boxes.forEach(b => (b.checked = false)); update(); });
    update();
  });
});

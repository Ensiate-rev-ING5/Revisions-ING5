// Page « Toutes les fiches » : boutons tout déplier / tout replier,
// et ouverture directe d'une matière par l'adresse : fiches/?matiere=cogeneration
document$.subscribe(() => {
  const cat = document.getElementById("catalogue");
  if (!cat) return;
  const blocs = cat.querySelectorAll(".matiere-bloc");
  cat.querySelectorAll("[data-action]").forEach((b) =>
    b.addEventListener("click", () => {
      const ouvrir = b.dataset.action === "ouvrir";
      blocs.forEach((d) => (d.open = ouvrir && !d.classList.contains("vide")));
    })
  );
  const m = new URLSearchParams(location.search).get("matiere");
  const cible = m && cat.querySelector(`.matiere-bloc[data-matiere="${CSS.escape(m)}"]`);
  if (cible) {
    cible.open = true;
    cible.scrollIntoView({ block: "start" });
  }
});

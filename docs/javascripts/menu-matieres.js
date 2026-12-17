// Menu déroulant sous l'onglet « Matières » (écrans larges).
// Les données viennent du hook (hooks/catalogue.py) : rien à modifier ici
// quand on ajoute une matière.
document$.subscribe(() => {
  const source = document.getElementById("menu-matieres-donnees");
  if (!source) return;
  const d = JSON.parse(source.textContent);
  const onglet = [...document.querySelectorAll(".md-tabs__item")].find(
    (li) => li.textContent.trim() === "Matières"
  );
  if (!onglet) return;
  onglet.querySelector(".menu-matieres")?.remove();
  onglet.classList.add("onglet-matieres");

  const echap = (t) => String(t).replace(/[&<>"']/g, (c) => `&#${c.charCodeAt(0)};`);
  const etat = (n) => (n ? `${n} fiche${n > 1 ? "s" : ""}` : "Bientôt");
  const lien = (m) =>
    `<a class="menu-matieres__lien${m.actif ? " actif" : ""}${m.fiches ? "" : " vide"}" href="${echap(m.url)}">` +
    `<span class="menu-matieres__point"></span>` +
    `<span class="menu-matieres__nom">${echap(m.nom)}</span>` +
    `<span class="menu-matieres__etat">${etat(m.fiches)}</span></a>`;
  const panneau = document.createElement("div");
  panneau.className = "menu-matieres";
  panneau.innerHTML =
    `<div class="menu-matieres__grille">` +
    d.groupes
      .map(
        (g) =>
          `<div class="menu-matieres__groupe m-${echap(g.classe)}">` +
          `<span class="menu-matieres__titre">${echap(g.nom)}</span>` +
          g.matieres.map(lien).join("") +
          `</div>`
      )
      .join("") +
    `</div><div class="menu-matieres__pied">` +
    `<a href="${echap(d.toutes)}">Toutes les matières</a>` +
    `<a href="${echap(d.fiches)}">Toutes les fiches →</a></div>`;
  onglet.appendChild(panneau);

  // Au clavier : flèche bas depuis l'onglet ouvre le menu, Échap le ferme
  const lienOnglet = onglet.querySelector(".md-tabs__link");
  lienOnglet.setAttribute("aria-haspopup", "true");
  onglet.addEventListener("keydown", (e) => {
    if (e.key === "ArrowDown" && e.target === lienOnglet) {
      e.preventDefault();
      panneau.querySelector("a")?.focus();
    }
    if (e.key === "Escape") lienOnglet.focus();
  });
});

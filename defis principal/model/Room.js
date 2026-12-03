// MODÈLE : une salle = une année (2006 → 2046)
const Room = (() => {
  const FIRST = 2006, PRESENT = 2026; // jusqu'à 2026 : faits réels ; après : imaginé
  const all = ROOMS_RAW.map(([emoji, title, text], i) => ({
    year: FIRST + i, emoji, title, text, real: FIRST + i <= PRESENT
  }));
  return {
    FIRST, PRESENT,
    all: () => all,
    find: year => all[year - FIRST] || null,
    next: (year, n = 3) => all.slice(year - FIRST + 1, year - FIRST + 1 + n)
  };
})();
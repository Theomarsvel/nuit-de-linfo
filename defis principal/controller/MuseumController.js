// CONTRÔLEUR : récupère les données du modèle, choisit la vue, met à jour la page
const MuseumController = {
  show(html, title, current = null) {
    document.getElementById('main').innerHTML = html;
    document.getElementById('path').innerHTML = PathView.render(Room.all(), current);
    document.title = title + ' · Musée des Réussites 2006 → 2046';
    window.scrollTo(0, 0);
    const cur = document.querySelector('#path .cur');
    if (cur) cur.scrollIntoView({ inline: 'center', block: 'nearest' });
  },

  intro() {
    this.show(IntroView.render(Room.all().length), 'Bienvenue');
  },

  room(year) {
    const room = Room.find(Number(year));
    if (!room) return this.notFound();
    this.show(RoomView.render({
      room,
      prev: Room.find(room.year - 1),
      next: Room.find(room.year + 1),
      soon: Room.next(room.year),
      total: Room.all().length
    }), `${room.year} – ${room.title}`, room.year);
  },

  notFound() {
    this.show(NotFoundView.render(), 'Salle introuvable');
  }
};
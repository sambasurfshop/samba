# English page -> French page (SEO-friendly French addresses)
FR = {
 "index.html": "fr/index.html",
 "surf-packages.html": "fr/cours-de-surf-taghazout.html",
 "courses/open-group-session.html": "fr/cours/cours-de-surf-debutant.html",
 "courses/intermediate-surf-lessons.html": "fr/cours/cours-de-surf-intermediaire.html",
 "courses/private-surf-coaching.html": "fr/cours/cours-de-surf-prive.html",
 "courses/private-group-surf.html": "fr/cours/cours-de-surf-prive-groupe.html",
 "courses/surf-guiding.html": "fr/cours/surf-guiding.html",
 "activities.html": "fr/activites.html",
 "activities/sand-dunes.html": "fr/activites/sandboard-dunes-coucher-de-soleil.html",
 "activities/paradise-valley.html": "fr/activites/paradise-valley.html",
 "activities/surf-skate.html": "fr/activites/cours-surf-skate.html",
 "about.html": "fr/a-propos.html",
 "gallery.html": "fr/galerie-photos.html",
 "faq.html": "fr/faq.html",
 "contact.html": "fr/contact-reservation.html",
 "learn-to-surf-taghazout.html": "fr/apprendre-le-surf-taghazout.html",
 "privacy.html": "fr/confidentialite.html",
}
SITE = "https://sambasurfshop.com"
def public(path):
    """Public URL of a page path (index pages end with /)."""
    if path == "index.html": return SITE + "/"
    if path.endswith("/index.html"): return SITE + "/" + path[:-10]
    return SITE + "/" + path

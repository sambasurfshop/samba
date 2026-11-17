# Site build tools (not published — GitHub Pages skips folders starting with "_")

- `build.py` — generates the English pages
- `i18n.py` — generates the French pages in `/fr/` from the English ones, plus `sitemap.xml`
- `i18n_map.py` — English page → French page addresses
- `fr_dict.py` — every English text and its French translation
- `make_site.sh` — runs both steps

The build refuses to write the French site if any English text has no French translation,
so new or changed text must be added to `fr_dict.py` first.

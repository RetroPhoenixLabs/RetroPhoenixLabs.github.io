# RetroPhoenix Labs website

The studio site, https://retrophoenixlabs.ch, plus the privacy policies and support pages required by the App Store and Google Play. Only put here what can be public.

- `index.html`, `fr.html`, `es.html`, `de.html`, `sitemap.xml`: written by `python3 build/build.py`. Change the texts there and the styles in `build/site.css`, never in the pages.
- `assets/`: images, videos, script (animations only, the page works without it) and fonts (Jersey 15 and Barlow, SIL Open Font License). Browsers keep these files for a year, so give a changed file a new name.
- `privacy/`: short address, retrophoenixlabs.ch/privacy, that sends visitors to the privacy policy on GitHub Pages. It works even where `.htaccess` does not.
- `app-ads.txt`: lets AdMob check that the ads in our games are ours. It must stay at the root of the address given as developer website (marketing URL) in the stores.
- `.htaccess`: cache times and redirects from the first version's addresses, for the Apache server of retrophoenixlabs.ch.
- `phoenix-soccer-1990/`: privacy and support pages, served from https://retrophoenixlabs.github.io/phoenix-soccer-1990/. The game and the store pages link to them: never move them. Identical to `store/site/` in the game repository.

retrophoenixlabs.ch is updated by FTP with everything except `build/`, `phoenix-soccer-1990/` and this file. The host allows 10 MB in all. A push to `main` also publishes a copy on GitHub Pages.

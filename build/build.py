"""Writes index.html, fr.html, es.html, de.html and sitemap.xml. Run it from the repository: python3 build/build.py
Change a text here, in the four languages, never in the pages. The styles come from build/site.css."""
import json, re
from datetime import date
T={
'en':dict(logo='RetroPhoenix Labs logo: a phoenix made of pixels',title='RetroPhoenix Labs: indie studio making retro arcade games',name='English',desc='RetroPhoenix Labs is a small independent game studio. First game: Phoenix Soccer 1990, a retro arcade soccer game, coming soon to iPhone, iPad and Android.',
 nav=('Game','Studio','Contact'),nl='Main',ll='Language',h1='Retro at heart. Made with passion.',
 intro='RetroPhoenix Labs is a small independent game studio. We make the kind of games we grew up with: chunky pixels, simple controls and a little bit of madness.',
 btn='See our first game',alt='Phoenix Soccer 1990: a player in a cape strikes a flaming ball with a bicycle kick in front of a packed stadium',
 soon='Coming soon to iPhone, iPad and Android',
 g1='A top-down arcade soccer game with two buttons and shots that ignore the laws of physics. Play a quick match, or take your team all the way to the final.',
 g2='18 teams, each with its own special shot. Cameroon unleashes a roaring lion, Italy fires a tomato that splatters defenders. No in-app purchases, no account, and it works offline.',
 shots=('Fill your gauge for a special shot','Go for the bicycle kick','Win the final and lift the cup'),
 sup='Phoenix Soccer 1990 support',priv='Privacy policy',sh='The studio',s1='We started in 2026. Phoenix Soccer 1990 is our Work No. 1, inspired by the retro games we loved in the 90s.',
 ch='Get in touch',c1='A question, a bug, an idea? We would love to hear from you.',top='Back to top'),
'fr':dict(logo='Logo de RetroPhoenix Labs : un phénix en pixels',title='RetroPhoenix Labs : studio indépendant de jeux d’arcade rétro',name='Français',desc='RetroPhoenix Labs est un petit studio de jeux indépendant. Premier jeu : Phoenix Soccer 1990, un jeu de foot arcade rétro, bientôt sur iPhone, iPad et Android.',
 nav=('Le jeu','Le studio','Contact'),nl='Principale',ll='Langue',h1="Rétro dans l'âme. Fait avec passion.",
 intro='RetroPhoenix Labs est un petit studio de jeux indépendant. On fait les jeux avec lesquels on a grandi : de gros pixels, des commandes simples et un brin de folie.',
 btn='Voir notre premier jeu',alt='Phoenix Soccer 1990 : un joueur avec une cape frappe un ballon en feu d’une bicyclette devant un stade plein',
 soon='Bientôt sur iPhone, iPad et Android',
 g1='Un jeu de foot arcade vu de dessus, avec deux boutons et des tirs qui ne respectent pas la physique. Joue un match rapide, ou emmène ton équipe jusqu’en finale.',
 g2='18 équipes, chacune avec son tir spécial. Le Cameroun fait rugir un lion, l’Italie lance une tomate qui s’écrase sur les défenseurs. Sans achats intégrés, sans compte et jouable sans connexion.',
 shots=('Remplis ta jauge pour un tir spécial','Tente la bicyclette','Gagne la finale et soulève la coupe'),
 sup='Aide sur Phoenix Soccer 1990',priv='Politique de confidentialité',sh='Le studio',s1='Le studio est né en 2026. Phoenix Soccer 1990 est notre œuvre n° 1, inspirée des jeux rétro qu’on adorait dans les années 90.',
 ch='Nous écrire',c1='Une question, un bug, une idée ? Ton message nous fera plaisir.',top='Haut de page'),
'es':dict(logo='Logotipo de RetroPhoenix Labs: un fénix de píxeles',title='RetroPhoenix Labs: estudio independiente de juegos arcade retro',name='Español',desc='RetroPhoenix Labs es un pequeño estudio de juegos independiente. Primer juego: Phoenix Soccer 1990, un juego de fútbol arcade retro, próximamente en iPhone, iPad y Android.',
 nav=('El juego','El estudio','Contacto'),nl='Principal',ll='Idioma',h1='Retro de corazón. Hecho con pasión.',
 intro='RetroPhoenix Labs es un pequeño estudio de juegos independiente. Hacemos los juegos con los que crecimos: píxeles gordos, controles sencillos y una pizca de locura.',
 btn='Ver nuestro primer juego',alt='Phoenix Soccer 1990: un jugador con capa remata de chilena un balón en llamas ante un estadio lleno',
 soon='Próximamente en iPhone, iPad y Android',
 g1='Un juego de fútbol arcade visto desde arriba, con dos botones y tiros que no respetan la física. Juega un partido rápido o lleva a tu equipo hasta la final.',
 g2='18 equipos, cada uno con su tiro especial. Camerún suelta un león que ruge, Italia lanza un tomate que salpica a los defensas. Sin compras integradas, sin cuenta y sin conexión.',
 shots=('Llena la barra para un tiro especial','Prueba la chilena','Gana la final y levanta la copa'),
 sup='Ayuda de Phoenix Soccer 1990',priv='Política de privacidad',sh='El estudio',s1='Empezamos en 2026. Phoenix Soccer 1990 es nuestra obra n.º 1, inspirada en los juegos retro que nos encantaban en los 90.',
 ch='Escríbenos',c1='¿Una pregunta, un error, una idea? Nos encantará leerte.',top='Volver arriba'),
'de':dict(logo='Logo von RetroPhoenix Labs: ein Phönix aus Pixeln',title='RetroPhoenix Labs: Indie-Studio für Retro-Arcade-Spiele',name='Deutsch',desc='RetroPhoenix Labs ist ein kleines unabhängiges Spielestudio. Erstes Spiel: Phoenix Soccer 1990, ein Retro-Arcade-Fußballspiel, bald für iPhone, iPad und Android.',
 nav=('Das Spiel','Das Studio','Kontakt'),nl='Hauptmenü',ll='Sprache',h1='Im Herzen retro. Mit Leidenschaft gemacht.',
 intro='RetroPhoenix Labs ist ein kleines unabhängiges Spielestudio. Wir machen Spiele, wie wir sie von früher kennen: dicke Pixel, einfache Steuerung und eine Prise Wahnsinn.',
 btn='Unser erstes Spiel ansehen',alt='Phoenix Soccer 1990: Ein Spieler mit Umhang trifft einen brennenden Ball per Fallrückzieher vor vollem Stadion',
 soon='Bald für iPhone, iPad und Android',
 g1='Ein Arcade-Fußballspiel in der Draufsicht, mit zwei Knöpfen und Schüssen, die sich nicht um Physik scheren. Spiele ein schnelles Spiel oder führe dein Team bis ins Finale.',
 g2='18 Teams, jedes mit eigenem Spezialschuss. Kamerun lässt einen Löwen brüllen, Italien schießt eine Tomate, die auf den Verteidigern zerplatzt. Ohne In-App-Käufe, ohne Konto und ohne Internet spielbar.',
 shots=('Fülle die Leiste für einen Spezialschuss','Setze zum Fallrückzieher an','Gewinne das Finale und hol den Pokal'),
 sup='Hilfe zu Phoenix Soccer 1990',priv='Datenschutzerklärung',sh='Das Studio',s1='Uns gibt es seit 2026. Phoenix Soccer 1990 ist unser Werk Nr. 1, inspiriert von den Retro-Spielen, die wir in den 90ern geliebt haben.',
 ch='Schreib uns',c1='Eine Frage, ein Fehler, eine Idee? Wir freuen uns auf deine Nachricht.',top='Nach oben'),
}

D = 'https://retrophoenixlabs.ch/'
# The privacy and support pages live on github.io: the game and the stores link to them there
P = 'https://retrophoenixlabs.github.io/phoenix-soccer-1990/'
page = lambda l: 'index.html' if l == 'en' else l + '.html'
url = lambda l: D if l == 'en' else D + page(l)
css = re.sub(r'\s*\n\s*', '', re.sub(r'/\*.*?\*/', '', open('build/site.css').read(), flags=re.S))

for L, t in T.items():
  g = P + ('' if L == 'en' else L + '/')
  n = t['nav']
  alts = '\n'.join(f'<link rel="alternate" hreflang="{l}" href="{url(l)}">' for l in T) + f'\n<link rel="alternate" hreflang="x-default" href="{D}">'
  langs = ''.join(f'<a href="{"./" if l == "en" else page(l)}" lang="{l}" hreflang="{l}"' + (' aria-current="page"' if l == L else '') + f'>{T[l]["name"]}</a>' for l in T)
  shots = '\n'.join(f'<li><video src="assets/{f}.mp4" poster="assets/{f}.webp" width="960" height="464" muted loop playsinline preload="none" tabindex="0" aria-label="Phoenix Soccer 1990: {c}"></video>{c}</li>' for f, c in zip(('special-shot', 'bicycle-kick', 'cup'), t['shots']))
  data = {'@context': 'https://schema.org', '@graph': [
    {'@type': 'Organization', '@id': D + '#studio', 'name': 'RetroPhoenix Labs', 'url': D, 'logo': D + 'assets/icon-192.png', 'email': 'info@retrophoenixlabs.ch', 'foundingDate': '2026'},
    {'@type': 'WebSite', 'name': 'RetroPhoenix Labs', 'url': D, 'inLanguage': list(T), 'publisher': {'@id': D + '#studio'}},
    {'@type': 'VideoGame', 'name': 'Phoenix Soccer 1990', 'description': t['g1'], 'image': D + 'assets/share.jpg', 'genre': ['Arcade', 'Sports'], 'gamePlatform': ['iOS', 'Android'], 'inLanguage': list(T), 'author': {'@id': D + '#studio'}}]}
  h = f'''<!DOCTYPE html>
<html lang="{L}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{t['title']}</title>
<meta name="description" content="{t['desc']}">
<meta name="theme-color" content="#ffeedd">
<link rel="canonical" href="{url(L)}">
{alts}
<link rel="icon" href="favicon.ico" sizes="48x48">
<link rel="icon" href="assets/icon-192.png" type="image/png" sizes="192x192">
<link rel="apple-touch-icon" href="assets/apple-touch-icon.png">
<link rel="preload" href="assets/jersey-15.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="assets/barlow-500.woff2" as="font" type="font/woff2" crossorigin>
<style>{css}</style>
<meta property="og:type" content="website">
<meta property="og:site_name" content="RetroPhoenix Labs">
<meta property="og:title" content="{t['title']}">
<meta property="og:description" content="{t['desc']}">
<meta property="og:url" content="{url(L)}">
<meta property="og:image" content="{D}assets/share.jpg">
<meta name="twitter:card" content="summary_large_image">
<script type="application/ld+json">{json.dumps(data, ensure_ascii=False)}</script>
<script src="assets/site.js?v=2" defer></script>
</head>
<body id="top">
<header><div class="in">
<a class="brand" href="#top">RetroPhoenix Labs</a>
<nav aria-label="{t['nl']}"><a href="#game">{n[0]}</a><a href="#studio">{n[1]}</a><a href="#contact">{n[2]}</a></nav>
</div></header>
<main>
<section class="hero"><div class="in">
<div>
<h1>{t['h1']}</h1>
<p>{t['intro']}</p>
<a class="btn" href="#game">{t['btn']}</a>
</div>
<div class="phoenix"><img src="assets/logo-400.webp" srcset="assets/logo-400.webp 400w, assets/logo-800.webp 800w" sizes="(max-width:760px) 54vw, 400px" width="400" height="386" alt="{t['logo']}" fetchpriority="high"><canvas aria-hidden="true"></canvas></div>
</div>
<div class="grass" aria-hidden="true"><i><b></b></i></div>
</section>
<div class="art">
<picture>
<source media="(max-width:760px)" srcset="assets/cover-square-480.webp 480w, assets/cover-square-760.webp 760w, assets/cover-square-1100.webp 1100w" sizes="100vw" width="760" height="758">
<img src="assets/cover-wide-1400.webp" srcset="assets/cover-wide-1000.webp 1000w, assets/cover-wide-1400.webp 1400w, assets/cover-wide-1920.webp 1920w" sizes="100vw" width="1920" height="823" alt="{t['alt']}" fetchpriority="high">
</picture>
<canvas class="sparks" data-wide="61.8 21.1 1.7" data-square="84.4 37.8 5" aria-hidden="true"></canvas>
</div>
<section class="game" id="game"><div class="in">
<div class="two">
<div>
<h2>Phoenix Soccer 1990</h2>
<p class="soon">{t['soon']}</p>
</div>
<div>
<p>{t['g1']}</p>
<p>{t['g2']}</p>
</div>
</div>
<ul class="shots">
{shots}
</ul>
<nav aria-label="Phoenix Soccer 1990"><a href="{g}support.html">{t['sup']}</a><a href="{g}privacy.html">{t['priv']}</a></nav>
</div></section>
<section class="studio"><div class="in two">
<div id="studio">
<h2>{t['sh']}</h2>
<p>{t['s1']}</p>
</div>
<div id="contact">
<h2>{t['ch']}</h2>
<p>{t['c1']}</p>
<a class="mail" href="mailto:info@retrophoenixlabs.ch">info@retrophoenixlabs.ch</a>
</div>
</div></section>
</main>
<footer><div class="in">
<span>© 2026 RetroPhoenix Labs</span>
<nav aria-label="{t['ll']}">{langs}</nav>
<a class="top" href="#top">{t['top']}</a>
</div></footer>
</body>
</html>
'''
  open(page(L), 'w').write(h)

links = ''.join(f'<xhtml:link rel="alternate" hreflang="{l}" href="{url(l)}"/>' for l in T) + f'<xhtml:link rel="alternate" hreflang="x-default" href="{D}"/>'
open('sitemap.xml', 'w').write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">\n'
  + ''.join(f'<url><loc>{url(l)}</loc><lastmod>{date.today()}</lastmod>{links}</url>\n' for l in T) + '</urlset>\n')

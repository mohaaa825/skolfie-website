# Skolfie website

Static site for schools and investors, published to GitHub Pages by
`.github/workflows/pages.yml` on every push to `main` that touches `website/`
(one-time setup: repo Settings → Pages → Source: GitHub Actions).
Live at https://skolfie.com/ (custom domain in the same settings); skolfie.se
redirects there through the `skolfie-se-redirect` repo.
This README is not published. Swedish pages are in `sv/`; `sitemap.xml`,
`robots.txt` and `404.html` ship with the pages.

## Canonical URLs

Search engines should index one URL per page:

| Page | Canonical URL |
|---|---|
| English home | `https://skolfie.com/` |
| Swedish home | `https://skolfie.com/sv/` |
| Inner pages | `https://skolfie.com/<page>.html` and `https://skolfie.com/sv/<page>.html` |

Internal links, `rel=canonical`, `hreflang`, Open Graph `og:url` and
`sitemap.xml` all use those addresses. `robots.txt` allows crawling and
points at the sitemap.

## Pages

| File | Page |
|---|---|
| `index.html` | Home: hero, example texts, how it works, principles, for schools, FAQ |
| `how-it-works.html` | The readers, result states, length and language, limits, use it well |
| `schools.html` | For schools: what you get, how to start, student data, FAQ |
| `privacy.html` | Privacy: how student texts are handled, rights, this website |
| `contact.html` | Contact form (builds an email; nothing is posted to a server) |

The header and footer are repeated in every page; change them in all five.

## Security

GitHub Pages can't send security headers, so every page carries the same
`Content-Security-Policy` meta tag, right after the charset: only our own files
may load, and scripts can't open connections. A new page needs the same two
lines (the tests check this). Inline `<script>` code and `onclick=` attributes
are blocked. `.well-known/security.txt` tells researchers where to report a
problem; renew its `Expires` date once a year.

Each page also lists a SHA-384 hash of its stylesheet and scripts, and the
browser refuses a file that does not match. After changing `styles.css`,
`main.js` or `config.js`, run `python tools/integrity.py`. It updates the hash
and the `?v=` address together, and the tests fail if a page is out of date.
Hashes of this size also hold up against quantum computers.

Limits: GitHub Pages controls the connection (TLS) and the headers. This repo
cannot turn on post-quantum TLS or set HSTS. The hashes do not help if someone
can change the pages themselves. Workflow actions are pinned to a commit.

## Settings

`config.js` holds `contactEmail` (info@skolfie.se) and `appUrl` (empty).
The address is also written into the footer, contact and privacy pages by the generator.
Only set `appUrl` to a checker that is safe for real student texts.

## Brand

From the brand book (round 4): Playfair Display for headlines and the
wordmark, Inter Tight for text, white/ink with one yellow (#FFD50B) used only
for highlights and the main control. Results are shown in four states, in
ink, never as a percentage. Fonts are self-hosted under the SIL Open Font
License (`assets/fonts/`).

`assets/logo.svg` is the outlined Playfair wordmark (blue i dot and f drop).
The short logo is the wordmark's S turned 90° clockwise: `assets/icon.svg`
(tab icon, white in dark mode), `favicon.ico`, `assets/apple-touch-icon.png`
and `assets/mark.svg` (square, ink). Pages link our own files with
`?v=<hash>` so browsers pick up a changed file at once.

Film clips are in `assets/video/` (WebM first, MP4 fallback, each under 1 MB);
`assets/photos/` holds their first frames as posters (under 400 KB). Clips play
only while on screen, and never with reduced motion.

## Claims

The only numbers on the site are the measured ones (99.9% caught, 13 in
10,000 wrongly flagged). No customer logos, quotes or testimonials.

# Elikianet website (elikias.com)

A standalone static website. It does not use Base44 and does not touch the app.

- `dist/` is the finished website. Upload this folder as-is to any static host.
- `content.py` holds every word on the site, in English and French.
- `build.py` turns the words and `src/assets/` into `dist/`. Run `pip install qrcode` once, then `python3 build.py`.
- Addresses: the site lives at `https://elikias.com` and every "Open Elikianet" button and the QR code go to the app at `https://elikianet.com`. Both are set at the top of `build.py`.

## Deploy on Cloudflare Pages (free)

1. Create a Cloudflare account and add the domain elikias.com (Cloudflare shows which two nameservers to set at your domain registrar).
2. Workers & Pages → Create → Pages → Upload assets → name it `elikias` → drag in the `dist` folder (or the zip `elikias-website-dist.zip`) → Deploy.
3. In the project: Custom domains → add `elikias.com` and `www.elikias.com`.

Netlify works the same way: drag `dist` onto app.netlify.com/drop, then add the domain.

## Get found on Google

1. Open search.google.com/search-console → Add property → Domain → `elikias.com`.
2. Google gives you a TXT record. Add it in Cloudflare DNS, then press Verify.
3. Sitemaps → submit `https://elikias.com/sitemap.xml`.
4. URL inspection → paste `https://elikias.com/` → Request indexing. Do the same for `/fr/`.
5. Optional: create a free Google Business Profile for Elikianet so the name shows with logo and contact details.

The pages already carry a title, description, Open Graph and Twitter previews, structured data
(Organization, founder, team, countries, contact), English/French alternates, `robots.txt` and `sitemap.xml`.

## Social links and Instagram feed

- The "Follow us" row and the Instagram block are hidden for now (owner decision, 29 Nov 2026). Paste a LinkedIn or Instagram link into `SOCIAL` in `build.py` and rebuild: "Follow us" then appears with only the accounts that exist, and Google gets them as `sameAs` profiles.
- To show the Instagram feed block, set `SHOW_INSTAGRAM_FEED = True` in `build.py`.
- Instagram feed: once the account exists, the simplest route is a free widget service (for example Behold or LightWidget) that gives a small script to paste where the `INSTAGRAM FEED` comment is in `build.py`.

## Screenshots

All screenshots are real Elikianet screens: the sign-in screen from the owner's recording of 19 Nov 2026, the pharmacy snapshot from a test render of PharmacySpace (demo figures, labelled as such),
and the Elikianet and Name It! Pages from the owner's screenshots of 29 Nov 2026. Other members' names and photos and the owner's personal profile are blurred, and admin-only buttons are removed.
The Name It! video (`name-it-demo.mp4`, 39 s, 1280x720, 1.8 MB) is the owner's corrected pharmacology + anatomy demo of 3 Dec 2026 (second version), shrunk from 1920x1080 / 5.5 MB. Its first 1.3 seconds show the Elikianet feed: every person's photo and name there (the owner's profile card, Eunice, the race standings) is blurred. It plays by itself when a visitor scrolls to it, with sound when the browser allows it, otherwise muted with a 'Tap for sound' button (not on Save-Data connections). The poster frame is `name-it-poster.webp` (the Name It! home screen). The French page uses the same video (owner, 3 Dec 2026: no French version yet). To give a language its own video, add `name-it-demo-<code>.mp4` and `name-it-poster-<code>.webp`. Each video's width and height are in `VIDEO_SIZE` in `build.py`.
The two Page links are `PAGE_ELIKIANET` and `PAGE_NAMEIT` at the top of `build.py`.
Swap any of them by replacing the file in `src/assets/` with the same name and rebuilding.

Team photos: `team-grady.webp` and `team-eunice.webp` (square crops of the official 2026 headshots).

## Languages
The site is published in English and French only (`SITE_LANGS` in build.py). Machine translations for 16 more
app languages are started in `i18n/<code>.json` but switched off (owner, Nov 29: add other languages later, after review).
To publish one, add its code to `SITE_LANGS`; the picker, `/<code>/` page, hreflang and sitemap follow automatically.
Sign-in screenshot per language: drop `src/assets/shot-welcome-<code>.webp` (1535x814); otherwise the English one is used.

## EliSA section

The EliSA (Elikianet Student Ambassador) section sits after EcoPharm (`#elisa`). Its words are the `elisa_*` keys in `content.py`, summarised from the draft EliSA statutes (Dec 2026). The T-shirt artwork is the owner's mockup: `elisa-shirts.webp` (English) and `elisa-shirts-fr.webp` (French), each with a 900px copy for phones; the round logo `elisa-logo-160.webp` is cut from the same artwork.

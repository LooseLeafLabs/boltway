# Boltway website

A static site for Boltway: plain HTML and one CSS file, no JavaScript, no external fonts or CDNs, no trackers.

```
index.html            Home page
press/index.html      Press kit
privacy.html          Privacy policy (still marked DRAFT)
404.html              Page shown by GitHub Pages for missing URLs
favicon.ico
assets/               style.css, fonts (OFL), web-sized images
press/                Full-size downloads, thumbs/, boltway-press-kit.zip
build_press_zip.py    Rebuilds press/boltway-press-kit.zip
```

To preview locally, open `index.html` in a browser, or run `python3 -m http.server` in this folder and visit http://localhost:8000.

## Publish on GitHub Pages

**Option A: its own repository (simplest)**

1. Create a new public repository on GitHub, for example `boltway-site`.
2. Put the contents of this folder at the root of the repository (so `index.html` is at the top level) and push to the `main` branch.
3. In the repository, go to **Settings > Pages**. Under "Build and deployment", set Source to **Deploy from a branch**, Branch to **main**, folder **/ (root)**, and save.
4. After a minute the site is live at `https://looseleaflabs.github.io/boltway/`.

If you name the repository `<user>.github.io`, it is served at `https://<user>.github.io/` instead.

**Option B: a /docs folder in an existing repository**

1. Copy the contents of this folder into a `docs/` folder in that repository and push.
2. In **Settings > Pages**, choose **Deploy from a branch**, your branch, and folder **/docs**.

The repository needs to be public on a free GitHub plan.

**404 page:** `404.html` uses `<base href="/">` so its links work at any depth. That is right for a custom domain or a `<user>.github.io` repository. For a project site at `https://<user>.github.io/<repo>/`, change it to `<base href="/<repo>/">`.

GitHub Pages already serves over HTTPS. A `.nojekyll` file is not needed, since there are no files or folders starting with an underscore.

## Custom domain

1. In **Settings > Pages > Custom domain**, enter your domain (for example `boltway.example` or `www.boltway.example`) and save. GitHub adds a `CNAME` file to the repository (for Option B, inside `docs/`).
2. At your domain registrar, add DNS records:
   - For `www` (or another subdomain): a **CNAME** record pointing to `<user>.github.io`.
   - For the bare domain: **A** records to `185.199.108.153`, `185.199.109.153`, `185.199.110.153`, `185.199.111.153` (and optionally AAAA records `2606:50c0:8000::153`, `2606:50c0:8001::153`, `2606:50c0:8002::153`, `2606:50c0:8003::153`). Check GitHub's "Managing a custom domain" docs for the current values.
3. Wait for DNS to update, then tick **Enforce HTTPS**.
4. It is a good idea to verify the domain under your GitHub account settings (**Settings > Pages > Verified domains**) so nobody else can claim it.

## Placeholders to fill

Search for `<` placeholders and `TODO` comments. By file:

**index.html**
- `<store link>`: Google Play button `href`. When the store page is live, also remove `aria-disabled="true"` and change "Coming soon to" to "Get it on" (or "Pre-register on").
- `<newsletter form action URL>`: sign-up form `action`. Paste the form endpoint from your newsletter provider, and match the email field name and any hidden fields from their embed code.
- `<contact email>`: footer contact (make it a `mailto:` link).
- `<X handle>`, `<Bluesky handle>`, `<TikTok handle>`, `<YouTube handle>`: footer social links.
- Head: once the site address is known, make `og:image` / `twitter:image` absolute (`https://<website>/assets/social-card.png`) and add `<link rel="canonical">` and `og:url`. Some sites ignore relative image URLs in link previews.

**press/index.html**
- Fact sheet: `<city, country>`, `<launch date>`, `<website>`, `<store link>`, `<press email>`, `<X / Bluesky / TikTok / YouTube handles>`.
- About Loose Leaf Labs: `<city, country>` and the studio bio placeholder.
- Trailer: `<trailer link>` and `<clips link>` (or delete the clips sentence).
- Press contact: `<press email>`, `<website>`, social handles.
- Footer: same as index.html. Head: absolute `og:image`.

**privacy.html**
- `<effective date>`, `<privacy email>`, `<website>`, `<postal address, if required in your region>`.
- The yellow DRAFT box: remove it only once the policy is final and checked. The privacy policy URL is also needed in Play Console.

**404.html**
- `<base href="/">`: see the 404 note above.

**Media still to add (file names are already referenced):**
- `assets/screenshot-1.png` .. `assets/screenshot-8.png` (1080x1920, portrait, captioned)
- `assets/gameplay.gif` (540x960, portrait)
- `assets/trailer.mp4` (1920x1080) and `assets/trailer-poster.jpg`

Keep large files reasonable for the web: GitHub Pages has a 1 GB site limit and files over 100 MB are refused by GitHub. A GIF over a few MB is slow on phones; consider a short MP4 instead later.

## Rebuild the press kit zip

After adding the screenshots, or after editing `../text/press-fact-sheet.md`, run:

```
python3 build_press_zip.py
```

It uses only the Python standard library. It refreshes `press/boltway-fact-sheet.md` from `../text/press-fact-sheet.md` when that file exists (otherwise it uses the copy already in `press/`), then writes `press/boltway-press-kit.zip` with the logos, icons, feature graphic, palette, Nutty poses and sheets, the fact sheet (.md and .txt), a README, and any screenshots found in `assets/`. It prints which screenshots are still missing. The trailer is left out of the zip on purpose to keep it small.

Fill in the placeholders in the fact sheet before sending the zip to press.

## Credits

Fonts: Lilita One and Chakra Petch, under the SIL Open Font License (licence texts in `assets/fonts/`).

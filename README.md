# Loop Coffee

One-page website for Loop Coffee: menu, iced matcha spotlight, partnership and contact.

- `index.html` is the built page (fonts in `fonts/`). It is a static site with no build step needed to host it.
- `src/template.html` is the source. Photos are written as `<img u="PHOTO_ID">` and expanded into responsive Unsplash `srcset`s by:

```
python src/build.py src/template.html index.html
```

Photography: free-licensed images from [Unsplash](https://unsplash.com/license), illustrative only.
Open items to confirm with Loop are listed in the comment at the top of `index.html`.

## Deploy

Live at https://loop.britsyncuk.workers.dev (Cloudflare Workers static assets, config in `wrangler.jsonc`).

```
rm -rf dist && mkdir dist && cp -r index.html fonts dist/
npx wrangler deploy
```

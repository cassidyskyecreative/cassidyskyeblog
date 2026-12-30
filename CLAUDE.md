# Editing this site
- Every push to `main` publishes the live site and costs 15 Netlify credits (1,000 a month on the Personal plan). Save changes up as local commits or on the `draft` branch, and push to `main` once, only when Cassidy says to publish.
- Check changes locally before pushing, so a fix doesn't need a second publish.
- New or replaced photo: save it as `img/<name>.jpg`, run `python3 tools/webp.py <name>`, and for a replacement bump it in `pv` in index.html.

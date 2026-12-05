# madeprecise.com: launch site

Two static pages, no build step: `index.html` (Home) and `about/index.html` (About).
Logo and icons come from `../brand/`.

## Deploy to Namecheap hosting (cPanel)

Upload **the contents** of this folder (not the folder itself) into `public_html/`,
including the hidden `.htaccess` file (it forces HTTPS). Leave out this README.

## Preview locally

```bash
cd site && python3 -m http.server 8000
```
Then open http://localhost:8000

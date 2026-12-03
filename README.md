# Vertex Freight WordPress theme

The custom theme for https://vertexfreight.com.au (Vertex Freight Pty Ltd).

## How it deploys
WordPress.com GitHub Deployments copies this repository into
`/wp-content/themes/vertex-freight` on every push to `main`.
Files listed in `.deployignore` (this README, `_source/`) stay in GitHub only.

## Layout
- `style.css`, `functions.php`, `header.php`, `footer.php`, `page.php`, `index.php`, `404.php`: the theme
- `inc/content/*.html`: the content of each page, loaded when the theme sets the site up
- `inc/pages.json`: page titles, SEO titles, descriptions and structured data
- `assets/`: logo, icons, social image and the site script
- `_source/`: the Python build scripts that generate the theme (not deployed)

## Changing page content
Pages already on the site are edited in WordPress (or through the WordPress connector).
Files in `inc/content/` only apply when setup runs (first install, or
Appearance > Vertex Freight setup with "replace existing pages" ticked).

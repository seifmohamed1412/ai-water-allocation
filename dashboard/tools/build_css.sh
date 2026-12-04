#!/bin/sh
# Rebuild public/static/app.css after changing the templates (needs Node.js).
cd "$(dirname "$0")/.." && npx --yes tailwindcss@3.4.17 -c tools/tailwind.config.js -i tools/input.css -o public/static/app.css --minify

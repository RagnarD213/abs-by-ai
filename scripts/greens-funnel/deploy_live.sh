#!/bin/zsh
# Pushes ONLY the All American Greens (aag*) funnel files to the live shop theme, from the M2 (where Shopify CLI is signed in).
# Run after `python3 scripts/greens-funnel/build_live.py`. Never touches or pushes gat* or any other theme files.
set -e
T="$HOME/Projects/Claude/Projects/SixPackAbs Shop Theme"
R='Projects/Claude/Projects/SixPackAbs\ Shop\ Theme'
cd "$T"
rsync -a --delete --include='aag*' --exclude='*' assets/ m2:"$R/assets/"
rsync -a --include='aag.liquid' --exclude='*' layout/ m2:"$R/layout/"
rsync -a --delete --include='page.aag-*.liquid' --exclude='*' templates/ m2:"$R/templates/"
rsync -a --delete --include='aag-info-*.liquid' --exclude='*' snippets/ m2:"$R/snippets/"
ssh -o ConnectTimeout=10 m2 'export PATH=/usr/local/bin:/opt/homebrew/bin:$HOME/.npm-global/bin:$PATH; cd ~/Projects/Claude/Projects/"SixPackAbs Shop Theme" && shopify theme push --store 1yar3v-ie.myshopify.com --theme 196663869762 --allow-live --nodelete --no-color --only "layout/aag.liquid" --only "templates/page.aag-*.liquid" --only "snippets/aag-info-*.liquid" --only "assets/aag*" 2>&1'

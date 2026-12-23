#!/bin/bash
# rebuild the patch and send only the changed files to the UNPUBLISHED preview theme (never the live one)
set -e
cd "$(dirname "$0")"; T=197756453186
python3 build.py >/dev/null; node --check theme-new/assets/gat.js; node --check theme-new/assets/aag.js
rsync -a theme-new/ m2:funnelfix_20261223/new/
ssh -o BatchMode=yes m2 bash -s <<R
export PATH=/usr/local/bin:/opt/homebrew/bin:\$HOME/.npm-global/bin:\$HOME/.local/node/bin:\$PATH
cd ~/funnelfix_20261223 && rsync -a new/ preview/ && cd preview
O=\$(cd ../new && find . -type f | sed 's|^\./|--only |' | tr '\n' ' ')
perl -e 'alarm 90; exec @ARGV' shopify theme push --store 1yar3v-ie.myshopify.com --theme $T --nodelete \$O --path . --no-color --json </dev/null 2>&1 | tail -c 420
R

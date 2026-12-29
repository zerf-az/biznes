#!/bin/bash
set -euo pipefail
cd "$1"
sha=$(git rev-parse HEAD)
actual=$(gh api repos/zerf-az/biznes/pages/builds/latest --jq '[.status,.commit]|join(" ")')
echo "$actual / git $sha"
test "$actual" = "built $sha"
for file in index.html ru/index.html en/index.html numune/buket/index.html numune/ad-gunu/index.html reveal/*; do
 path=${file%index.html}
 if grep -qF "scene.js?v=3" numune/buket/index.html && [[ "$file" =~ ^reveal/scene.(js|css)$ ]]; then path="$path?v=3"; fi
 if curl --max-time 18 -fsSL "https://zerf.store/$path" | cmp -s "$file" -; then echo "OK $path"; else echo "DIFF $path"; fi
done

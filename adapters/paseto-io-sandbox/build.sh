commit=909b5fee3db5aaad854cadcb991d0247bd41e814
rm -rf "$OUT/source"
git init -q "$OUT/source"
git -C "$OUT/source" fetch -q --depth 1 https://github.com/paragonie/paseto-io $commit
git -C "$OUT/source" checkout -q FETCH_HEAD
npm ci --ignore-scripts --no-audit --no-fund --prefix "$OUT/source/sandbox"
git -C "$OUT/source" rev-parse --short HEAD > "$OUT/VERSION"

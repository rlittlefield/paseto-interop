# Sourced by the Node.js adapters: installs exactly what package-lock.json says.
# node_build <the library's name on npm> [npm ci options]
node_build() {
  local package=$1; shift
  cp package.json package-lock.json adapter.mjs ../_shared/node/harness.mjs "$OUT/"
  (cd "$OUT" && npm ci --no-audit --no-fund --omit=dev "$@")
  node -p 'JSON.parse(fs.readFileSync(process.argv[1])).version' "$OUT/node_modules/$package/package.json" > "$OUT/VERSION"
}

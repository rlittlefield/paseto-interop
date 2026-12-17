for version in v1 v2 v3 v4; do
  cargo build --release --locked --quiet --target-dir "$OUT/target" --features $version
  cp "$OUT/target/release/adapter" "$OUT/adapter-$version"
done
cargo pkgid rusty_paseto | sed 's/.*[@#]//' > "$OUT/VERSION"

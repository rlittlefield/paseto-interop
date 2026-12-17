# Sourced by the Rust adapters: builds with exactly the versions in Cargo.lock.
# rust_build <the library's crate>
rust_build() {
  cargo build --release --locked --quiet --target-dir "$OUT/target"
  cargo pkgid "$1" | sed 's/.*[@#]//' > "$OUT/VERSION"
}

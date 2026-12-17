GOFLAGS=-mod=readonly go build -o "$OUT/adapter" .
go list -m -f '{{.Version}}' aidanwoods.dev/go-paseto > "$OUT/VERSION"

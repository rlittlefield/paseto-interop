GOFLAGS=-mod=readonly go build -o "$OUT/adapter" .
go list -m -f '{{.Version}}' github.com/o1egl/paseto > "$OUT/VERSION"

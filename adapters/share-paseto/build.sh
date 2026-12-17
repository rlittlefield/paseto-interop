GOFLAGS=-mod=readonly go build -o "$OUT/adapter" .
go list -m -f '{{.Version}}' github.com/shuLhan/share > "$OUT/VERSION"

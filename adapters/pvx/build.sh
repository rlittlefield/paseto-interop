GOFLAGS=-mod=readonly go build -o "$OUT/adapter" .
go list -m -f '{{.Version}}' github.com/vk-rv/pvx > "$OUT/VERSION"

module interop/adapter

go 1.26

require (
	github.com/shuLhan/share v0.53.1
	golang.org/x/crypto v0.19.0
	interop/harness v0.0.0
)

require golang.org/x/sys v0.17.0 // indirect

replace interop/harness => ../_shared/go

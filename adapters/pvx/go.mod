module interop/adapter

go 1.26

require (
	github.com/vk-rv/pvx v0.0.0-20210912195928-ac00bc32f6e7
	interop/harness v0.0.0
)

require (
	golang.org/x/crypto v0.0.0-20201221181555-eec23a3978ad // indirect
	golang.org/x/sys v0.0.0-20191026070338-33540a1f6037 // indirect
)

replace interop/harness => ../_shared/go

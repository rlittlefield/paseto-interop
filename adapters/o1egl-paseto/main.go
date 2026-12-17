package main

import (
	"crypto/x509"

	"github.com/o1egl/paseto"
	"golang.org/x/crypto/ed25519" // the version it pins has its own key types
	"interop/harness"
)

func encode(job harness.Job) (harness.Answer, error) {
	footer := job.Footer
	switch job.Feature() {
	case "v1.local":
		return harness.Token(paseto.NewV1().Encrypt(job.Key(), job.Payload, footer))
	case "v2.local":
		return harness.Token(paseto.NewV2().Encrypt(job.Key(), job.Payload, footer))
	case "v1.public":
		key, err := x509.ParsePKCS1PrivateKey(job.Key())
		if err != nil {
			return nil, err
		}
		return harness.Token(paseto.NewV1().Sign(key, job.Payload, footer))
	default:
		return harness.Token(paseto.NewV2().Sign(ed25519.PrivateKey(job.Key()), job.Payload, footer))
	}
}

func decode(job harness.Job) (harness.Answer, error) {
	var payload, footer string
	var err error
	switch job.Feature() {
	case "v1.local":
		err = paseto.NewV1().Decrypt(job.Token, job.Key(), &payload, &footer)
	case "v2.local":
		err = paseto.NewV2().Decrypt(job.Token, job.Key(), &payload, &footer)
	case "v1.public":
		key, problem := x509.ParsePKIXPublicKey(job.Key())
		if problem != nil {
			return nil, problem
		}
		err = paseto.NewV1().Verify(job.Token, key, &payload, &footer)
	default:
		err = paseto.NewV2().Verify(job.Token, ed25519.PublicKey(job.Key()), &payload, &footer)
	}
	return harness.Answer{"payload": payload, "footer": footer}, err
}

func main() {
	harness.Serve(map[string]func(harness.Job) (harness.Answer, error){"encode": encode, "decode": decode})
}

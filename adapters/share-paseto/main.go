package main

import (
	"crypto/ed25519"
	"encoding/base64"
	"errors"
	"strings"

	"github.com/shuLhan/share/lib/paseto"
	"golang.org/x/crypto/chacha20poly1305"
	"interop/harness"
)

func encode(job harness.Job) (harness.Answer, error) {
	if job.Purpose == "public" {
		return harness.Token(paseto.Sign(ed25519.PrivateKey(job.Key()), []byte(job.Payload), []byte(job.Footer)))
	}
	aead, err := chacha20poly1305.NewX(job.Key())
	if err != nil {
		return nil, err
	}
	return harness.Token(paseto.Encrypt(aead, []byte(job.Payload), []byte(job.Footer)))
}

func decode(job harness.Job) (harness.Answer, error) {
	if job.Purpose == "public" {
		// Verify takes the decoded parts, so its callers take the token apart.
		parts := strings.Split(job.Token, ".")
		if len(parts) < 3 || len(parts) > 4 || parts[0] != "v2" || parts[1] != "public" {
			return nil, errors.New("not a v2.public token")
		}
		body, err := base64.RawURLEncoding.DecodeString(parts[2])
		if err != nil {
			return nil, err
		}
		var footer []byte
		if len(parts) == 4 {
			if footer, err = base64.RawURLEncoding.DecodeString(parts[3]); err != nil {
				return nil, err
			}
		}
		payload, err := paseto.Verify(ed25519.PublicKey(job.Key()), body, footer)
		return harness.Answer{"payload": string(payload), "footer": string(footer)}, err
	}
	aead, err := chacha20poly1305.NewX(job.Key())
	if err != nil {
		return nil, err
	}
	payload, footer, err := paseto.Decrypt(aead, job.Token)
	return harness.Answer{"payload": string(payload), "footer": string(footer)}, err
}

func main() {
	harness.Serve(map[string]func(harness.Job) (harness.Answer, error){"encode": encode, "decode": decode})
}

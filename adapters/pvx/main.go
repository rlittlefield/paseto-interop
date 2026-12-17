package main

import (
	"crypto/ed25519"
	"encoding/json"

	"github.com/vk-rv/pvx"
	"interop/harness"
)

// claims is any JSON object. Its Valid accepts everything, as some official vectors have expired.
type claims struct{ json.RawMessage }

func (c claims) Valid() error { return nil }

var versions = map[string]pvx.Version{"v3": pvx.Version3, "v4": pvx.Version4}

func options(job harness.Job) (options []pvx.ProvidedOption) {
	if job.Footer != "" {
		options = append(options, pvx.WithFooter(job.Footer))
	}
	if job.Implicit != "" {
		options = append(options, pvx.WithAssert([]byte(job.Implicit)))
	}
	return
}

func encode(job harness.Job) (harness.Answer, error) {
	payload := claims{json.RawMessage(job.Payload)}
	var footer interface{}
	if job.Footer != "" {
		footer = job.Footer
	}
	version := versions[job.Version]
	switch job.Feature() {
	case "v2.local":
		return harness.Token(pvx.NewPV2Local().Encrypt(job.Key(), payload, footer))
	case "v2.public":
		return harness.Token(pvx.NewPV2Public().Sign(ed25519.PrivateKey(job.Key()), payload, footer))
	case "v3.local":
		return harness.Token(pvx.NewPV3Local().Encrypt(pvx.NewSymmetricKey(job.Key(), version), payload, options(job)...))
	case "v4.local":
		return harness.Token(pvx.NewPV4Local().Encrypt(pvx.NewSymmetricKey(job.Key(), version), payload, options(job)...))
	default:
		return harness.Token(pvx.NewPV4Public().Sign(pvx.NewAsymmetricSecretKey(job.Key(), version), payload, options(job)...))
	}
}

func decode(job harness.Job) (harness.Answer, error) {
	var token *pvx.Token
	var assertion []pvx.ProvidedOption
	if job.Implicit != "" {
		assertion = append(assertion, pvx.WithAssert([]byte(job.Implicit)))
	}
	version := versions[job.Version]
	switch job.Feature() {
	case "v2.local":
		token = pvx.NewPV2Local().Decrypt(job.Token, job.Key())
	case "v2.public":
		token = pvx.NewPV2Public().Verify(job.Token, ed25519.PublicKey(job.Key()))
	case "v3.local":
		token = pvx.NewPV3Local().Decrypt(job.Token, pvx.NewSymmetricKey(job.Key(), version), assertion...)
	case "v4.local":
		token = pvx.NewPV4Local().Decrypt(job.Token, pvx.NewSymmetricKey(job.Key(), version), assertion...)
	default:
		token = pvx.NewPV4Public().Verify(job.Token, pvx.NewAsymmetricPublicKey(job.Key(), version), assertion...)
	}
	var payload claims
	var footer string
	var err error
	if token.HasFooter() {
		err = token.Scan(&payload, &footer)
	} else {
		err = token.ScanClaims(&payload)
	}
	return harness.Answer{"payload": string(payload.RawMessage), "footer": footer}, err
}

func main() {
	harness.Serve(map[string]func(harness.Job) (harness.Answer, error){"encode": encode, "decode": decode})
}

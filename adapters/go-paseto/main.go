package main

import (
	"aidanwoods.dev/go-paseto"
	"interop/harness"
)

func must[T any](value T, err error) T {
	if err != nil {
		panic(err)
	}
	return value
}

func encode(job harness.Job) (harness.Answer, error) {
	token, err := paseto.NewTokenFromClaimsJSON([]byte(job.Payload), []byte(job.Footer))
	if err != nil {
		return nil, err
	}
	key, implicit := job.Key(), []byte(job.Implicit)
	var text string
	switch job.Feature() {
	case "v2.local":
		text = token.V2Encrypt(must(paseto.V2SymmetricKeyFromBytes(key)))
	case "v2.public":
		text = token.V2Sign(must(paseto.NewV2AsymmetricSecretKeyFromBytes(key)))
	case "v3.local":
		text = token.V3Encrypt(must(paseto.V3SymmetricKeyFromBytes(key)), implicit)
	case "v3.public":
		text = token.V3Sign(must(paseto.NewV3AsymmetricSecretKeyFromBytes(key)), implicit)
	case "v4.local":
		text = token.V4Encrypt(must(paseto.V4SymmetricKeyFromBytes(key)), implicit)
	case "v4.public":
		text = token.V4Sign(must(paseto.NewV4AsymmetricSecretKeyFromBytes(key)), implicit)
	}
	return harness.Answer{"token": text}, nil
}

func decode(job harness.Job) (harness.Answer, error) {
	parser := paseto.NewParserWithoutExpiryCheck()
	key, implicit := job.Key(), []byte(job.Implicit)
	var token *paseto.Token
	var err error
	switch job.Feature() {
	case "v2.local":
		token, err = parser.ParseV2Local(must(paseto.V2SymmetricKeyFromBytes(key)), job.Token)
	case "v2.public":
		token, err = parser.ParseV2Public(must(paseto.NewV2AsymmetricPublicKeyFromBytes(key)), job.Token)
	case "v3.local":
		token, err = parser.ParseV3Local(must(paseto.V3SymmetricKeyFromBytes(key)), job.Token, implicit)
	case "v3.public":
		token, err = parser.ParseV3Public(must(paseto.NewV3AsymmetricPublicKeyFromBytes(key)), job.Token, implicit)
	case "v4.local":
		token, err = parser.ParseV4Local(must(paseto.V4SymmetricKeyFromBytes(key)), job.Token, implicit)
	case "v4.public":
		token, err = parser.ParseV4Public(must(paseto.NewV4AsymmetricPublicKeyFromBytes(key)), job.Token, implicit)
	}
	if err != nil {
		return nil, err
	}
	return harness.Answer{"payload": string(token.ClaimsJSON()), "footer": string(token.Footer())}, nil
}

func main() {
	harness.Serve(map[string]func(harness.Job) (harness.Answer, error){"encode": encode, "decode": decode})
}

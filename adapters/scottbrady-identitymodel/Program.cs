#pragma warning disable CS0618 // all of its PASETO support is marked obsolete
using System.Security.Cryptography;
using Microsoft.IdentityModel.Tokens;
using ScottBrady.IdentityModel.Crypto;
using ScottBrady.IdentityModel.Tokens;
using ScottBrady.IdentityModel.Tokens.Paseto;

Harness.Serve(job =>
{
    PasetoVersionStrategy version = job.Feature switch
    {
        "v1.public" => new PasetoVersion1(),
        "v2.public" => new PasetoVersion2(),
        _ => throw new Harness.Unsupported(job),
    };
    switch (job.Op)
    {
        case "encode":
            var algorithm = job.Version == "v1" ? SecurityAlgorithms.RsaSsaPssSha384 : ExtendedSecurityAlgorithms.EdDsa;
            var credentials = new SigningCredentials(Key(job), algorithm);
            return new() { ["token"] = version.Sign(job.Payload, job.Footer, credentials) };
        case "decode":
            var token = new PasetoToken(job.Token);
            version.Verify(token, [Key(job)]);
            return new() { ["payload"] = token.Payload, ["footer"] = token.Footer ?? "" };
        default:
            throw new Harness.Unsupported(job);
    }
});

static SecurityKey Key(Harness.Job job)
{
    var secret = job.Op == "encode";
    if (job.Version == "v2")
    {
        var parameters = new EdDsaParameters(ExtendedSecurityAlgorithms.Curves.Ed25519);
        if (secret) parameters.D = job.RawKey;
        else parameters.X = job.RawKey;
        return new EdDsaSecurityKey(EdDsa.Create(parameters));
    }
    var rsa = RSA.Create();
    if (secret) rsa.ImportRSAPrivateKey(job.RawKey, out _);
    else rsa.ImportSubjectPublicKeyInfo(job.RawKey, out _);
    return new RsaSecurityKey(rsa);
}

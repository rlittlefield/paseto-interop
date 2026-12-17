#pragma warning disable CS0618 // v1 and v2 are marked obsolete
using System.Security.Cryptography;
using System.Text.Json;
using Paseto;
using Paseto.Builder;
using Paseto.Cryptography.Key;
using Paseto.Protocol;

Harness.Serve(job => job.Op switch
{
    "encode" => new() { ["token"] = Encode(job) },
    "decode" => Decode(job),
    "paserk-encode" => new() { ["paserk"] = Paserk.Encode(PaserkKey(job), KeyType(job)) },
    "paserk-decode" => new() { ["key"] = Convert.ToHexStringLower(DecodePaserk(job)) },
    _ => throw new Harness.Unsupported(job),
});

static PasetoBuilder Builder(Harness.Job job)
{
    var purpose = job.Purpose == "local" ? Purpose.Local : Purpose.Public;
    var encryption = purpose == Purpose.Local ? Encryption.SymmetricKey
        : job.Op == "encode" ? Encryption.AsymmetricSecretKey
        : Encryption.AsymmetricPublicKey;
    var builder = new PasetoBuilder().Use(job.Version, purpose).WithKey(TokenKey(job), encryption);
    if (job.Footer != "") builder.AddFooter(job.Footer);
    if (job.Implicit != "") builder.AddImplicitAssertion(job.Implicit);
    return builder;
}

static string Encode(Harness.Job job)
{
    var builder = Builder(job);
    foreach (var claim in JsonDocument.Parse(job.Payload).RootElement.EnumerateObject())
        builder.AddClaim(claim.Name, claim.Value);
    return builder.Encode();
}

static Dictionary<string, object> Decode(Harness.Job job)
{
    var result = Builder(job).Decode(job.Token);
    if (!result.IsValid) throw result.Exception;
    return new() { ["payload"] = result.Paseto.RawPayload, ["footer"] = result.Paseto.Footer ?? "" };
}

static byte[] TokenKey(Harness.Job job)
{
    if (job.Feature != "v1.public" || job.Op == "encode") return job.RawKey;
    // It has RSA public keys in the PKCS#1 form
    using var rsa = RSA.Create();
    rsa.ImportSubjectPublicKeyInfo(job.RawKey, out _);
    return rsa.ExportRSAPublicKey();
}

static byte[] DecodePaserk(Harness.Job job)
{
    var key = Paserk.Decode(job.Paserk).Key.ToArray();
    if (job.Feature != "v1.public") return key;
    using var rsa = RSA.Create();
    rsa.ImportRSAPublicKey(key, out _);
    return rsa.ExportSubjectPublicKeyInfo();
}

static PaserkType KeyType(Harness.Job job) => job.Type switch
{
    "local" => PaserkType.Local,
    "lid" => PaserkType.Lid,
    "secret" => PaserkType.Secret,
    "sid" => PaserkType.Sid,
    "public" => PaserkType.Public,
    "pid" => PaserkType.Pid,
    _ => throw new Harness.Unsupported(job),
};

static PasetoKey PaserkKey(Harness.Job job)
{
    IPasetoProtocolVersion version = job.Version switch
    {
        "v1" => new Version1(),
        "v2" => new Version2(),
        "v3" => new Version3(),
        _ => new Version4(),
    };
    return job.Type switch
    {
        "local" or "lid" => new PasetoSymmetricKey(job.RawKey, version),
        "secret" or "sid" => new PasetoAsymmetricSecretKey(job.RawKey, version),
        _ => new PasetoAsymmetricPublicKey(job.RawKey, version),
    };
}

using System.Text;
using Paseto.Authentication;

Harness.Serve(job => (job.Op, job.Feature) switch
{
    ("encode", "v2.local") => new()
    {
        ["token"] = PasetoUtility.EncryptBytes(job.RawKey, Encoding.UTF8.GetBytes(job.Payload), job.Footer),
    },
    ("encode", "v2.public") => new()
    {
        ["token"] = PasetoUtility.SignBytes(
            Convert.FromHexString(job.Public), job.RawKey[..32], Encoding.UTF8.GetBytes(job.Payload), job.Footer),
    },
    ("decode", "v2.local") => Read(PasetoUtility.DecryptBytes(job.RawKey, job.Token)),
    ("decode", "v2.public") => Read(PasetoUtility.ParseBytes(job.RawKey, job.Token)),
    _ => throw new Harness.Unsupported(job),
});

static Dictionary<string, object> Read(ParsedPasetoBytes token) => token == null
    ? new() { ["error"] = "rejected" }
    : new()
    {
        ["payload"] = Encoding.UTF8.GetString(token.Payload),
        ["footer"] = Encoding.UTF8.GetString(token.Footer),
    };

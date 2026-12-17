use harness::{payload, serve, token, unsupported, Answer, Job};
use rusty_paseto::core::*;

// The four versions differ only in their types, so these macros write out the calls.

macro_rules! encode {
    ($job:ident, $builder:expr, $finish:ident($($argument:expr),*) $(, $implicit:ident)?) => {{
        let mut builder = $builder;
        builder.set_payload(Payload::from($job.payload.as_str()));
        if !$job.footer.is_empty() {
            builder.set_footer(Footer::from($job.footer.as_str()));
        }
        $(builder.$implicit(ImplicitAssertion::from($job.implicit.as_str()));)?
        token(builder.$finish($($argument),*)?)
    }};
}

macro_rules! local {
    ($job:ident, $version:ty, $nonce:literal $(, $setter:ident, $implicit:expr)?) => {{
        let key = PasetoSymmetricKey::<$version, Local>::from(Key::<32>::try_from(&$job.key()[..])?);
        if $job.op == "encode" {
            let random = Key::<$nonce>::try_new_random()?;
            let nonce = PasetoNonce::<$version, Local>::from(&random);
            encode!($job, Paseto::<$version, Local>::builder(), try_encrypt(&key, &nonce) $(, $setter)?)
        } else {
            payload(Paseto::<$version, Local>::try_decrypt(&$job.token, &key, footer($job) $(, $implicit)?)?)
        }
    }};
}

macro_rules! public {
    ($job:ident, $version:ty, $secret:expr, $public:expr $(, $setter:ident, $implicit:expr)?) => {{
        if $job.op == "encode" {
            encode!($job, Paseto::<$version, Public>::builder(), try_sign($secret) $(, $setter)?)
        } else {
            payload(Paseto::<$version, Public>::try_verify(&$job.token, $public, footer($job) $(, $implicit)?)?)
        }
    }};
}

// The library only documents PASERK for v2 and v4.
#[cfg(any(feature = "v2", feature = "v4"))]
macro_rules! paserk {
    ($job:ident, $version:ty, $paserk_version:ty) => {{
        use harness::{key, paserk};
        use rusty_paseto::paserk::{FromPaserk, PaserkPublic, PaserkSecret, ToPaserk};
        let raw = $job.key();
        let id = $job.kind.ends_with("id");
        match ($job.op.as_str(), $job.kind.as_str()) {
            ("paserk-encode", "local" | "lid") => {
                let key = PasetoSymmetricKey::<$version, Local>::from(Key::<32>::try_from(&raw[..])?);
                paserk(if id { key.paserk_id() } else { key.to_paserk_string() })
            }
            ("paserk-encode", "secret" | "sid") => {
                let key = PasetoAsymmetricPrivateKey::<$version, Public>::try_from(&raw[..])?;
                paserk(if id { key.paserk_id() } else { key.to_paserk_string() })
            }
            ("paserk-encode", "public" | "pid") => {
                let bytes = Key::<32>::try_from(&raw[..])?;
                let key = PasetoAsymmetricPublicKey::<$version, Public>::from(&bytes);
                paserk(if id { key.paserk_id() } else { key.to_paserk_string() })
            }
            ("paserk-decode", "local") => {
                key(PasetoSymmetricKey::<$version, Local>::try_from_paserk_str(&$job.paserk)?.as_ref())
            }
            ("paserk-decode", "secret") => {
                key(PaserkSecret::<$paserk_version>::try_from($job.paserk.as_str())?.as_ref())
            }
            ("paserk-decode", "public") => {
                key(PaserkPublic::<$paserk_version>::try_from($job.paserk.as_str())?.as_ref())
            }
            _ => unsupported($job),
        }
    }};
}

fn footer(job: &Job) -> Option<Footer<'_>> {
    Some(job.footer.as_str()).filter(|text| !text.is_empty()).map(Footer::from)
}

#[cfg(any(feature = "v3", feature = "v4"))]
fn implicit(job: &Job) -> Option<ImplicitAssertion<'_>> {
    Some(job.implicit.as_str()).filter(|text| !text.is_empty()).map(ImplicitAssertion::from)
}

/// Wraps a PKCS#1 RSA key in PKCS#8, which is the form this library takes.
#[cfg(feature = "v1")]
fn pkcs8(pkcs1: &[u8]) -> Vec<u8> {
    fn long(tag: u8, body: &[u8]) -> Vec<u8> {
        let length = u16::try_from(body.len()).expect("2048-bit keys fit").to_be_bytes();
        [&[tag, 0x82], &length[..], body].concat()
    }
    // version 0, then the rsaEncryption algorithm with no parameters
    let start = b"\x02\x01\x00\x30\x0d\x06\x09\x2a\x86\x48\x86\xf7\x0d\x01\x01\x01\x05\x00";
    long(0x30, &[&start[..], &long(0x04, pkcs1)].concat())
}

fn answer(job: &Job) -> Answer {
    #[allow(unused_variables)]
    let raw = job.key();
    match (job.op.as_str(), job.feature().as_str()) {
        #[cfg(feature = "v1")]
        ("encode" | "decode", "v1.local") => local!(job, V1, 32),
        #[cfg(feature = "v1")]
        ("encode" | "decode", "v1.public") => public!(
            job,
            V1,
            &PasetoAsymmetricPrivateKey::<V1, Public>::from(&pkcs8(&raw)[..]),
            // ring wants the PKCS#1 key inside the SPKI one, which has a 24-byte header for 2048-bit keys
            &PasetoAsymmetricPublicKey::<V1, Public>::from(&raw[24..])
        ),

        #[cfg(feature = "v2")]
        ("encode" | "decode", "v2.local") => local!(job, V2, 24),
        #[cfg(feature = "v2")]
        ("encode" | "decode", "v2.public") => public!(
            job,
            V2,
            &PasetoAsymmetricPrivateKey::<V2, Public>::try_from(&raw[..])?,
            &PasetoAsymmetricPublicKey::<V2, Public>::from(&Key::<32>::try_from(&raw[..])?)
        ),
        #[cfg(feature = "v2")]
        (_, "v2.local" | "v2.lid" | "v2.secret" | "v2.sid" | "v2.public" | "v2.pid") => paserk!(job, V2, rusty_paseto::paserk::K2),

        #[cfg(feature = "v3")]
        ("encode" | "decode", "v3.local") => local!(job, V3, 32, set_implicit_assertion, implicit(job)),
        #[cfg(feature = "v3")]
        ("encode" | "decode", "v3.public") => public!(
            job,
            V3,
            &PasetoAsymmetricPrivateKey::<V3, Public>::from(&Key::<48>::try_from(&raw[..])?),
            &PasetoAsymmetricPublicKey::<V3, Public>::try_from(&Key::<49>::try_from(&raw[..])?)?,
            set_implicit_assertion,
            implicit(job)
        ),

        #[cfg(feature = "v4")]
        ("encode" | "decode", "v4.local") => local!(job, V4, 32, set_implicit_assertion, implicit(job)),
        #[cfg(feature = "v4")]
        ("encode" | "decode", "v4.public") => public!(
            job,
            V4,
            &PasetoAsymmetricPrivateKey::<V4, Public>::try_from(&raw[..])?,
            &PasetoAsymmetricPublicKey::<V4, Public>::from(&Key::<32>::try_from(&raw[..])?),
            set_implicit_assertion,
            implicit(job)
        ),
        #[cfg(feature = "v4")]
        (_, "v4.local" | "v4.lid" | "v4.secret" | "v4.sid" | "v4.public" | "v4.pid") => paserk!(job, V4, rusty_paseto::paserk::K4),
        _ => unsupported(job),
    }
}

fn main() {
    serve(answer)
}

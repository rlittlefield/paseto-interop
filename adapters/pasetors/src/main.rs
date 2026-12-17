use harness::serde_json::json;
use harness::{key, paserk, serve, token, unsupported, Answer, Job};
use pasetors::keys::{AsymmetricPublicKey, AsymmetricSecretKey, SymmetricKey};
use pasetors::paserk::{FormatAsPaserk, Id};
use pasetors::token::{Local, Public, TrustedToken, UntrustedToken};
use pasetors::{version2, version3, version4};
use pasetors::{version2::V2, version3::V3, version4::V4};

fn trusted(token: TrustedToken) -> Answer {
    Ok(json!({ "payload": token.payload(), "footer": String::from_utf8_lossy(token.footer()) }))
}

fn format(value: impl FormatAsPaserk) -> Answer {
    let mut text = String::new();
    value.fmt(&mut text)?;
    paserk(text)
}

fn answer(job: &Job) -> Answer {
    let raw = job.key();
    let message = job.payload.as_bytes();
    let footer = Some(job.footer.as_bytes()).filter(|f| !f.is_empty());
    let implicit = Some(job.implicit.as_bytes()).filter(|i| !i.is_empty());
    let text = job.token.as_str();

    match (job.op.as_str(), job.feature().as_str()) {
        ("encode", "v2.local") => {
            token(version2::LocalToken::encrypt(&SymmetricKey::<V2>::from(&raw)?, message, footer)?)
        }
        ("encode", "v2.public") => {
            token(version2::PublicToken::sign(&AsymmetricSecretKey::<V2>::from(&raw)?, message, footer)?)
        }
        ("encode", "v3.public") => {
            token(version3::PublicToken::sign(&AsymmetricSecretKey::<V3>::from(&raw)?, message, footer, implicit)?)
        }
        ("encode", "v4.local") => {
            token(version4::LocalToken::encrypt(&SymmetricKey::<V4>::from(&raw)?, message, footer, implicit)?)
        }
        ("encode", "v4.public") => {
            token(version4::PublicToken::sign(&AsymmetricSecretKey::<V4>::from(&raw)?, message, footer, implicit)?)
        }

        ("decode", "v2.local") => {
            let untrusted = UntrustedToken::<Local, V2>::try_from(text)?;
            trusted(version2::LocalToken::decrypt(&SymmetricKey::from(&raw)?, &untrusted, footer)?)
        }
        ("decode", "v2.public") => {
            let untrusted = UntrustedToken::<Public, V2>::try_from(text)?;
            trusted(version2::PublicToken::verify(&AsymmetricPublicKey::from(&raw)?, &untrusted, footer)?)
        }
        ("decode", "v3.public") => {
            let untrusted = UntrustedToken::<Public, V3>::try_from(text)?;
            trusted(version3::PublicToken::verify(&AsymmetricPublicKey::from(&raw)?, &untrusted, footer, implicit)?)
        }
        ("decode", "v4.local") => {
            let untrusted = UntrustedToken::<Local, V4>::try_from(text)?;
            trusted(version4::LocalToken::decrypt(&SymmetricKey::from(&raw)?, &untrusted, footer, implicit)?)
        }
        ("decode", "v4.public") => {
            let untrusted = UntrustedToken::<Public, V4>::try_from(text)?;
            trusted(version4::PublicToken::verify(&AsymmetricPublicKey::from(&raw)?, &untrusted, footer, implicit)?)
        }

        ("paserk-encode", "v2.local") => format(SymmetricKey::<V2>::from(&raw)?),
        ("paserk-encode", "v2.secret") => format(AsymmetricSecretKey::<V2>::from(&raw)?),
        ("paserk-encode", "v2.public") => format(AsymmetricPublicKey::<V2>::from(&raw)?),
        ("paserk-encode", "v2.lid") => format(Id::from(&SymmetricKey::<V2>::from(&raw)?)),
        ("paserk-encode", "v2.sid") => format(Id::from(&AsymmetricSecretKey::<V2>::from(&raw)?)),
        ("paserk-encode", "v2.pid") => format(Id::from(&AsymmetricPublicKey::<V2>::from(&raw)?)),
        ("paserk-encode", "v3.secret") => format(AsymmetricSecretKey::<V3>::from(&raw)?),
        ("paserk-encode", "v3.public") => format(AsymmetricPublicKey::<V3>::from(&raw)?),
        ("paserk-encode", "v3.sid") => format(Id::from(&AsymmetricSecretKey::<V3>::from(&raw)?)),
        ("paserk-encode", "v3.pid") => format(Id::from(&AsymmetricPublicKey::<V3>::from(&raw)?)),
        ("paserk-encode", "v4.local") => format(SymmetricKey::<V4>::from(&raw)?),
        ("paserk-encode", "v4.secret") => format(AsymmetricSecretKey::<V4>::from(&raw)?),
        ("paserk-encode", "v4.public") => format(AsymmetricPublicKey::<V4>::from(&raw)?),
        ("paserk-encode", "v4.lid") => format(Id::from(&SymmetricKey::<V4>::from(&raw)?)),
        ("paserk-encode", "v4.sid") => format(Id::from(&AsymmetricSecretKey::<V4>::from(&raw)?)),
        ("paserk-encode", "v4.pid") => format(Id::from(&AsymmetricPublicKey::<V4>::from(&raw)?)),

        ("paserk-decode", "v2.local") => key(SymmetricKey::<V2>::try_from(job.paserk.as_str())?.as_bytes()),
        ("paserk-decode", "v2.secret") => key(AsymmetricSecretKey::<V2>::try_from(job.paserk.as_str())?.as_bytes()),
        ("paserk-decode", "v2.public") => key(AsymmetricPublicKey::<V2>::try_from(job.paserk.as_str())?.as_bytes()),
        ("paserk-decode", "v3.secret") => key(AsymmetricSecretKey::<V3>::try_from(job.paserk.as_str())?.as_bytes()),
        ("paserk-decode", "v3.public") => key(AsymmetricPublicKey::<V3>::try_from(job.paserk.as_str())?.as_bytes()),
        ("paserk-decode", "v4.local") => key(SymmetricKey::<V4>::try_from(job.paserk.as_str())?.as_bytes()),
        ("paserk-decode", "v4.secret") => key(AsymmetricSecretKey::<V4>::try_from(job.paserk.as_str())?.as_bytes()),
        ("paserk-decode", "v4.public") => key(AsymmetricPublicKey::<V4>::try_from(job.paserk.as_str())?.as_bytes()),
        _ => unsupported(job),
    }
}

fn main() {
    serve(answer)
}

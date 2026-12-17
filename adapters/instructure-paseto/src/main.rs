use harness::{payload, serve, token, unsupported, Answer, Job};
use ring::signature::{Ed25519KeyPair, RsaKeyPair};

fn answer(job: &Job) -> Answer {
    let key = job.key();
    let footer = Some(job.footer.as_str()).filter(|footer| !footer.is_empty());
    match (job.op.as_str(), job.feature().as_str()) {
        ("encode", "v1.local") => token(paseto::v1::local_paseto(&job.payload, footer, &key)?),
        ("encode", "v2.local") => token(paseto::v2::local_paseto(&job.payload, footer, &key)?),
        ("encode", "v1.public") => {
            let pair = RsaKeyPair::from_der(&key)?;
            token(paseto::v1::public_paseto(&job.payload, footer, &pair)?)
        }
        ("encode", "v2.public") => {
            let pair = Ed25519KeyPair::from_seed_and_public_key(&key[..32], &key[32..])?;
            token(paseto::v2::public_paseto(&job.payload, footer, &pair)?)
        }
        ("decode", "v1.local") => payload(paseto::v1::decrypt_paseto(&job.token, footer, &key)?),
        ("decode", "v2.local") => payload(paseto::v2::decrypt_paseto(&job.token, footer, &key)?),
        // ring wants the PKCS#1 key inside the SPKI one, which has a 24-byte header for 2048-bit keys
        ("decode", "v1.public") => payload(paseto::v1::verify_paseto(&job.token, footer, &key[24..])?),
        ("decode", "v2.public") => payload(paseto::v2::verify_paseto(&job.token, footer, &key)?),
        _ => unsupported(job),
    }
}

fn main() {
    serve(answer)
}

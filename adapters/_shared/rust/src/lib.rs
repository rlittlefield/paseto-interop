//! Answers the jobs in adapters/PROTOCOL.md using one function.

use serde::Deserialize;
use serde_json::{json, Value};
use std::io::{BufRead, Write};
use std::panic::{catch_unwind, AssertUnwindSafe};

pub use serde_json;

#[derive(Deserialize)]
pub struct Job {
    id: u64,
    pub op: String,
    #[serde(default)]
    pub version: String,
    #[serde(default)]
    pub purpose: String,
    #[serde(default)]
    pub payload: String,
    #[serde(default)]
    pub footer: String,
    #[serde(default)]
    pub implicit: String,
    #[serde(default)]
    pub token: String,
    #[serde(default)]
    key: String,
    #[serde(default, rename = "type")]
    pub kind: String,
    #[serde(default)]
    pub paserk: String,
}

impl Job {
    pub fn key(&self) -> Vec<u8> {
        hex::decode(&self.key).expect("job has bad hex")
    }

    /// Such as "v4.local", or "v4.lid" for the PASERK jobs.
    pub fn feature(&self) -> String {
        let last = if self.kind.is_empty() { &self.purpose } else { &self.kind };
        format!("{}.{}", self.version, last)
    }
}

pub enum Failure {
    Unsupported(String),
    Error(String),
}

impl<E: std::fmt::Debug> From<E> for Failure {
    fn from(error: E) -> Self {
        Failure::Error(format!("{error:?}"))
    }
}

pub type Answer = Result<Value, Failure>;

pub fn token(token: String) -> Answer {
    Ok(json!({ "token": token }))
}

pub fn payload(payload: String) -> Answer {
    Ok(json!({ "payload": payload }))
}

pub fn paserk(paserk: String) -> Answer {
    Ok(json!({ "paserk": paserk }))
}

pub fn key(key: &[u8]) -> Answer {
    Ok(json!({ "key": hex::encode(key) }))
}

pub fn unsupported(job: &Job) -> Answer {
    Err(Failure::Unsupported(format!("no {} {}", job.op, job.feature())))
}

pub fn serve(answer: impl Fn(&Job) -> Answer) {
    for line in std::io::stdin().lock().lines() {
        let job: Job = serde_json::from_str(&line.unwrap()).unwrap();
        let mut reply = match catch_unwind(AssertUnwindSafe(|| answer(&job))) {
            Ok(Ok(value)) => value,
            Ok(Err(Failure::Unsupported(why))) => json!({ "error": why, "unsupported": true }),
            Ok(Err(Failure::Error(why))) => json!({ "error": why }),
            Err(_) => json!({ "error": "panicked" }),
        };
        reply["id"] = job.id.into();
        println!("{reply}");
        std::io::stdout().flush().unwrap();
    }
}

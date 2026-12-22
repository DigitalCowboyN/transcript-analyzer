//! The tests, by the verification case that each file carries out. They run from this package's
//! folder.

mod overlap;
mod reading;
mod scoring;
mod sound;

use crate::json;
use crate::read::{Reference, answers, reference};

const ROOT: &str = "../..";

fn gold() -> Vec<Reference> {
    answers("gold").unwrap()
}

fn one(gold: &[Reference], stem: &str) -> usize {
    gold.iter().position(|g| g.stem() == stem).unwrap()
}

fn made(source: &str) -> Reference {
    reference(&json::read(source).unwrap()).unwrap()
}

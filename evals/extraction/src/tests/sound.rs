//! The answers are only worth something if they are honest: every quote stands in its
//! conversation, nothing could mean two things, and the counts are those of
//! `data/samples/MANIFEST.md`. And the check finds broken answers, or passing it would mean nothing.

// ce: carries out VER-GCHECK

use super::{ROOT, gold, made, one};
use crate::folder;
use crate::read::{Answer, Reference};
use crate::sound::check;
use std::fs;

#[test]
fn the_answers_pass_their_own_check() {
    assert_eq!(check(&gold(), ROOT).unwrap(), Vec::<String>::new());
}

#[test]
fn every_sample_has_answers() {
    let samples = folder::files("../../data/samples", ".txt");
    let gold = gold();
    assert!(!samples.is_empty());
    for sample in samples {
        assert!(gold.iter().any(|g| g.file() == sample), "{sample}");
    }
}

#[test]
fn the_voices_on_the_shared_microphone_are_those_of_the_manifest() {
    let gold = gold();
    let g = &gold[one(&gold, "focus_group_mixed")];
    let raw = g.text(ROOT).unwrap();
    let lines: Vec<&str> = raw.lines().collect();
    let shared = g.speakers.iter().flatten().filter(|s| lines[s.0 - 1].starts_with("Room Mic:"));
    let shared: Vec<&str> = shared.map(|s| s.1.as_str()).collect();
    let count = |name: &str| shared.iter().filter(|who| **who == name).count();
    assert_eq!((count("Marcus"), count("Denise"), count("Carlos")), (11, 12, 11));
    assert_eq!(shared.len(), 34);
}

#[test]
fn there_are_as_many_answers_as_the_manifest_says() {
    let gold = gold();
    let items =
        |stem: &str, section: usize| gold[one(&gold, stem)].items[section].as_ref().unwrap();
    let required = |answers: &[Answer]| answers.iter().filter(|a| a.required).count();
    let [goals, pains, lines] = items("user_interview_mature", 0);
    assert!(required(goals) >= 3);
    assert_eq!((required(pains), required(lines)), (3, 2));
    let [goals, pains, lines] = items("persona_interview_raw", 0);
    assert_eq!((required(goals), required(pains), required(lines)), (2, 6, 2));
    let [decisions, actions, objectives] = items("team_meeting_mature", 1);
    assert_eq!((required(decisions), required(actions), required(objectives)), (2, 4, 2));
    for action in actions.iter().filter(|a| a.required) {
        assert!(!action.owner.is_empty() && action.due.is_some(), "{}", action.id);
    }
}

#[test]
fn an_id_names_one_answer_in_a_file() {
    for g in gold() {
        let mut ids: Vec<&String> = Vec::new();
        for answer in g.items.iter().flatten().flatten().flatten() {
            assert!(!ids.contains(&&answer.id), "{}: {}", g.stem(), answer.id);
            ids.push(&answer.id);
        }
    }
}

// ---- broken answers ---------------------------------------------------------------------------

const TRANSCRIPT: &str = "\
---
title: t
---
Ann: We decided to ship the new export flow on Friday.
Bob: I will write the migration guide before then.
Room Mic: This is Cy, the guide should cover Acme Corp accounts too.
";

/// What the check says of these answers to the conversation above.
fn problems(name: &str, answers: &[&str]) -> Vec<String> {
    let folder = std::env::temp_dir().join(format!("extraction-{name}-{}", std::process::id()));
    fs::create_dir_all(&folder).unwrap();
    fs::write(folder.join("t.txt"), TRANSCRIPT).unwrap();
    let made = |a: &&str| made(&format!("{{\"transcript\": \"t.txt\", {a}}}"));
    let gold: Vec<Reference> = answers.iter().map(made).collect();
    let found = check(&gold, folder.to_str().unwrap()).unwrap();
    fs::remove_dir_all(&folder).unwrap();
    found
}

fn decision(id: &str, evidence: &str) -> String {
    format!(r#"{{"id": "{id}", "description": "{id}", "evidence": [{evidence}]}}"#)
}

fn decisions(items: &[String]) -> String {
    format!(r#""meeting_minutes": {{"decisions": [{}]}}"#, items.join(", "))
}

#[test]
fn a_paraphrase_is_no_evidence() {
    let answers = decisions(&[decision("d", r#""we chose to ship the export flow""#)]);
    let found = problems("paraphrase", &[&answers]);
    assert_eq!(found.len(), 1);
    assert!(found[0].starts_with("t.txt meeting_minutes.decisions.d: evidence not_found"));
    let none = problems("none", &[&decisions(&[decision("d", "")])]);
    assert_eq!(none, ["t.txt meeting_minutes.decisions.d: no evidence"]);
}

#[test]
fn two_answers_cannot_share_evidence() {
    let answers = decisions(&[
        decision("a", r#""We decided to ship the new export flow""#),
        decision("b", r#""ship the new export flow on Friday""#),
    ]);
    let found = problems("overlap", &[&answers]);
    assert_eq!(found.len(), 1);
    assert!(found[0].contains("evidence of a and b overlaps"));
}

#[test]
fn an_id_given_twice_is_reported_once() {
    let same = |quote: &str| decision("a", &format!("\"{quote}\""));
    let answers = decisions(&[
        same("We decided to ship"),
        same("write the migration guide"),
        same("should cover Acme Corp"),
    ]);
    assert_eq!(problems("twice", &[&answers]), ["t.txt meeting_minutes.decisions: duplicate id a"]);
}

#[test]
fn wrong_lines_and_forms_are_reported() {
    // Line 5 has no speaker, line 9 is not there, and forms are held to their capitals.
    let answers = r#""speakers": {"lines": {"2": "Ann", "4": "Ann", "6": "Cy", "9": "Nobody"}},
        "entities": [{"id": "acme", "canonical": "Acme Corp", "type": "org",
                      "surface_forms": ["acme corp", "Acme Cor", "Acme Corp"]}]"#;
    let found = problems("lines", &[answers]);
    assert_eq!(found.len(), 5, "{found:?}");
    assert!(found[0].contains("line 2 is outside"));
    assert!(found[1].contains("line 9 is outside"));
    assert!(found[2].contains("labeled line 5 has no speaker"));
    assert!(found[3].contains("surface form \"acme corp\" not in the transcript"));
    assert!(found[4].contains("surface form \"Acme Cor\" not in the transcript"));
}

#[test]
fn a_name_is_the_same_in_every_file() {
    let name = |canonical: &str| {
        format!(
            r#""entities": [{{"id": "acme", "canonical": "{canonical}", "type": "org",
                "surface_forms": ["Acme Corp"]}}]"#
        )
    };
    let found = problems("name", &[&name("Acme Corp"), &name("Acme")]);
    assert_eq!(found, ["t.txt entities.acme: \"Acme\" here, but \"Acme Corp\" in t.txt"]);
}

#[test]
fn a_conversation_that_is_not_there_is_reported() {
    let gold = [made(r#"{"transcript": "nowhere.txt"}"#)];
    assert_eq!(check(&gold, ROOT).unwrap(), ["nowhere.txt: transcript nowhere.txt not found"]);
}

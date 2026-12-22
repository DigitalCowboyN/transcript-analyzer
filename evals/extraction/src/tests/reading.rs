//! Answers are read strictly and predictions leniently, and JSON is read as it is meant.

// ce: carries out VER-GCHECK, VER-SCORER

use super::made;
use crate::json::{self, Value};
use crate::read::{is_date, prediction, reference};

fn refused(source: &str) -> String {
    reference(&json::read(source).unwrap()).err().unwrap()
}

#[test]
fn a_slip_of_the_pen_in_an_answer_is_an_error() {
    let typo = r#"{"transcript": "t.txt", "persona": {"goals": [
        {"id": "a", "description": "a", "evidence": [], "requierd": false}]}}"#;
    assert!(refused(typo).starts_with("persona.goals[0].requierd: unknown"));
    let kind = r#"{"transcript": "t.txt", "persona": {"decisions": []}}"#;
    assert!(refused(kind).starts_with("persona.decisions: unknown"));
    assert_eq!(refused("{}"), "transcript: missing");
    let due = r#"{"transcript": "t.txt", "meeting_minutes": {"action_items": [
        {"id": "a", "description": "a", "evidence": [], "due": {"date": "2026-02-30"}}]}}"#;
    assert!(refused(due).contains("'2026-02-30' is no date"));
}

#[test]
fn what_an_answer_leaves_out_has_a_meaning() {
    let g = made(
        r#"{"transcript": "a/b/t.one.txt", "persona": {"goals": [
            {"id": "a", "description": "a", "evidence": ["b"]}]}}"#,
    );
    assert_eq!((g.file(), g.stem()), ("t.one.txt", "t.one"));
    let goals = &g.items[0].as_ref().unwrap()[0];
    assert!(goals[0].required && goals[0].owner.is_empty() && goals[0].due.is_none());
    assert!(g.items[1].is_none() && g.speakers.is_none() && g.names.is_none());
}

#[test]
fn a_prediction_may_hold_more_than_is_scored() {
    let source = r#"{"confidence": 0.5, "persona": {"goals": [{"text": "a", "why": []}]},
        "speakers": {"12": "Ann", "4": "Bob"}, "entities": null}"#;
    let p = prediction(&json::read(source).unwrap()).unwrap();
    assert_eq!(p.items[0].as_ref().unwrap()[0][0].text, "a");
    assert_eq!(p.speakers.unwrap(), [(4, String::from("Bob")), (12, String::from("Ann"))]);
    assert!(p.names.is_none());
}

#[test]
fn a_prediction_of_another_form_is_an_error_that_says_where() {
    let wrong = |source: &str| prediction(&json::read(source).unwrap()).err().unwrap();
    let quotes = r#"{"persona": {"goals": [{"text": "a"}, {"quotes": "b"}]}}"#;
    assert_eq!(wrong(quotes), "persona.goals[1].quotes: a list belongs here");
    assert!(wrong(r#"{"speakers": {"x": "Ann"}}"#).contains("'x' is no line number"));
    assert_eq!(wrong(r#"{"entities": [{}]}"#), "entities[0].name: missing");
}

#[test]
fn dates_are_days_of_the_calendar() {
    for good in ["2026-03-19", "2024-02-29", "2000-02-29"] {
        assert!(is_date(good), "{good}");
    }
    for bad in ["2026-02-29", "1900-02-29", "2026-13-01", "2026-04-31", "2026-3-19", "2026-00-10"] {
        assert!(!is_date(bad), "{bad}");
    }
}

#[test]
fn json_is_read_and_written_back() {
    let source = "{\n  \"a\": [\n    1,\n    -2.5e3,\n    true,\n    null\n  ],\n  \"b\": {},\n  \
                  \"c\": \"é \\\" \\\\ \\n \\u0001 😀\"\n}\n";
    assert_eq!(json::read(source).unwrap().write(), source);
    let escaped = json::read(r#""\u00e9\ud83d\ude00\/""#).unwrap();
    assert_eq!(escaped, Value::Text(String::from("é😀/")));
}

#[test]
fn json_that_is_none_is_refused_with_its_line() {
    let wrong = |source: &str| json::read(source).err().unwrap();
    assert_eq!(wrong("{\n\"a\": 1,\n\"a\": 2}"), "line 3: 'a' is given twice");
    assert_eq!(wrong("[1, 2"), "line 1: a comma or ']' belongs here");
    assert_eq!(wrong("\n\"a"), "line 2: a text has no end");
    assert_eq!(wrong("[1] 2"), "line 1: something follows the value");
    assert_eq!(wrong(r#""\ud83d""#), "line 1: half a character");
    assert_eq!(wrong(&"[".repeat(5000)), "line 1: nested too deeply");
    for bad in ["", "{", "{a: 1}", "[1,]", "tru", "\"\\x\"", "\"\\u12g4\""] {
        assert!(json::read(bad).is_err(), "{bad}");
    }
}

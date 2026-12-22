//! The rules of scoring, and simple systems on the real answers, to show that the scores tell good
//! from bad.

// ce: carries out VER-SCORER

use super::{ROOT, gold, one};
use crate::json::{self, Value, object, text};
use crate::read::{Answer, Due, Found, FoundName, Name, Prediction, Reference, prediction};
use crate::report::{as_json, scorecard};
use crate::score::{
    Card, ItemScore, Share, due_matches, form, printed_label, same_person, score_all, score_items,
    score_names, share,
};
use crate::sound::perfect;
use crate::text::Plain;

const RAW: &str = "Ann: The sync keeps failing every night and nobody notices until morning. \
                   Ann: Exporting a report takes twenty clicks and I always lose my filters. \
                   Ann: Honestly the dashboard colors are fine, no complaints there at all.";

fn answer(id: &str, evidence: &str, required: bool) -> Answer {
    Answer {
        id: String::from(id),
        description: String::from(id),
        evidence: vec![String::from(evidence)],
        required,
        owner: Vec::new(),
        due: None,
    }
}

fn three() -> Vec<Answer> {
    vec![
        answer("sync", "The sync keeps failing every night", true),
        answer("export", "Exporting a report takes twenty clicks", true),
        answer("colors", "the dashboard colors are fine", false),
    ]
}

fn quoting(quotes: &[&str]) -> Found {
    let quotes = quotes.iter().map(|q| String::from(*q)).collect();
    Found { text: String::from("x"), quotes, ..Found::default() }
}

fn scored(answers: &[Answer], found: &[Found]) -> ItemScore {
    score_items(&Plain::new(RAW), answers, found, false)
}

/// A share in thousandths; the figures here are all exact in them.
fn thousandths(share: Option<Share>) -> Option<usize> {
    share.map(|s| s.times(1000))
}

#[test]
fn all_and_nothing() {
    let found = [
        quoting(&["sync keeps failing every night"]),
        quoting(&["takes twenty clicks and I always"]),
    ];
    let c = scored(&three(), &found).counts;
    for figure in [c.recall(), c.precision(), c.f1(), c.grounded()] {
        assert_eq!(thousandths(figure), Some(1000));
    }
    let nothing = scored(&three(), &[]);
    let c = &nothing.counts;
    assert_eq!((thousandths(c.recall()), c.precision()), (Some(0), None));
    assert_eq!((thousandths(c.f1()), c.grounded()), (Some(0), None));
    let missed: Vec<&str> = nothing.missed.iter().map(|m| m.0.as_str()).collect();
    assert_eq!(missed, ["sync", "export"]);
}

#[test]
fn each_fault_is_counted_as_what_it_is() {
    let found = [
        quoting(&["The sync keeps failing every night"]), // the answer
        quoting(&["nobody notices until morning", "keeps failing every night and"]), // the same again
        quoting(&["the dashboard colors are fine"]), // not required, but right
        quoting(&["the sync is unreliable and slow"]), // nobody said that
        quoting(&["I always lose my filters"]),      // said, but no answer
    ];
    let c = scored(&three(), &found).counts;
    assert_eq!((c.required_hit, c.optional_hit), (1, 1));
    assert_eq!((c.duplicates, c.ungrounded, c.unsupported), (1, 1, 1));
    assert_eq!(thousandths(c.recall()), Some(500));
    assert_eq!(thousandths(c.precision()), Some(600));
    assert_eq!(thousandths(c.grounded()), Some(800));
    assert_eq!(thousandths(c.f1()), Some(545)); // 6/11
}

#[test]
fn one_prediction_gets_credit_for_one_answer() {
    let whole = "The sync keeps failing every night and nobody notices until morning. \
                 Ann: Exporting a report takes twenty clicks";
    let score = scored(&three(), &[quoting(&[whole])]);
    assert_eq!(score.counts.required_hit, 1);
    // It shares more with the longer evidence, and belongs to that.
    assert_eq!(score.judged[0].answer.as_deref(), Some("export"));
}

#[test]
fn a_quotable_line_is_its_own_quote() {
    let line = || {
        let text = String::from("Exporting a report takes twenty clicks");
        [Found { text, ..Found::default() }]
    };
    let c = score_items(&Plain::new(RAW), &three(), &line(), true).counts;
    assert_eq!((c.required_hit, c.ungrounded), (1, 0));
    let c = scored(&three(), &line()).counts;
    assert_eq!((c.required_hit, c.ungrounded), (0, 1));
}

#[test]
fn owner_and_date_are_checked_where_the_item_is_right() {
    let mut a = answer("a", "The sync keeps failing every night", true);
    a.owner = vec![String::from("Ann"), String::from("Ann Lee")];
    a.due = Some(due("2026-03-27", &["march 27"]));
    let answers = [a];
    let with = |owner: &str, due: &str| {
        let mut item = quoting(&["sync keeps failing every night"]);
        item.owner = Some(String::from(owner));
        item.due = Some(String::from(due));
        let c = scored(&answers, &[item]).counts;
        assert_eq!((c.owner_checked, c.due_checked), (1, 1));
        (c.owner_correct, c.due_correct)
    };
    assert_eq!(with("ann lee", "Friday, March 27th"), (1, 1));
    assert_eq!(with("Bob", "2026-03-28"), (0, 0));
}

#[test]
fn people_are_the_same_by_name_or_first_name() {
    for (said, name, same) in [
        ("Ravi", "Ravi Okafor", true),
        ("Ravi Okafor", "ravi", true),
        ("ravi okafor", "Ravi Okafor", true),
        ("Priya Nandan", "Priya Nair", false),
        ("Speaker 2", "Speaker 1", false),
        ("Speaker 1", "Speaker 1", true),
        ("Speaker", "Speaker 1", false),
        ("", "Ann", false),
    ] {
        assert_eq!(same_person(Some(said), name), same, "{said} and {name}");
    }
    assert!(!same_person(None, "Ann"));
}

fn due(date: &str, aliases: &[&str]) -> Due {
    Due { date: String::from(date), aliases: aliases.iter().map(|a| String::from(*a)).collect() }
}

#[test]
fn a_date_is_right_in_figures_or_in_words() {
    let due = due("2026-03-19", &["thursday", "march 19"]);
    for (said, right) in [
        ("2026-03-19", true),
        ("by 2026-03-19, at noon", true),
        ("Thursday", true),
        ("this Thursday (Mar 19)", true),
        ("March 19th", true),
        ("2026-03-20", false),
        ("Thursday 2026-03-20", false),
        ("2026-13-45, Thursday", false),
        ("next week", false),
        ("March 195th", false),
        ("", false),
    ] {
        assert_eq!(due_matches(Some(said), &due), right, "{said}");
    }
    assert!(!due_matches(None, &due));
}

#[test]
fn shares_go_to_the_nearest_and_halves_to_the_even() {
    let tenths = |part, whole| share(part, whole).unwrap().times(1000);
    assert_eq!((tenths(1, 3), tenths(2, 3)), (333, 667));
    assert_eq!((tenths(1, 16), tenths(3, 16)), (62, 188)); // 6.25 and 18.75 percent
    assert_eq!((tenths(0, 7), tenths(7, 7)), (0, 1000));
    assert_eq!(share(0, 0), None);
}

#[test]
fn a_label_is_short_and_followed_by_a_space() {
    assert_eq!(printed_label("Room Mic: hello"), "Room Mic");
    assert_eq!(printed_label("Ann:hello"), "");
    assert_eq!(printed_label("no label here"), "");
    assert_eq!(printed_label(": hello"), "");
    assert_eq!(printed_label(&format!("{}: hello", "x".repeat(41))), "");
}

// ---- names ------------------------------------------------------------------------------------

fn name(id: &str, canonical: &str, forms: &[&str]) -> Name {
    Name {
        id: String::from(id),
        canonical: String::from(canonical),
        kind: String::from("org"),
        forms: forms.iter().map(|f| String::from(*f)).collect(),
        required: true,
    }
}

fn group(name: &str, mentions: &[&str]) -> FoundName {
    let mentions = mentions.iter().map(|m| String::from(*m)).collect();
    FoundName { name: String::from(name), mentions }
}

#[test]
fn a_possessive_is_the_same_form() {
    assert_eq!((form("Acme's"), form("ACME\u{2019}S plan")), ("acme".into(), "acme plan".into()));
    assert_eq!(form("it'sy"), "itsy");
}

#[test]
fn names_split_merged_and_missed() {
    let answers = [
        name("acme", "Acme Corp", &["Acme Corp", "Acme"]),
        name("ll", "Ledgerline", &["Ledgerline"]),
    ];
    let good = score_names(&answers, &[group("Acme Corp", &["Acme's"]), group("Ledgerline", &[])]);
    assert_eq!((good.found(), good.required(), good.covered(), good.forms()), (2, 2, 3, 3));
    assert_eq!((good.splits(), good.merges.len(), good.extras.len()), (0, 0, 0));
    let split = score_names(
        &answers,
        &[group("Acme Corp", &[]), group("Acme", &[]), group("Ledgerline", &[])],
    );
    assert_eq!(split.splits(), 1);
    let merged = score_names(&answers, &[group("Ledgerline", &["Acme Corp"])]);
    assert_eq!(merged.merges.len(), 1);
    let missed = score_names(&answers, &[group("Acme Corp", &[]), group("Ledgerline", &["x"])]);
    assert_eq!((missed.covered(), missed.forms()), (2, 3));
    assert_eq!(missed.names[0].missed, ["acme"]);
    let extra = score_names(&answers, &[group("Contoso", &[])]);
    assert_eq!((extra.found(), extra.extras), (0, vec![String::from("Contoso")]));
}

// ---- the real answers -------------------------------------------------------------------------

/// The scorecard of a made-up system, from what it would write for each conversation.
fn card(gold: &[Reference], system: impl Fn(&Reference) -> Value) -> Card {
    let found: Vec<Option<Prediction>> =
        gold.iter().map(|g| Some(prediction(&system(g)).unwrap())).collect();
    score_all(gold, &found, ROOT).unwrap()
}

fn nothing() -> Value {
    object(Vec::new())
}

fn speakers(g: &Reference, who: impl Fn(usize, &str) -> String) -> Value {
    match &g.speakers {
        None => nothing(),
        Some(lines) => {
            let said = lines.iter().map(|(n, name)| (format!("{n}"), text(&who(*n, name))));
            object(vec![("speakers", Value::Object(said.collect()))])
        }
    }
}

#[test]
fn a_perfect_system_gets_full_marks() {
    let gold = gold();
    let card = card(&gold, perfect);
    for counts in card.items.iter().flatten().flatten() {
        assert_eq!(counts.required_hit, counts.required);
        assert_eq!((counts.supported, counts.duplicates), (counts.predicted, 0));
        assert_eq!(counts.owner_correct, counts.owner_checked);
        assert_eq!(counts.due_correct, counts.due_checked);
    }
    let s = card.speakers().unwrap();
    assert_eq!((s.lines, s.right, s.shared, s.shared_right), (82, 82, 34, 34));
    assert!(!card.same_names.is_empty() && card.same_names.iter().all(|row| row.same));
    assert!(card.missing().is_empty());
}

#[test]
fn a_missing_prediction_gets_nothing_and_is_named() {
    let gold = gold();
    let none: Vec<Option<Prediction>> = gold.iter().map(|_| None).collect();
    let card = score_all(&gold, &none, ROOT).unwrap();
    assert_eq!(card.missing().len(), gold.len());
    let all = &card.items[0].as_ref().unwrap()[3];
    assert_eq!(thousandths(all.recall()), Some(0));
    assert!(scorecard(&card, false).contains("no prediction file for: focus_group_mixed, "));
}

/// Who never tells the voices on the room's microphone apart gets the easy lines right and every
/// shared one wrong. Mapped to the one best person, that is right for Denise's 12 of 34 lines.
#[test]
fn keeping_the_printed_labels_fails_the_shared_microphone() {
    let gold = gold();
    let card = card(&gold, |g| {
        let raw = g.text(ROOT).unwrap();
        let lines: Vec<&str> = raw.lines().collect();
        speakers(g, |n, _| String::from(lines[n - 1].split(':').next().unwrap()))
    });
    let s = card.speakers().unwrap();
    assert_eq!((s.shared, s.shared_right, s.shared_split), (34, 0, 12));
    assert_eq!((s.lines, s.right), (82, 82 - 34));
}

#[test]
fn telling_voices_apart_without_names_gets_credit_for_that() {
    let gold = gold();
    let card = card(&gold, |g| {
        speakers(g, |_, name| {
            String::from(match name {
                "Marcus" => "Voice A",
                "Denise" => "Voice B",
                "Carlos" => "Voice C",
                other => other,
            })
        })
    });
    let s = card.speakers().unwrap();
    assert_eq!((s.shared_right, s.shared_split), (0, 34));
}

/// Taking every sentence for a pain point finds most of them, and is mostly noise. That is what
/// precision is for.
#[test]
fn every_sentence_as_a_pain_point_finds_much_and_is_mostly_wrong() {
    let gold = gold();
    let card = card(&gold, |g| {
        if g.items[0].is_none() {
            return nothing();
        }
        let raw = g.text(ROOT).unwrap();
        let sentences = raw.split_inclusive(['.', '?', '!']).map(str::trim);
        let sentences = sentences.filter(|s| s.split_whitespace().count() >= 3);
        let items = sentences
            .map(|s| object(vec![("text", text(s)), ("quotes", Value::List(vec![text(s)]))]));
        object(vec![("persona", object(vec![("pain_points", Value::List(items.collect()))]))])
    });
    let pains = &card.items[0].as_ref().unwrap()[1];
    assert!(thousandths(pains.recall()).unwrap() >= 800);
    assert!(thousandths(pains.precision()).unwrap() < 250);
}

#[test]
fn a_name_in_other_letters_is_not_the_same_in_every_file() {
    let gold = gold();
    let card = card(&gold, |g| {
        let named = g.names.iter().flatten().map(|n| {
            let mentions = n.forms.iter().map(|f| text(f)).collect();
            object(vec![("name", text(&n.forms[0])), ("mentions", Value::List(mentions))])
        });
        object(vec![("entities", Value::List(named.collect()))])
    });
    let acme = card.same_names.iter().find(|row| row.id == "acme-corp").unwrap();
    assert!(!acme.same);
    let review = acme.names.iter().find(|n| n.0 == "stakeholder_review_mixed").unwrap();
    assert_eq!(review.1.as_deref(), Some("acme corp"));
}

#[test]
fn the_scorecard_says_what_went_wrong() {
    let gold = gold();
    let at = one(&gold, "team_meeting_mature");
    let card = card(&gold, |g| {
        let mut said = perfect(g);
        if g.stem() == gold[at].stem() {
            said = json::read(
                r#"{"system": "s", "meeting_minutes": {"decisions": [
                    {"text": "made up", "quotes": ["nobody ever said this", "too short"]}]}}"#,
            )
            .unwrap();
        }
        said
    });
    let said = scorecard(&card, true);
    for line in [
        "Extraction quality: 5 transcripts, system: oracle (the gold answers), s",
        "== team_meeting_mature.txt",
        "   not attempted: entities",
        "   UNGROUNDED meeting_minutes.decisions: \"made up\"",
        "   quotes     meeting_minutes.decisions: 1 not_found, 1 too_short",
        "   ENTITY     missing ledgerline",
    ] {
        assert!(said.lines().any(|l| l == line), "{line}\nnot in\n{said}");
    }
    let written = as_json(&card).write();
    let read = json::read(&written).unwrap();
    let file = read.get("transcripts").unwrap().get("team_meeting_mature").unwrap();
    let decisions = file.get("meeting_minutes").unwrap().get("decisions").unwrap();
    assert_eq!(decisions.get("recall"), Some(&Value::Number(String::from("0.0000"))));
}

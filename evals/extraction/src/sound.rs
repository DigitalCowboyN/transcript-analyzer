//! Checks the reference answers against their conversations, and writes perfect predictions from
//! them.

use crate::json::{Value, object, text};
use crate::read::{Answer, Name, Reference, SECTIONS};
use crate::score::{collide, evidence, front_matter, printed_label, stands_in};
use crate::text::{Plain, Status, locate};
use std::fs;

// ce: implements EL-GCHECK
// ce: entrance of IF-SOUND
/// What makes the answers untrustworthy; nothing if they are sound.
pub fn check(gold: &[Reference], root: &str) -> Result<Vec<String>, String> {
    let mut problems = Vec::new();
    let mut called: Vec<(&Name, &str)> = Vec::new(); // each name as first given, and its file
    for g in gold {
        if fs::metadata(format!("{root}/{}", g.transcript)).is_err() {
            problems.push(format!("{}: transcript {} not found", g.file(), g.transcript));
            continue;
        }
        let raw = g.text(root)?;
        let transcript = Plain::new(&raw);
        for (n, (section, kinds)) in SECTIONS.iter().enumerate() {
            for (answers, kind) in g.items[n].iter().flatten().zip(kinds) {
                let at = format!("{} {section}.{kind}", g.file());
                check_items(&transcript, answers, &at, &mut problems);
            }
        }
        if let Some(speakers) = &g.speakers {
            check_speakers(&raw, speakers, g.file(), &mut problems);
        }
        if let Some(names) = &g.names {
            twice(names.iter().map(|n| &n.id), &format!("{} entities", g.file()), &mut problems);
            for name in names {
                let at = format!("{} entities.{}", g.file(), name.id);
                for form in name.forms.iter().filter(|form| !stands_in(form, &raw)) {
                    let said = "not in the transcript in just these letters";
                    problems.push(format!("{at}: surface form \"{form}\" {said}"));
                }
                match called.iter().find(|c| c.0.id == name.id) {
                    None => called.push((name, g.file())),
                    Some((first, file)) if first.canonical != name.canonical => {
                        let (here, there) = (&name.canonical, &first.canonical);
                        problems.push(format!("{at}: \"{here}\" here, but \"{there}\" in {file}"));
                    }
                    Some(_) => {}
                }
            }
        }
    }
    Ok(problems)
}

fn twice<'a>(ids: impl Iterator<Item = &'a String>, at: &str, problems: &mut Vec<String>) {
    let mut ids: Vec<&String> = ids.collect();
    ids.sort();
    let mut last = None;
    for pair in ids.windows(2) {
        if pair[0] == pair[1] && last != Some(pair[0]) {
            problems.push(format!("{at}: duplicate id {}", pair[0]));
            last = Some(pair[0]);
        }
    }
}

fn check_items(transcript: &Plain, answers: &[Answer], at: &str, problems: &mut Vec<String>) {
    twice(answers.iter().map(|a| &a.id), at, problems);
    for answer in answers {
        if answer.evidence.is_empty() {
            problems.push(format!("{at}.{}: no evidence", answer.id));
        }
        for quote in &answer.evidence {
            let status = locate(transcript, quote).status;
            if status != Status::Located {
                let (id, status) = (&answer.id, status.name());
                let start: String = quote.chars().take(70).collect();
                problems.push(format!("{at}.{id}: evidence {status}: \"{start}\""));
            }
        }
    }
    let spans: Vec<_> = answers.iter().map(|a| evidence(transcript, a)).collect();
    for (n, a) in answers.iter().enumerate() {
        for (m, b) in answers.iter().enumerate().skip(n + 1) {
            if collide(&spans[n], &spans[m]) {
                let said = "overlaps, so a match could mean either";
                problems.push(format!("{at}: evidence of {} and {} {said}", a.id, b.id));
            }
        }
    }
}

fn check_speakers(raw: &str, speakers: &[(usize, String)], file: &str, problems: &mut Vec<String>) {
    let lines: Vec<&str> = raw.lines().collect();
    let start = front_matter(&lines);
    for (line, _) in speakers {
        if *line <= start || *line > lines.len() {
            problems.push(format!("{file} speakers: line {line} is outside the conversation"));
        } else if printed_label(lines[*line - 1]).is_empty() {
            problems.push(format!("{file} speakers: line {line} has no speaker label"));
        }
    }
    for (n, text) in lines.iter().enumerate().skip(start) {
        let line = n + 1;
        if !printed_label(text).is_empty() && !speakers.iter().any(|s| s.0 == line) {
            problems.push(format!("{file} speakers: labeled line {line} has no speaker"));
        }
    }
}

// ---- perfect predictions ----------------------------------------------------------------------

fn texts(items: &[String]) -> Value {
    Value::List(items.iter().map(|item| text(item)).collect())
}

fn perfect_item(answer: &Answer) -> Value {
    let mut out = vec![("text", text(&answer.description)), ("quotes", texts(&answer.evidence))];
    if let Some(owner) = answer.owner.first() {
        out.push(("owner", text(owner)));
    }
    if let Some(due) = &answer.due {
        out.push(("due", text(&due.date)));
    }
    object(out)
}

/// A perfect prediction, made from the answers: an example of the format, and a test of the scorer,
/// which has to give it full marks.
pub fn perfect(gold: &Reference) -> Value {
    let mut out =
        vec![("transcript", text(gold.file())), ("system", text("oracle (the gold answers)"))];
    for (n, (section, kinds)) in SECTIONS.iter().enumerate() {
        if let Some(answers) = &gold.items[n] {
            let listed = kinds.iter().zip(answers).map(|(kind, items)| {
                (*kind, Value::List(items.iter().map(perfect_item).collect()))
            });
            out.push((*section, object(listed.collect())));
        }
    }
    if let Some(speakers) = &gold.speakers {
        let lines = speakers.iter().map(|(line, who)| (format!("{line}"), text(who)));
        out.push(("speakers", Value::Object(lines.collect())));
    }
    if let Some(names) = &gold.names {
        let listed = names.iter().map(|name| {
            object(vec![
                ("name", text(&name.canonical)),
                ("type", text(&name.kind)),
                ("mentions", texts(&name.forms)),
            ])
        });
        out.push(("entities", Value::List(listed.collect())));
    }
    object(out)
}

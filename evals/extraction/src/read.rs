//! Reads the reference answers and a system's predictions.
//!
//! Answers are read strictly: an unknown name is an error, so a slip of the pen cannot silently
//! drop an answer. Predictions are read leniently: a system may keep names of its own beside the
//! ones scored here, and only what is scored has to have the right form.

use crate::folder;
use crate::json::{self, Value};
use std::fs;

/// The two sections that hold items, each with its types.
pub const SECTIONS: [(&str, [&str; 3]); 2] = [
    ("persona", ["goals", "pain_points", "quotable_lines"]),
    ("meeting_minutes", ["decisions", "action_items", "objectives"]),
];

pub struct Due {
    pub date: String, // YYYY-MM-DD
    pub aliases: Vec<String>,
}

pub struct Answer {
    pub id: String,
    pub description: String,
    pub evidence: Vec<String>,
    pub required: bool,
    pub owner: Vec<String>, // the names accepted; the first is the one to show
    pub due: Option<Due>,
}

pub struct Name {
    pub id: String, // the same in every file, for the check that a name stays one
    pub canonical: String,
    pub kind: String,
    pub forms: Vec<String>, // as they stand in this conversation
    pub required: bool,
}

/// The items of a section, by type in the order of `SECTIONS`, or none if it has no such section.
pub type Items<T> = Option<[Vec<T>; 3]>;

// ce: implements DA-ANSREF
pub struct Reference {
    pub transcript: String, // from the root of the repository
    pub items: [Items<Answer>; 2],
    pub speakers: Option<Vec<(usize, String)>>, // line, counted from 1, and who says it
    pub names: Option<Vec<Name>>,
}

impl Reference {
    pub fn file(&self) -> &str {
        self.transcript.rsplit('/').next().unwrap_or("")
    }

    /// The file's name without its ending, by which predictions are matched.
    pub fn stem(&self) -> &str {
        let file = self.file();
        file.rsplit_once('.').map_or(file, |parts| parts.0)
    }

    pub fn text(&self, root: &str) -> Result<String, String> {
        read_file(&format!("{root}/{}", self.transcript))
    }
}

#[derive(Default)]
pub struct Found {
    pub text: String,
    pub quotes: Vec<String>, // in the words of the conversation
    pub owner: Option<String>,
    pub due: Option<String>, // a date as YYYY-MM-DD, or in words
}

pub struct FoundName {
    pub name: String,
    pub mentions: Vec<String>,
}

// ce: implements DA-PREDDOC
/// What a system found in one conversation. A missing section means it did not try.
#[derive(Default)]
pub struct Prediction {
    pub system: Option<String>,
    pub items: [Items<Found>; 2],
    pub speakers: Option<Vec<(usize, String)>>,
    pub names: Option<Vec<FoundName>>,
}

pub fn read_file(path: &str) -> Result<String, String> {
    fs::read_to_string(path).map_err(|e| format!("{path}: {e}"))
}

// ce: implements EL-GOLD
// ce: entrance of IF-ANSWERS
/// Every file of answers in a folder, in order of name.
pub fn answers(folder: &str) -> Result<Vec<Reference>, String> {
    let mut out = Vec::new();
    for name in folder::files(folder, ".json") {
        let path = format!("{folder}/{name}");
        let value = json::read(&read_file(&path)?).map_err(|e| format!("{path}: {e}"))?;
        out.push(reference(&value).map_err(|e| format!("{path}: {e}"))?);
    }
    if out.is_empty() {
        return Err(format!("{folder}: no reference answers there"));
    }
    Ok(out)
}

// ce: implements EL-SCORER
// ce: receives IF-PREDS
/// The prediction for each file of answers, or none where the folder has no file for it.
pub fn predictions(folder: &str, gold: &[Reference]) -> Result<Vec<Option<Prediction>>, String> {
    let mut out = Vec::new();
    for g in gold {
        let path = format!("{folder}/{}.json", g.stem());
        if fs::metadata(&path).is_err() {
            out.push(None);
            continue;
        }
        let value = json::read(&read_file(&path)?).map_err(|e| format!("{path}: {e}"))?;
        out.push(Some(prediction(&value).map_err(|e| format!("{path}: {e}"))?));
    }
    Ok(out)
}

// ---- answers ----------------------------------------------------------------------------------

pub fn reference(value: &Value) -> Result<Reference, String> {
    only(
        value,
        "",
        &["transcript", "notes", "persona", "meeting_minutes", "speakers", "entities"],
    )?;
    let names = match given(value, "entities") {
        None => None,
        Some(list) => Some(each(list, "entities", name)?),
    };
    let speakers = match given(value, "speakers") {
        None => None,
        Some(held) => {
            only(held, "speakers", &["lines"])?;
            Some(lines(needed(held, "speakers", "lines")?, "speakers.lines")?)
        }
    };
    Ok(Reference {
        transcript: text(value, "", "transcript")?,
        items: [section(value, 0)?, section(value, 1)?],
        speakers,
        names,
    })
}

fn section(value: &Value, number: usize) -> Result<Items<Answer>, String> {
    let (at, kinds) = SECTIONS[number];
    let held = match given(value, at) {
        None => return Ok(None),
        Some(held) => held,
    };
    let mut known = kinds.to_vec();
    if number == 0 {
        known.push("subject");
    }
    only(held, at, &known)?;
    items(held, at, kinds, answer).map(Some)
}

fn answer(value: &Value, at: &str) -> Result<Answer, String> {
    only(value, at, &["id", "description", "evidence", "required", "owner", "due"])?;
    let due = match given(value, "due") {
        None => None,
        Some(held) => {
            let at = format!("{at}.due");
            only(held, &at, &["date", "aliases"])?;
            let date = text(held, &at, "date")?;
            if !is_date(&date) {
                return Err(format!("{at}.date: '{date}' is no date; write YYYY-MM-DD"));
            }
            Some(Due { date, aliases: texts(held, &at, "aliases")? })
        }
    };
    needed(value, at, "evidence")?;
    Ok(Answer {
        id: text(value, at, "id")?,
        description: text(value, at, "description")?,
        evidence: texts(value, at, "evidence")?,
        required: required(value, at)?,
        owner: texts(value, at, "owner")?,
        due,
    })
}

fn name(value: &Value, at: &str) -> Result<Name, String> {
    only(value, at, &["id", "canonical", "type", "surface_forms", "required"])?;
    needed(value, at, "surface_forms")?;
    Ok(Name {
        id: text(value, at, "id")?,
        canonical: text(value, at, "canonical")?,
        kind: text(value, at, "type")?,
        forms: texts(value, at, "surface_forms")?,
        required: required(value, at)?,
    })
}

// ---- predictions ------------------------------------------------------------------------------

pub fn prediction(value: &Value) -> Result<Prediction, String> {
    if !matches!(value, Value::Object(_)) {
        return Err(String::from("an object belongs here"));
    }
    let mut sections = [None, None];
    for (number, (at, kinds)) in SECTIONS.into_iter().enumerate() {
        if let Some(held) = given(value, at) {
            sections[number] = Some(items(held, at, kinds, found)?);
        }
    }
    Ok(Prediction {
        system: maybe(value, "", "system")?,
        items: sections,
        speakers: match given(value, "speakers") {
            None => None,
            Some(held) => Some(lines(held, "speakers")?),
        },
        names: match given(value, "entities") {
            None => None,
            Some(held) => Some(each(held, "entities", found_name)?),
        },
    })
}

fn found(value: &Value, at: &str) -> Result<Found, String> {
    Ok(Found {
        text: maybe(value, at, "text")?.unwrap_or_default(),
        quotes: texts(value, at, "quotes")?,
        owner: maybe(value, at, "owner")?,
        due: maybe(value, at, "due")?,
    })
}

fn found_name(value: &Value, at: &str) -> Result<FoundName, String> {
    Ok(FoundName { name: text(value, at, "name")?, mentions: texts(value, at, "mentions")? })
}

// ---- the parts of both ------------------------------------------------------------------------

fn place(at: &str, key: &str) -> String {
    if at.is_empty() { String::from(key) } else { format!("{at}.{key}") }
}

/// What stands under a name; null counts as nothing.
fn given<'a>(value: &'a Value, key: &str) -> Option<&'a Value> {
    value.get(key).filter(|v| **v != Value::Null)
}

fn needed<'a>(value: &'a Value, at: &str, key: &str) -> Result<&'a Value, String> {
    given(value, key).ok_or_else(|| format!("{}: missing", place(at, key)))
}

fn only(value: &Value, at: &str, known: &[&str]) -> Result<(), String> {
    if !matches!(value, Value::Object(_)) {
        return Err(format!("{at}: an object belongs here"));
    }
    for (key, _) in value.entries() {
        if !known.contains(&key.as_str()) {
            return Err(format!("{}: unknown; known are {}", place(at, key), known.join(", ")));
        }
    }
    Ok(())
}

fn text(value: &Value, at: &str, key: &str) -> Result<String, String> {
    needed(value, at, key)?;
    Ok(maybe(value, at, key)?.unwrap_or_default())
}

fn maybe(value: &Value, at: &str, key: &str) -> Result<Option<String>, String> {
    match given(value, key) {
        None => Ok(None),
        Some(Value::Text(text)) => Ok(Some(text.clone())),
        Some(_) => Err(format!("{}: a text belongs here", place(at, key))),
    }
}

fn texts(value: &Value, at: &str, key: &str) -> Result<Vec<String>, String> {
    let held = match given(value, key) {
        None => return Ok(Vec::new()),
        Some(held) => held,
    };
    each(held, &place(at, key), |item, at| match item {
        Value::Text(text) => Ok(text.clone()),
        _ => Err(format!("{at}: a text belongs here")),
    })
}

fn required(value: &Value, at: &str) -> Result<bool, String> {
    match given(value, "required") {
        None => Ok(true),
        Some(Value::Bool(said)) => Ok(*said),
        Some(_) => Err(format!("{at}.required: true or false belongs here")),
    }
}

fn each<T, F: Fn(&Value, &str) -> Result<T, String>>(
    held: &Value,
    at: &str,
    read: F,
) -> Result<Vec<T>, String> {
    if !matches!(held, Value::List(_)) {
        return Err(format!("{at}: a list belongs here"));
    }
    let mut out = Vec::new();
    for (n, item) in held.list().iter().enumerate() {
        out.push(read(item, &format!("{at}[{n}]"))?);
    }
    Ok(out)
}

fn items<T, F: Fn(&Value, &str) -> Result<T, String>>(
    held: &Value,
    at: &str,
    kinds: [&str; 3],
    read: F,
) -> Result<[Vec<T>; 3], String> {
    let of = |kind: &str| match given(held, kind) {
        None => Ok(Vec::new()),
        Some(list) => each(list, &place(at, kind), &read),
    };
    Ok([of(kinds[0])?, of(kinds[1])?, of(kinds[2])?])
}

fn lines(held: &Value, at: &str) -> Result<Vec<(usize, String)>, String> {
    if !matches!(held, Value::Object(_)) {
        return Err(format!("{at}: an object belongs here, from line to speaker"));
    }
    let mut out: Vec<(usize, String)> = Vec::new();
    for (key, value) in held.entries() {
        let line = key.parse().map_err(|_| format!("{at}: '{key}' is no line number"))?;
        let who = value.text().ok_or_else(|| format!("{at}.{key}: a text belongs here"))?;
        out.push((line, String::from(who)));
    }
    out.sort_by_key(|entry| entry.0);
    Ok(out)
}

/// Whether a text is a day of the calendar, as YYYY-MM-DD.
pub fn is_date(text: &str) -> bool {
    let bytes = text.as_bytes();
    if bytes.len() != 10 || bytes[4] != b'-' || bytes[7] != b'-' {
        return false;
    }
    let number = |from: usize, to: usize| {
        bytes[from..to].iter().try_fold(0usize, |sum, b| {
            b.is_ascii_digit().then(|| sum * 10 + usize::from(*b - b'0'))
        })
    };
    let (Some(year), Some(month), Some(day)) = (number(0, 4), number(5, 7), number(8, 10)) else {
        return false;
    };
    let leap = year % 4 == 0 && (year % 100 != 0 || year % 400 == 0);
    let days = match month {
        2 if leap => 29,
        2 => 28,
        4 | 6 | 9 | 11 => 30,
        1..=12 => 31,
        _ => 0,
    };
    year > 0 && day > 0 && day <= days
}

//! Writes a scorecard, as text for people and as JSON for programs.

// ce: implements EL-SCORER

use crate::json::{Value, number, object, text};
use crate::read::SECTIONS;
use crate::score::{
    Card, Counts, FileScore, ItemScore, NamesScore, Share, SpeakerScore, Verdict, lost_quotes,
    share,
};
use crate::text::STATUSES;

const LISTED: usize = 15; // wrong speakers listed for one file

fn percent(share: Option<Share>) -> String {
    match share {
        None => String::from("  —  "),
        Some(share) => {
            let tenths = share.times(1000);
            format!("{:>5}", format!("{}.{}", tenths / 10, tenths % 10))
        }
    }
}

fn of(part: usize, whole: usize) -> String {
    if whole == 0 { String::from("—") } else { format!("{part}/{whole}") }
}

fn quoted(said: Option<&str>) -> String {
    match said {
        None => String::from("nothing"),
        Some(said) => format!("\"{said}\""),
    }
}

/// The scorecard as text; with `detail`, every miss and bad prediction too.
pub fn scorecard(card: &Card, detail: bool) -> String {
    let mut out = Vec::new();
    let systems = card.systems.join(", ");
    let systems = if systems.is_empty() { "(unnamed)" } else { &systems };
    out.push(format!("Extraction quality: {} transcripts, system: {systems}", card.files.len()));
    let missing = card.missing();
    if !missing.is_empty() {
        out.push(format!("  no prediction file for: {} (scored as empty)", missing.join(", ")));
    }
    out.push(String::new());
    for (n, (section, kinds)) in SECTIONS.iter().enumerate() {
        if let Some(counts) = &card.items[n] {
            out.push(section.replace('_', " "));
            out.push(format!("  {:18} recall  precis     F1  ground   items  notes", ""));
            for (counts, kind) in counts.iter().zip(kinds.iter().chain(&["all"])) {
                out.push(item_row(kind, counts));
            }
            out.push(String::new());
        }
    }
    if let Some(s) = card.speakers() {
        let (all, person) = (percent(share(s.right, s.lines)), share(s.shared_right, s.shared));
        let (person, split) = (percent(person), percent(share(s.shared_split, s.shared)));
        out.push(String::from("speakers"));
        out.push(format!("  all lines named correctly        {all}   ({} lines)", s.lines));
        out.push(format!("  shared-mic lines, right person   {person}   ({} lines)", s.shared));
        out.push(format!("  shared-mic lines, right split    {split}   (names ignored)"));
        out.push(String::new());
    }
    if card.files.iter().any(|f| f.names.is_some()) {
        let found = share(card.names(NamesScore::found), card.names(NamesScore::required));
        let forms = share(card.names(NamesScore::covered), card.names(NamesScore::forms));
        let (splits, merges) = (card.names(NamesScore::splits), card.names(|n| n.merges.len()));
        let same = card.same_names.iter().filter(|row| row.same).count();
        out.push(String::from("entities"));
        out.push(format!("  required entities found          {}", percent(found)));
        out.push(format!("  surface forms in the right one   {}", percent(forms)));
        out.push(format!("  splits {splits}, merges {merges}"));
        out.push(format!("  same name in every file          {}", of(same, card.same_names.len())));
        for row in card.same_names.iter().filter(|row| !row.same) {
            let names = row.names.iter().map(|n| format!("{}={}", n.0, quoted(n.1.as_deref())));
            out.push(format!("    {}: {}", row.id, names.collect::<Vec<String>>().join(", ")));
        }
        out.push(String::new());
    }
    out.push(String::from(
        "recall = required gold items found; precision = predictions that match any gold item;",
    ));
    out.push(String::from("ground = predictions with a quote found verbatim in the transcript."));
    if detail {
        out.push(String::new());
        for file in &card.files {
            details(file, &mut out);
        }
    }
    let mut out = out.join("\n");
    out.push('\n');
    out
}

fn item_row(kind: &str, c: &Counts) -> String {
    let mut notes = Vec::new();
    if c.optional_hit > 0 {
        notes.push(format!("+{} optional", c.optional_hit));
    }
    if c.duplicates > 0 {
        notes.push(format!("{} dup", c.duplicates));
    }
    if c.owner_checked > 0 {
        notes.push(format!("owner {}", of(c.owner_correct, c.owner_checked)));
    }
    if c.due_checked > 0 {
        notes.push(format!("due {}", of(c.due_correct, c.due_checked)));
    }
    let recall = percent(c.recall());
    let precision = percent(c.precision());
    let (f1, grounded) = (percent(c.f1()), percent(c.grounded()));
    let label = format!("  {kind}");
    let hit = format!("{:>2}/{:<2} {:>3}p", c.required_hit, c.required, c.predicted);
    let notes = notes.join(", ");
    format!("{label:20}{recall:>7}{precision:>8}{f1:>7}{grounded:>8}   {hit}  {notes}")
}

fn details(file: &FileScore, out: &mut Vec<String>) {
    let missing = if file.predicted { "" } else { " (no prediction file)" };
    out.push(format!("== {}{missing}", file.file));
    if !file.not_tried.is_empty() {
        out.push(format!("   not attempted: {}", file.not_tried.join(", ")));
    }
    for (n, (section, kinds)) in SECTIONS.iter().enumerate() {
        for (score, kind) in file.items[n].iter().flatten().zip(kinds) {
            item_details(score, &format!("{section}.{kind}"), out);
        }
    }
    if let Some(speakers) = &file.speakers {
        for w in speakers.wrong.iter().take(LISTED) {
            let (answer, found) = (quoted(Some(&w.answer)), quoted(w.found.as_deref()));
            let at = format!("line {} ({})", w.line, w.printed);
            out.push(format!("   SPEAKER    {at}: gold {answer}, got {found}"));
        }
        if speakers.wrong.len() > LISTED {
            out.push(format!("   SPEAKER    ... {} more", speakers.wrong.len() - LISTED));
        }
    }
    if let Some(names) = &file.names {
        for name in &names.names {
            if name.required && name.groups == 0 {
                out.push(format!("   ENTITY     missing {}", name.id));
            } else if !name.missed.is_empty() {
                let missed = name.missed.join(", ");
                out.push(format!("   ENTITY     {}: forms not attached {missed}", name.id));
            }
            if name.groups > 1 {
                out.push(format!("   ENTITY     {}: split across clusters", name.id));
            }
        }
        for (name, merged) in &names.merges {
            out.push(format!("   ENTITY     \"{name}\" merges {}", merged.join(", ")));
        }
    }
    out.push(String::new());
}

fn item_details(score: &ItemScore, at: &str, out: &mut Vec<String>) {
    for (id, description) in &score.missed {
        out.push(format!("   MISSED     {at}.{id}: {description}"));
    }
    for judged in score.judged.iter().filter(|j| j.verdict != Verdict::Match) {
        let start: String = judged.text.chars().take(90).collect();
        let verdict = judged.verdict.name().to_uppercase();
        let same = match &judged.answer {
            Some(id) if judged.verdict == Verdict::Duplicate => format!(" (= {id})"),
            _ => String::new(),
        };
        out.push(format!("   {verdict:10} {at}: \"{start}\"{same}"));
    }
    let lost = lost_quotes(&score.counts);
    if !lost.is_empty() {
        out.push(format!("   quotes     {at}: {lost}"));
    }
}

// ---- as JSON ----------------------------------------------------------------------------------

/// A share with four decimals, or null.
fn rate(share: Option<Share>) -> Value {
    match share {
        None => Value::Null,
        Some(share) => {
            let parts = share.times(10_000);
            Value::Number(format!("{}.{:04}", parts / 10_000, parts % 10_000))
        }
    }
}

fn maybe(said: Option<&str>) -> Value {
    said.map_or(Value::Null, text)
}

fn texts<'a, I: Iterator<Item = &'a str>>(items: I) -> Value {
    Value::List(items.map(text).collect())
}

fn counts(c: &Counts) -> Vec<(&'static str, Value)> {
    let quotes = STATUSES.iter().filter(|s| c.quotes[s.0 as usize] > 0);
    let quotes = quotes.map(|s| (s.1, number(c.quotes[s.0 as usize])));
    vec![
        ("required_total", number(c.required)),
        ("required_hit", number(c.required_hit)),
        ("optional_hit", number(c.optional_hit)),
        ("predicted", number(c.predicted)),
        ("supported", number(c.supported)),
        ("duplicates", number(c.duplicates)),
        ("unsupported", number(c.unsupported)),
        ("ungrounded", number(c.ungrounded)),
        ("owner_checked", number(c.owner_checked)),
        ("owner_correct", number(c.owner_correct)),
        ("due_checked", number(c.due_checked)),
        ("due_correct", number(c.due_correct)),
        ("quotes", object(quotes.collect())),
        ("recall", rate(c.recall())),
        ("precision", rate(c.precision())),
        ("f1", rate(c.f1())),
        ("grounded", rate(c.grounded())),
    ]
}

fn items(score: &ItemScore) -> Value {
    let missed = score.missed.iter().map(|(id, description)| {
        object(vec![("id", text(id)), ("description", text(description))])
    });
    let judged = score.judged.iter().map(|j| {
        object(vec![
            ("text", text(&j.text)),
            ("verdict", text(j.verdict.name())),
            ("gold", maybe(j.answer.as_deref())),
        ])
    });
    let mut out = counts(&score.counts);
    out.push(("missed", Value::List(missed.collect())));
    out.push(("verdicts", Value::List(judged.collect())));
    object(out)
}

fn speakers(s: &SpeakerScore) -> Vec<(&'static str, Value)> {
    vec![
        ("lines", number(s.lines)),
        ("named_correct", number(s.right)),
        ("named_accuracy", rate(share(s.right, s.lines))),
        ("relabel_lines", number(s.shared)),
        ("relabel_named_correct", number(s.shared_right)),
        ("relabel_named_accuracy", rate(share(s.shared_right, s.shared))),
        ("relabel_cluster_correct", number(s.shared_split)),
        ("relabel_cluster_accuracy", rate(share(s.shared_split, s.shared))),
    ]
}

fn names<F: Fn(fn(&NamesScore) -> usize) -> usize>(figure: F) -> Vec<(&'static str, Value)> {
    let (required, found) = (figure(NamesScore::required), figure(NamesScore::found));
    let (forms, covered) = (figure(NamesScore::forms), figure(NamesScore::covered));
    vec![
        ("required_total", number(required)),
        ("required_found", number(found)),
        ("recall", rate(share(found, required))),
        ("forms_total", number(forms)),
        ("forms_covered", number(covered)),
        ("form_coverage", rate(share(covered, forms))),
        ("splits", number(figure(NamesScore::splits))),
    ]
}

fn file(f: &FileScore) -> Value {
    let mut out = vec![
        ("transcript", text(&f.file)),
        ("prediction", text(if f.predicted { "present" } else { "missing" })),
        ("not_attempted", texts(f.not_tried.iter().copied())),
    ];
    for (n, (section, kinds)) in SECTIONS.iter().enumerate() {
        if let Some(scores) = &f.items[n] {
            let listed = kinds.iter().zip(scores).map(|(kind, score)| (*kind, items(score)));
            out.push((*section, object(listed.collect())));
        }
    }
    if let Some(s) = &f.speakers {
        let wrong = s.wrong.iter().map(|w| {
            object(vec![
                ("line", number(w.line)),
                ("printed", text(&w.printed)),
                ("gold", text(&w.answer)),
                ("predicted", maybe(w.found.as_deref())),
            ])
        });
        let mut said = speakers(s);
        said.push(("wrong", Value::List(wrong.collect())));
        out.push(("speakers", object(said)));
    }
    if let Some(s) = &f.names {
        let each = s.names.iter().map(|n| {
            object(vec![
                ("id", text(&n.id)),
                ("required", Value::Bool(n.required)),
                ("found", Value::Bool(n.groups > 0)),
                ("forms_total", number(n.forms)),
                ("forms_covered", number(n.forms - n.missed.len())),
                ("forms_missed", texts(n.missed.iter().map(String::as_str))),
                ("split", Value::Bool(n.groups > 1)),
                ("name", maybe(n.name.as_deref())),
            ])
        });
        let merges = s.merges.iter().map(|(name, merged)| {
            let merged = texts(merged.iter().map(String::as_str));
            object(vec![("name", text(name)), ("gold", merged)])
        });
        let mut said = names(|figure| figure(s));
        said.push(("merges", Value::List(merges.collect())));
        said.push(("extras", texts(s.extras.iter().map(String::as_str))));
        said.push(("entities", Value::List(each.collect())));
        out.push(("entities", object(said)));
    }
    object(out)
}

/// The whole scorecard as JSON.
pub fn as_json(card: &Card) -> Value {
    let mut summary = Vec::new();
    for (n, (section, kinds)) in SECTIONS.iter().enumerate() {
        if let Some(sums) = &card.items[n] {
            let listed =
                kinds.iter().chain(&["all"]).zip(sums).map(|(k, c)| (*k, object(counts(c))));
            summary.push((*section, object(listed.collect())));
        }
    }
    if let Some(s) = card.speakers() {
        summary.push(("speakers", object(speakers(&s))));
    }
    if card.files.iter().any(|f| f.names.is_some()) {
        let rows = card.same_names.iter().map(|row| {
            let names = row.names.iter().map(|n| (n.0.clone(), maybe(n.1.as_deref())));
            object(vec![
                ("id", text(&row.id)),
                ("consistent", Value::Bool(row.same)),
                ("names", Value::Object(names.collect())),
            ])
        });
        let (same, all) =
            (card.same_names.iter().filter(|r| r.same).count(), card.same_names.len());
        let mut said = names(|figure| card.names(figure));
        said.push(("merges", number(card.names(|n| n.merges.len()))));
        said.push((
            "cross_file",
            object(vec![
                ("entities", Value::List(rows.collect())),
                ("consistent", number(same)),
                ("total", number(all)),
                ("rate", rate(share(same, all))),
            ]),
        ));
        summary.push(("entities", object(said)));
    }
    let files = card.files.iter().map(|f| (f.stem.clone(), file(f)));
    object(vec![
        ("systems", texts(card.systems.iter().map(String::as_str))),
        ("missing_predictions", texts(card.missing().into_iter())),
        ("summary", object(summary)),
        ("transcripts", Value::Object(files.collect())),
    ])
}

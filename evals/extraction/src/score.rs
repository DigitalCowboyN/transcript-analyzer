//! Scores predictions against the reference answers.
//!
//! Items (a persona's goals, pain points and quotable lines; a meeting's decisions, action items
//! and objectives) are scored by where they stand in the conversation. A predicted item belongs to
//! the answer whose evidence its quotes overlap most (see `text::hits`), and to one answer at
//! most. Then, for each type:
//!
//! - recall: the share of the required answers that at least one prediction belongs to;
//! - precision: the share of the predictions that belong to an answer, required or not (a second
//!   one for the same answer is a duplicate: supported, but reported);
//! - grounded: the share of the predictions with a quote that stands in the conversation.
//!
//! Speakers are scored line by line. Names are scored by whether each is found with all its forms
//! in one group, and is called the same in every file it appears in.

// ce: implements EL-SCORER

use crate::read::{Answer, Due, Found, FoundName, Name, Prediction, Reference, SECTIONS, is_date};
use crate::text::{self, Plain, STATUSES, Span, Status, hits, locate, plain};
use std::cmp::Reverse;

/// A share as two whole numbers, so that no figure depends on how a machine rounds.
#[derive(Clone, Copy, Debug, PartialEq)]
pub struct Share {
    pub part: usize,
    pub whole: usize,
}

impl Share {
    fn of(part: usize, whole: usize) -> Option<Share> {
        if whole == 0 { None } else { Some(Share { part, whole }) }
    }

    /// The share in units of one part in `scale`, to the nearest; a half goes to the even one.
    pub fn times(self, scale: usize) -> usize {
        let twice = 2 * self.part * scale;
        let down = twice / (2 * self.whole);
        let rest = twice % (2 * self.whole);
        if rest > self.whole || (rest == self.whole && down % 2 == 1) { down + 1 } else { down }
    }
}

// ---- names and dates --------------------------------------------------------------------------

/// Whether two names are of one person: the same words, or one of them is only the other's first
/// name ("Ravi" and "Ravi Okafor"). Names with a digit ("Speaker 1") have to be the same.
pub fn same_person(said: Option<&str>, name: &str) -> bool {
    let said = plain(said.unwrap_or(""));
    if said.is_empty() {
        return false;
    }
    let name = plain(name);
    if said == name {
        return true;
    }
    if said.chars().chain(name.chars()).any(char::is_numeric) {
        return false;
    }
    let (a, b): (Vec<&str>, Vec<&str>) = (said.split(' ').collect(), name.split(' ').collect());
    a[0] == b[0] && (a.len() == 1 || b.len() == 1)
}

/// The first YYYY-MM-DD that stands by itself in a text.
fn written_date(said: &str) -> Option<&str> {
    let bytes = said.as_bytes();
    let word = |at: usize| bytes[at].is_ascii_alphanumeric() || bytes[at] == b'_';
    for start in 0..bytes.len() {
        let end = start + 10;
        if end > bytes.len() {
            return None;
        }
        let shape = (start..end).all(|at| match at - start {
            4 | 7 => bytes[at] == b'-',
            _ => bytes[at].is_ascii_digit(),
        });
        let alone = (start == 0 || !word(start - 1)) && (end == bytes.len() || !word(end));
        if shape && alone {
            return said.get(start..end);
        }
    }
    None
}

/// A date in the prediction has to be the right one. In words, one of the ways the answer lists
/// has to stand in it: "Friday, March 27th" holds "march 27".
pub fn due_matches(said: Option<&str>, due: &Due) -> bool {
    let said = said.unwrap_or("");
    if let Some(date) = written_date(said) {
        return is_date(date) && date == due.date;
    }
    let mut words = String::from(" ");
    for word in plain(said).split(' ') {
        let number = ["st", "nd", "rd", "th"].iter().find_map(|end| word.strip_suffix(end));
        let number = number.filter(|n| !n.is_empty() && n.bytes().all(|b| b.is_ascii_digit()));
        words.push_str(number.unwrap_or(word));
        words.push(' ');
    }
    due.aliases.iter().any(|alias| words.contains(&format!(" {} ", plain(alias))))
}

// ---- items ------------------------------------------------------------------------------------

#[derive(Clone, Copy, Debug, PartialEq)]
pub enum Verdict {
    Match,
    Duplicate,
    Unsupported,
    Ungrounded,
}

impl Verdict {
    pub fn name(self) -> &'static str {
        match self {
            Verdict::Match => "match",
            Verdict::Duplicate => "duplicate",
            Verdict::Unsupported => "unsupported",
            Verdict::Ungrounded => "ungrounded",
        }
    }
}

pub struct Judged {
    pub text: String,
    pub verdict: Verdict,
    pub answer: Option<String>, // the id of the answer it belongs to
}

#[derive(Clone, Default)]
pub struct Counts {
    pub required: usize,
    pub required_hit: usize,
    pub optional_hit: usize,
    pub predicted: usize,
    pub supported: usize,
    pub duplicates: usize,
    pub unsupported: usize,
    pub ungrounded: usize,
    pub owner_checked: usize,
    pub owner_correct: usize,
    pub due_checked: usize,
    pub due_correct: usize,
    pub quotes: [usize; 4], // in the order of `STATUSES`
}

impl Counts {
    pub fn recall(&self) -> Option<Share> {
        Share::of(self.required_hit, self.required)
    }

    pub fn precision(&self) -> Option<Share> {
        Share::of(self.supported, self.predicted)
    }

    /// The harmonic mean of the two: none without required answers, nothing if either is nothing.
    pub fn f1(&self) -> Option<Share> {
        let crossed = self.supported * self.required + self.required_hit * self.predicted;
        match self.recall() {
            None => None,
            Some(_) if crossed == 0 => Some(Share { part: 0, whole: 1 }),
            Some(_) => Share::of(2 * self.supported * self.required_hit, crossed),
        }
    }

    pub fn grounded(&self) -> Option<Share> {
        Share::of(self.predicted - self.ungrounded, self.predicted)
    }

    pub fn add(&mut self, more: &Counts) {
        self.required += more.required;
        self.required_hit += more.required_hit;
        self.optional_hit += more.optional_hit;
        self.predicted += more.predicted;
        self.supported += more.supported;
        self.duplicates += more.duplicates;
        self.unsupported += more.unsupported;
        self.ungrounded += more.ungrounded;
        self.owner_checked += more.owner_checked;
        self.owner_correct += more.owner_correct;
        self.due_checked += more.due_checked;
        self.due_correct += more.due_correct;
        for (n, count) in more.quotes.iter().enumerate() {
            self.quotes[n] += count;
        }
    }
}

#[derive(Default)]
pub struct ItemScore {
    pub counts: Counts,
    pub missed: Vec<(String, String)>, // the id and the description of each
    pub judged: Vec<Judged>,
}

pub fn evidence(transcript: &Plain, answer: &Answer) -> Vec<Span> {
    let mut spans = Vec::new();
    for quote in &answer.evidence {
        spans.extend(locate(transcript, quote).spans);
    }
    spans
}

/// Scores the items of one type. With `own_text`, an item without quotes is found by its own text,
/// as a quotable line is.
pub fn score_items(
    transcript: &Plain,
    answers: &[Answer],
    found: &[Found],
    own_text: bool,
) -> ItemScore {
    let spans: Vec<Vec<Span>> = answers.iter().map(|a| evidence(transcript, a)).collect();
    let mut first: Vec<Option<&Found>> = answers.iter().map(|_| None).collect();
    let mut out = ItemScore::default();
    out.counts.predicted = found.len();
    for item in found {
        let mut places: Vec<Span> = Vec::new();
        let itself = own_text && item.quotes.is_empty() && !item.text.is_empty();
        let quotes = if itself { std::slice::from_ref(&item.text) } else { &item.quotes[..] };
        for quote in quotes {
            let located = locate(transcript, quote);
            out.counts.quotes[located.status as usize] += 1;
            places.extend(located.spans);
        }
        let best = belongs_to(&places, answers, &spans);
        let verdict = match best {
            _ if places.is_empty() => Verdict::Ungrounded,
            None => Verdict::Unsupported,
            Some(n) if first[n].is_some() => Verdict::Duplicate,
            Some(n) => {
                first[n] = Some(item);
                Verdict::Match
            }
        };
        match verdict {
            Verdict::Match => out.counts.supported += 1,
            Verdict::Duplicate => {
                out.counts.supported += 1;
                out.counts.duplicates += 1;
            }
            Verdict::Unsupported => out.counts.unsupported += 1,
            Verdict::Ungrounded => out.counts.ungrounded += 1,
        }
        let answer = best.map(|n| answers[n].id.clone());
        out.judged.push(Judged { text: item.text.clone(), verdict, answer });
    }
    for (answer, item) in answers.iter().zip(&first) {
        let hit = usize::from(item.is_some());
        if answer.required {
            out.counts.required += 1;
            out.counts.required_hit += hit;
            if hit == 0 {
                out.missed.push((answer.id.clone(), answer.description.clone()));
            }
        } else {
            out.counts.optional_hit += hit;
        }
        if let Some(item) = item {
            let owner = item.owner.as_deref();
            if !answer.owner.is_empty() {
                out.counts.owner_checked += 1;
                let right = answer.owner.iter().any(|name| same_person(owner, name));
                out.counts.owner_correct += usize::from(right);
            }
            if let Some(due) = &answer.due {
                out.counts.due_checked += 1;
                out.counts.due_correct += usize::from(due_matches(item.due.as_deref(), due));
            }
        }
    }
    out
}

/// The answer that quotes at these places belong to: the one whose evidence they share the most
/// characters with, and of two that share as many, a required one.
fn belongs_to(places: &[Span], answers: &[Answer], spans: &[Vec<Span>]) -> Option<usize> {
    let mut best: Option<usize> = None;
    let mut most = 0;
    for (n, evidence) in spans.iter().enumerate() {
        let mut shared = 0;
        for place in places {
            for span in evidence {
                shared = shared.max(hits(*place, *span));
            }
        }
        let firmer = best.is_some_and(|b| answers[n].required && !answers[b].required);
        if shared > most || (shared > 0 && shared == most && firmer) {
            best = Some(n);
            most = shared;
        }
    }
    best
}

// ---- speakers ---------------------------------------------------------------------------------

/// How many lines at the top belong to a leading block between two lines of `---`.
pub fn front_matter(lines: &[&str]) -> usize {
    if lines.is_empty() || lines[0].trim() != "---" {
        return 0;
    }
    match lines[1..].iter().position(|line| line.trim() == "---") {
        Some(at) => at + 2,
        None => 0,
    }
}

/// The speaker a line is printed under, or nothing: up to 40 characters, a colon, and a space.
pub fn printed_label(line: &str) -> &str {
    match line.split_once(':') {
        Some((label, rest))
            if !label.is_empty()
                && label.chars().count() <= 40
                && rest.starts_with(char::is_whitespace) =>
        {
            label.trim()
        }
        _ => "",
    }
}

pub struct SpokenLine {
    pub line: usize,
    pub printed: String,
    pub answer: String,
    pub found: Option<String>,
}

impl SpokenLine {
    fn right(&self) -> bool {
        same_person(self.found.as_deref(), &self.answer)
    }
}

#[derive(Default)]
pub struct SpeakerScore {
    pub lines: usize,
    pub right: usize,
    /// The lines printed under another name than the speaker's, as when several share one
    /// microphone.
    pub shared: usize,
    pub shared_right: usize,
    /// How many of those the best pairing of voices with speakers gets right, whatever the voices
    /// are called.
    pub shared_split: usize,
    pub wrong: Vec<SpokenLine>,
}

pub fn score_speakers(
    raw: &str,
    answers: &[(usize, String)],
    found: &[(usize, String)],
) -> SpeakerScore {
    let lines: Vec<&str> = raw.lines().collect();
    let mut out = SpeakerScore { lines: answers.len(), ..SpeakerScore::default() };
    let mut pairs: Vec<(String, String)> = Vec::new();
    for (line, answer) in answers {
        let printed = match line.checked_sub(1).and_then(|n| lines.get(n)) {
            Some(text) => printed_label(text),
            None => "",
        };
        let said = found.iter().find(|entry| entry.0 == *line).map(|entry| entry.1.clone());
        let spoken = SpokenLine {
            line: *line,
            printed: String::from(printed),
            answer: answer.clone(),
            found: said,
        };
        let right = spoken.right();
        out.right += usize::from(right);
        if !same_person(Some(printed), answer) {
            out.shared += 1;
            out.shared_right += usize::from(right);
            if let Some(voice) = spoken.found.as_ref().filter(|voice| !voice.is_empty()) {
                pairs.push((plain(voice), answer.clone()));
            }
        }
        if !right {
            out.wrong.push(spoken);
        }
    }
    out.shared_split = split(pairs);
    out
}

/// Pairs each voice with one speaker, the most frequent pairs first, and counts the lines that
/// fit. A system that tells the voices on one microphone apart gets credit for that, even if it
/// calls them A, B and C.
fn split(mut pairs: Vec<(String, String)>) -> usize {
    pairs.sort();
    let mut counted: Vec<(usize, String, String)> = Vec::new();
    for (voice, speaker) in pairs {
        match counted.last_mut() {
            Some(last) if last.1 == voice && last.2 == speaker => last.0 += 1,
            _ => counted.push((1, voice, speaker)),
        }
    }
    counted.sort_by_key(|pair| Reverse(pair.0)); // of two as frequent, the first in the alphabet stays first
    let mut taken: Vec<(String, String)> = Vec::new();
    let mut right = 0;
    for (count, voice, speaker) in counted {
        if taken.iter().all(|pair| pair.0 != voice && pair.1 != speaker) {
            taken.push((voice, speaker));
            right += count;
        }
    }
    right
}

// ---- names ------------------------------------------------------------------------------------

fn is_word(c: char) -> bool {
    c.is_alphanumeric() || c == '_'
}

/// A form of a name without its possessive, case and punctuation: "Acme's" becomes "acme".
pub fn form(name: &str) -> String {
    let chars: Vec<char> = name.chars().collect();
    let mut bare = String::new();
    let mut at = 0;
    while at < chars.len() {
        let owns = matches!(chars[at], '\'' | '\u{2019}')
            && at + 1 < chars.len()
            && matches!(chars[at + 1], 's' | 'S')
            && (at + 2 == chars.len() || !is_word(chars[at + 2]));
        if owns {
            at += 2;
        } else {
            bare.push(chars[at]);
            at += 1;
        }
    }
    plain(&bare)
}

/// A name as it is shown: punctuation and spacing do not count, but case does, since readers
/// should see one name ("acme corp" is not "Acme Corp").
fn shown(name: &str) -> String {
    let bare: String = name.chars().map(|c| if is_word(c) { c } else { ' ' }).collect();
    let words: Vec<&str> = bare.split_whitespace().collect();
    words.join(" ")
}

pub struct NameScore {
    pub id: String,
    pub required: bool,
    pub forms: usize,
    pub missed: Vec<String>,  // the forms that no group of this name has
    pub groups: usize,        // how many groups hold a form of it: one is right
    pub name: Option<String>, // what the group with most of its forms calls it
}

#[derive(Default)]
pub struct NamesScore {
    pub names: Vec<NameScore>,
    pub merges: Vec<(String, Vec<String>)>, // a group's name, and the names it runs together
    pub extras: Vec<String>,
}

impl NamesScore {
    pub fn required(&self) -> usize {
        self.names.iter().filter(|n| n.required).count()
    }

    pub fn found(&self) -> usize {
        self.names.iter().filter(|n| n.required && n.groups > 0).count()
    }

    pub fn forms(&self) -> usize {
        self.names.iter().filter(|n| n.required).map(|n| n.forms).sum()
    }

    pub fn covered(&self) -> usize {
        self.names.iter().filter(|n| n.required).map(|n| n.forms - n.missed.len()).sum()
    }

    pub fn splits(&self) -> usize {
        self.names.iter().filter(|n| n.groups > 1).count()
    }
}

fn unique(mut forms: Vec<String>) -> Vec<String> {
    forms.sort();
    forms.dedup();
    forms
}

pub fn score_names(answers: &[Name], found: &[FoundName]) -> NamesScore {
    let mut groups: Vec<(&str, Vec<String>)> = Vec::new();
    for group in found {
        let mut forms = vec![form(&group.name)];
        forms.extend(group.mentions.iter().map(|m| form(m)));
        groups.push((&group.name, unique(forms)));
    }
    let present: Vec<Vec<String>> =
        answers.iter().map(|a| unique(a.forms.iter().map(|f| form(f)).collect())).collect();
    let shares = |forms: &[String], n: usize| {
        let canonical = form(&answers[n].canonical);
        forms.iter().filter(|f| present[n].contains(f) || **f == canonical).count()
    };
    let mut out = NamesScore::default();
    for (name, forms) in &groups {
        let touched: Vec<String> = (0..answers.len())
            .filter(|n| shares(forms, *n) > 0)
            .map(|n| answers[n].id.clone())
            .collect();
        if touched.is_empty() {
            out.extras.push(String::from(*name));
        } else if touched.len() > 1 {
            out.merges.push((String::from(*name), touched));
        }
    }
    for (n, answer) in answers.iter().enumerate() {
        let mut missed = present[n].clone();
        let mut best: Option<&str> = None;
        let (mut most, mut matched) = (0, 0);
        for (name, forms) in &groups {
            let shared = shares(forms, n);
            if shared == 0 {
                continue;
            }
            matched += 1;
            missed.retain(|f| !forms.contains(f));
            if shared > most {
                most = shared;
                best = Some(name);
            }
        }
        out.names.push(NameScore {
            id: answer.id.clone(),
            required: answer.required,
            forms: present[n].len(),
            missed,
            groups: matched,
            name: best.map(String::from),
        });
    }
    out
}

pub struct SameName {
    pub id: String,
    pub same: bool,
    pub names: Vec<(String, Option<String>)>, // the file, and what the name is there
}

/// For each required name that stands in more than one file: is it found everywhere, and called
/// the same?
fn same_names(gold: &[Reference], files: &[FileScore]) -> Vec<SameName> {
    let mut out: Vec<SameName> = Vec::new();
    for (g, file) in gold.iter().zip(files) {
        for answer in g.names.iter().flatten().filter(|n| n.required) {
            let scored = file.names.iter().flat_map(|s| &s.names).find(|n| n.id == answer.id);
            let entry = (String::from(g.stem()), scored.and_then(|n| n.name.clone()));
            match out.iter_mut().find(|row| row.id == answer.id) {
                Some(row) => row.names.push(entry),
                None => {
                    out.push(SameName { id: answer.id.clone(), same: false, names: vec![entry] })
                }
            }
        }
    }
    out.retain(|row| row.names.len() > 1);
    out.sort_by(|a, b| a.id.cmp(&b.id));
    for row in &mut out {
        let first = row.names[0].1.as_deref().map(shown);
        row.same = first.is_some() && row.names.iter().all(|n| n.1.as_deref().map(shown) == first);
    }
    out
}

// ---- a whole run ------------------------------------------------------------------------------

pub struct FileScore {
    pub file: String,
    pub stem: String,
    pub predicted: bool, // whether there was a prediction file
    pub not_tried: Vec<&'static str>,
    pub items: [Option<[ItemScore; 3]>; 2],
    pub speakers: Option<SpeakerScore>,
    pub names: Option<NamesScore>,
}

// ce: implements DA-CARD
pub struct Card {
    pub systems: Vec<String>,
    pub files: Vec<FileScore>,
    /// By section and type, over all files; the fourth of each section is all its types together.
    pub items: [Option<[Counts; 4]>; 2],
    pub same_names: Vec<SameName>,
}

impl Card {
    pub fn missing(&self) -> Vec<&str> {
        self.files.iter().filter(|f| !f.predicted).map(|f| f.stem.as_str()).collect()
    }

    pub fn speakers(&self) -> Option<SpeakerScore> {
        let mut scored = self.files.iter().filter_map(|f| f.speakers.as_ref()).peekable();
        scored.peek()?;
        let mut out = SpeakerScore::default();
        for one in scored {
            out.lines += one.lines;
            out.right += one.right;
            out.shared += one.shared;
            out.shared_right += one.shared_right;
            out.shared_split += one.shared_split;
        }
        Some(out)
    }

    /// A figure of the names, added up over all files.
    pub fn names<F: Fn(&NamesScore) -> usize>(&self, figure: F) -> usize {
        self.files.iter().filter_map(|f| f.names.as_ref()).map(figure).sum()
    }
}

pub fn share(part: usize, whole: usize) -> Option<Share> {
    Share::of(part, whole)
}

fn score_file(
    gold: &Reference,
    found: Option<&Prediction>,
    root: &str,
) -> Result<FileScore, String> {
    let raw = gold.text(root)?;
    let transcript = Plain::new(&raw);
    let nothing = Prediction::default();
    let predicted = found.is_some();
    let found = found.unwrap_or(&nothing);
    let mut not_tried = Vec::new();
    let mut items = [None, None];
    for (n, (section, _)) in SECTIONS.iter().enumerate() {
        if let Some(answers) = &gold.items[n] {
            if found.items[n].is_none() {
                not_tried.push(*section);
            }
            let none = [Vec::new(), Vec::new(), Vec::new()];
            let given = found.items[n].as_ref().unwrap_or(&none);
            let score = |kind: usize| {
                let own_text = SECTIONS[n].1[kind] == "quotable_lines";
                score_items(&transcript, &answers[kind], &given[kind], own_text)
            };
            items[n] = Some([score(0), score(1), score(2)]);
        }
    }
    let speakers = gold.speakers.as_ref().map(|answers| {
        if found.speakers.is_none() {
            not_tried.push("speakers");
        }
        score_speakers(&raw, answers, found.speakers.as_deref().unwrap_or(&[]))
    });
    let names = gold.names.as_ref().map(|answers| {
        if found.names.is_none() {
            not_tried.push("entities");
        }
        score_names(answers, found.names.as_deref().unwrap_or(&[]))
    });
    Ok(FileScore {
        file: String::from(gold.file()),
        stem: String::from(gold.stem()),
        predicted,
        not_tried,
        items,
        speakers,
        names,
    })
}

// ce: entrance of IF-CARDS
/// Scores a prediction, or none, for each file of answers.
pub fn score_all(
    gold: &[Reference],
    found: &[Option<Prediction>],
    root: &str,
) -> Result<Card, String> {
    let mut files = Vec::new();
    for (g, prediction) in gold.iter().zip(found) {
        files.push(score_file(g, prediction.as_ref(), root)?);
    }
    let mut items: [Option<[Counts; 4]>; 2] = [None, None];
    for file in &files {
        for (n, section) in file.items.iter().enumerate() {
            if let Some(section) = section {
                let sums = items[n].get_or_insert_with(Default::default);
                for (kind, score) in section.iter().enumerate() {
                    sums[kind].add(&score.counts);
                    sums[3].add(&score.counts);
                }
            }
        }
    }
    let systems = found.iter().flatten().filter_map(|p| p.system.clone());
    let systems = unique(systems.filter(|s| !s.is_empty()).collect());
    let same_names = same_names(gold, &files);
    Ok(Card { systems, files, items, same_names })
}

/// What became of the quotes that could not be located, as "2 not_found, 1 too_short".
pub fn lost_quotes(counts: &Counts) -> String {
    let lost = STATUSES.iter().filter(|s| s.0 != Status::Located);
    let said = lost.filter_map(|(status, name)| match counts.quotes[*status as usize] {
        0 => None,
        count => Some(format!("{count} {name}")),
    });
    said.collect::<Vec<String>>().join(", ")
}

/// Whether a form stands in a text by itself, in just these letters.
pub fn stands_in(form: &str, raw: &str) -> bool {
    !form.is_empty()
        && raw.match_indices(form).any(|(at, _)| {
            let before = raw[..at].chars().next_back();
            let after = raw[at + form.len()..].chars().next();
            !before.is_some_and(is_word) && !after.is_some_and(is_word)
        })
}

/// Whether the evidence of two answers shares any character.
pub fn collide(a: &[Span], b: &[Span]) -> bool {
    a.iter().any(|x| b.iter().any(|y| text::overlap(*x, *y) > 0))
}

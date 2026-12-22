//! Locates verbatim quotes in a transcript, tolerant of case and punctuation.
//!
//! A quote is matched against a plain view of the transcript: lowercase, apostrophes dropped, every
//! other run of characters that are no letter or digit made one space. Its place is given in
//! characters of the original. "Verbatim" therefore means "the same words in the same order": a
//! dropped comma or a curly apostrophe does not break a match, a paraphrase does. A quote may leave
//! text out with an ellipsis; each piece is located by itself.

// ce: implements EL-OVERLAP

/// From the first character up to, and not including, the second.
pub type Span = (usize, usize);

const SHORTEST: usize = 3; // words; fewer ("yes", "big time") are too vague to ground anything
const LONGEST: usize = 1000; // characters; a longer quote covers by its size alone

#[derive(Clone, Copy, Debug, PartialEq)]
pub enum Status {
    Located,
    NotFound,
    TooShort,
    TooLong,
}

pub const STATUSES: [(Status, &str); 4] = [
    (Status::Located, "located"),
    (Status::NotFound, "not_found"),
    (Status::TooShort, "too_short"),
    (Status::TooLong, "too_long"),
];

impl Status {
    pub fn name(self) -> &'static str {
        STATUSES[self as usize].1
    }
}

pub struct Located {
    pub status: Status,
    /// Every occurrence of every piece.
    pub spans: Vec<Span>,
}

/// A text in its plain form, with the place in the original of each byte of it.
pub struct Plain {
    pub text: String,
    places: Vec<usize>,
}

fn apostrophe(c: char) -> bool {
    matches!(c, '\'' | '\u{2019}' | '\u{2bc}')
}

impl Plain {
    pub fn new(raw: &str) -> Plain {
        let mut plain = Plain { text: String::new(), places: Vec::new() };
        let mut gap = false;
        for (at, c) in raw.chars().enumerate() {
            if apostrophe(c) {
                continue;
            }
            if !c.is_alphanumeric() {
                gap = true;
                continue;
            }
            if gap && !plain.text.is_empty() {
                plain.push(' ', at);
            }
            gap = false;
            for low in c.to_lowercase() {
                plain.push(low, at);
            }
        }
        plain
    }

    fn push(&mut self, c: char, at: usize) {
        self.text.push(c);
        for _ in 0..c.len_utf8() {
            self.places.push(at);
        }
    }

    /// Every place where the plain words of `wanted` stand as whole words.
    pub fn find(&self, wanted: &str) -> Vec<Span> {
        let mut spans = Vec::new();
        if wanted.is_empty() {
            return spans;
        }
        let bytes = self.text.as_bytes();
        let mut from = 0;
        while let Some(found) = self.text[from..].find(wanted) {
            let start = from + found;
            let end = start + wanted.len();
            let opens = start == 0 || bytes[start - 1] == b' ';
            let closes = end == bytes.len() || bytes[end] == b' ';
            if opens && closes {
                spans.push((self.places[start], self.places[end - 1] + 1));
            }
            from = start + self.text[start..].chars().next().map_or(1, char::len_utf8);
        }
        spans
    }
}

/// The plain form of a text.
pub fn plain(text: &str) -> String {
    Plain::new(text).text
}

/// The pieces of a quote between its ellipses, "…" or three dots and more.
fn pieces(quote: &str) -> Vec<String> {
    let mut out = Vec::new();
    let mut piece = String::new();
    let mut dots = 0;
    for c in quote.chars() {
        if c == '.' {
            dots += 1;
            continue;
        }
        if dots >= 3 {
            out.push(piece);
            piece = String::new();
        } else if dots > 0 {
            piece.push(' ');
        }
        dots = 0;
        if c == '\u{2026}' {
            out.push(piece);
            piece = String::new();
        } else {
            piece.push(c);
        }
    }
    out.push(piece);
    out
}

/// Finds a quote, or each of its pieces, in the transcript.
pub fn locate(transcript: &Plain, quote: &str) -> Located {
    let nowhere = |status| Located { status, spans: Vec::new() };
    if quote.chars().count() > LONGEST {
        return nowhere(Status::TooLong);
    }
    let mut spans = Vec::new();
    let mut looked = false;
    for piece in pieces(quote) {
        let words = plain(&piece);
        if words.split(' ').filter(|w| !w.is_empty()).count() < SHORTEST {
            continue;
        }
        looked = true;
        let found = transcript.find(&words);
        if found.is_empty() {
            return nowhere(Status::NotFound);
        }
        spans.extend(found);
    }
    if looked { Located { status: Status::Located, spans } } else { nowhere(Status::TooShort) }
}

pub fn overlap(a: Span, b: Span) -> usize {
    a.1.min(b.1).saturating_sub(a.0.max(b.0))
}

/// How many characters a quote and a piece of evidence share, if that is at least half of the
/// shorter one, and otherwise none.
// ce: entrance of IF-HITS
pub fn hits(quote: Span, evidence: Span) -> usize {
    let shared = overlap(quote, evidence);
    let shorter = (quote.1 - quote.0).min(evidence.1 - evidence.0);
    if shared * 2 >= shorter { shared } else { 0 }
}

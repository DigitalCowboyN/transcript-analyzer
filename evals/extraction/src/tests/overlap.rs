//! Finding a quote bears with case and punctuation, and is strict on words and their order.

// ce: carries out VER-OVERLAP

use crate::text::{Plain, Status, hits, locate, plain};

const RAW: &str = "Jordan: I shouldn't have to teach the app the same lesson twice. Acme's \
                   dashboard — it's fine.";

fn status(raw: &str, quote: &str) -> Status {
    locate(&Plain::new(raw), quote).status
}

#[test]
fn case_and_punctuation_fall_away() {
    assert_eq!(plain("  It's  the SAME—lesson, twice! "), "its the same lesson twice");
    assert_eq!(plain("it\u{2019}s"), "its");
    assert_eq!(plain("it's"), "its");
    assert_eq!(plain("…"), "");
}

#[test]
fn a_quote_is_found_whatever_its_case_punctuation_and_apostrophes() {
    let quote = "I SHOULDN\u{2019}T have to teach the app, the same lesson twice";
    let found = locate(&Plain::new(RAW), quote);
    assert_eq!(found.status, Status::Located);
    assert_eq!(found.spans.len(), 1);
    let (start, end) = found.spans[0];
    let stands: String = RAW.chars().skip(start).take(end - start).collect();
    assert_eq!(stands, "I shouldn't have to teach the app the same lesson twice");
}

#[test]
fn places_count_characters_and_not_bytes() {
    let found = locate(&Plain::new("Zoë — “naïve café talk”, she said"), "naive café talk");
    assert_eq!(found.status, Status::NotFound);
    let found = locate(&Plain::new("Zoë — “naïve café talk”, she said"), "NAÏVE CAFÉ TALK");
    assert_eq!(found.spans, [(7, 22)]);
}

#[test]
fn every_place_of_a_quote_is_found() {
    let found = locate(&Plain::new("no no no no. Then: no, no, no!"), "no no no");
    assert_eq!(found.spans, [(0, 8), (3, 11), (19, 29)]);
}

#[test]
fn other_words_or_another_order_are_not_the_quote() {
    assert_eq!(status(RAW, "I should not have to teach the app"), Status::NotFound);
    assert_eq!(status(RAW, "have to teach app the"), Status::NotFound);
}

#[test]
fn a_part_of_a_word_is_not_the_word() {
    let raw = "the macme dashboard is fine today";
    assert_eq!(status(raw, "acme dashboard is"), Status::NotFound);
    assert_eq!(status(raw, "macme dashboard is fin"), Status::NotFound);
}

#[test]
fn the_pieces_around_an_ellipsis_are_found_one_by_one() {
    for quote in [
        "I shouldn't have to... the same lesson twice",
        "I shouldn't have to…the same lesson twice",
        "I shouldn't have to ..... the same lesson twice",
    ] {
        let found = locate(&Plain::new(RAW), quote);
        assert_eq!((found.status, found.spans.len()), (Status::Located, 2));
    }
    let missing = "I shouldn't have to ... nobody ever said this";
    assert_eq!(status(RAW, missing), Status::NotFound);
}

#[test]
fn short_and_long_quotes_get_no_credit() {
    assert_eq!(status(RAW, "it's fine"), Status::TooShort);
    assert_eq!(status(RAW, ""), Status::TooShort);
    assert_eq!(status(RAW, &"x ".repeat(1000)), Status::TooLong);
}

#[test]
fn a_hit_needs_half_of_the_shorter_one() {
    assert_eq!(hits((0, 100), (10, 30)), 20); // the quote holds the evidence
    assert_eq!(hits((0, 10), (5, 100)), 5); // half the quote lies in the evidence
    assert_eq!(hits((0, 10), (8, 100)), 0); // 2 characters of 10
    assert_eq!(hits((0, 10), (20, 30)), 0);
}

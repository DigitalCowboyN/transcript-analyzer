//! How good are the answers a system takes from a conversation?
//!
//! The reference answers are in `gold/`, one file for each conversation of `data/samples/`. A
//! system under test writes one JSON file for each conversation, in the format the README
//! describes; `score` compares them. An item counts when one of its quotes overlaps the evidence
//! of an answer. Nothing here knows of any system, so every one is scored the same way.
//!
//! The code keeps to what Rattle and Rust share, and uses nothing but the standard library.

// ce: implements EL-EVAL

mod folder;
mod json;
mod read;
mod report;
mod score;
mod sound;
#[cfg(test)]
mod tests;
mod text;

use std::env;
use std::fs;
use std::process::ExitCode;

const USAGE: &str = "\
extraction [--gold FOLDER] [--root FOLDER] COMMAND

  check                              do the reference answers fit their conversations?
  score FOLDER [-v] [--json FILE]    score the prediction files in a folder;
                                     -v lists misses and bad predictions,
                                     --json also writes the whole result
  oracle FOLDER                      write perfect predictions: an example of the format

  --gold    where the reference answers are (evals/extraction/gold)
  --root    where the conversations' paths start (.)
";

struct Asked {
    command: String,
    folder: String,
    gold: String,
    root: String,
    json: Option<String>,
    detail: bool,
}

fn asked(words: Vec<String>) -> Result<Asked, String> {
    let mut words = words.into_iter();
    let mut asked = Asked {
        command: String::new(),
        folder: String::new(),
        gold: String::from("evals/extraction/gold"),
        root: String::from("."),
        json: None,
        detail: false,
    };
    while let Some(word) = words.next() {
        match word.as_str() {
            "--gold" | "--root" | "--json" => {
                let value = words.next().ok_or_else(|| format!("{word} needs a value"))?;
                match word.as_str() {
                    "--gold" => asked.gold = value,
                    "--root" => asked.root = value,
                    _ => asked.json = Some(value),
                }
            }
            "-v" | "--verbose" => asked.detail = true,
            _ if word.starts_with('-') => return Err(format!("unknown option {word}")),
            _ if asked.command.is_empty() => asked.command = word,
            _ if asked.folder.is_empty() => asked.folder = word,
            _ => return Err(format!("one word too many: {word}")),
        }
    }
    let takes_folder = matches!(asked.command.as_str(), "score" | "oracle");
    if !takes_folder && asked.command != "check" {
        return Err(String::from("say what to do: check, score or oracle"));
    }
    if takes_folder == asked.folder.is_empty() {
        let said = if takes_folder { "needs a folder" } else { "takes no folder" };
        return Err(format!("{} {said}", asked.command));
    }
    Ok(asked)
}

fn write(path: &str, text: &str) -> Result<(), String> {
    fs::write(path, text).map_err(|e| format!("{path}: {e}"))
}

// ce: entrance of IF-EVALCMD
/// Does what was asked, and says whether all is well.
fn run(asked: &Asked) -> Result<bool, String> {
    let gold = read::answers(&asked.gold)?;
    match asked.command.as_str() {
        "check" => {
            let problems = sound::check(&gold, &asked.root)?;
            for problem in &problems {
                println!("  - {problem}");
            }
            let said = match problems.len() {
                0 => String::from("OK"),
                count => format!("{count} problem(s)"),
            };
            println!("extraction gold: {} files, {said}", gold.len());
            Ok(problems.is_empty())
        }
        "oracle" => {
            fs::create_dir_all(&asked.folder).map_err(|e| format!("{}: {e}", asked.folder))?;
            for g in &gold {
                let path = format!("{}/{}.json", asked.folder, g.stem());
                write(&path, &sound::perfect(g).write())?;
            }
            println!("wrote {} oracle prediction files to {}", gold.len(), asked.folder);
            Ok(true)
        }
        _ => {
            let found = read::predictions(&asked.folder, &gold)?;
            let card = score::score_all(&gold, &found, &asked.root)?;
            print!("{}", report::scorecard(&card, asked.detail));
            if let Some(path) = &asked.json {
                write(path, &report::as_json(&card).write())?;
            }
            Ok(true)
        }
    }
}

fn main() -> ExitCode {
    let asked = match asked(env::args().skip(1).collect()) {
        Ok(asked) => asked,
        Err(problem) => {
            eprint!("{problem}\n\n{USAGE}");
            return ExitCode::from(2);
        }
    };
    match run(&asked) {
        Ok(true) => ExitCode::SUCCESS,
        Ok(false) => ExitCode::from(1),
        Err(problem) => {
            eprintln!("{problem}");
            ExitCode::from(2)
        }
    }
}

//! The files in a folder. It stands alone because Rattle's reference route cannot translate the
//! library's listing yet.

use std::fs;

/// The names of the files in `folder` that end in `ending`, in order.
pub fn files(folder: &str, ending: &str) -> Vec<String> {
    let mut found = Vec::new();
    if let Ok(entries) = fs::read_dir(folder) {
        for entry in entries.flatten() {
            if let Some(name) = entry.file_name().to_str()
                && name.ends_with(ending)
            {
                found.push(String::from(name));
            }
        }
    }
    found.sort();
    found
}

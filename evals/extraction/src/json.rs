//! Reads and writes JSON. Objects keep the order of their keys, so what is written can be compared.

#[derive(Clone, Debug, PartialEq)]
pub enum Value {
    Null,
    Bool(bool),
    /// As written: nothing here calculates with a number it was given.
    Number(String),
    Text(String),
    List(Vec<Value>),
    Object(Vec<(String, Value)>),
}

const DEEPEST: usize = 100;

impl Value {
    pub fn get(&self, key: &str) -> Option<&Value> {
        match self {
            Value::Object(entries) => entries.iter().find(|e| e.0 == key).map(|e| &e.1),
            _ => None,
        }
    }

    pub fn entries(&self) -> &[(String, Value)] {
        match self {
            Value::Object(entries) => entries,
            _ => &[],
        }
    }

    pub fn list(&self) -> &[Value] {
        match self {
            Value::List(items) => items,
            _ => &[],
        }
    }

    pub fn text(&self) -> Option<&str> {
        match self {
            Value::Text(text) => Some(text),
            _ => None,
        }
    }

    /// The value as JSON, two spaces for each level.
    pub fn write(&self) -> String {
        let mut out = String::new();
        self.write_at(0, &mut out);
        out.push('\n');
        out
    }

    fn write_at(&self, depth: usize, out: &mut String) {
        match self {
            Value::Null => out.push_str("null"),
            Value::Bool(true) => out.push_str("true"),
            Value::Bool(false) => out.push_str("false"),
            Value::Number(number) => out.push_str(number),
            Value::Text(text) => write_text(text, out),
            Value::List(items) if items.is_empty() => out.push_str("[]"),
            Value::List(items) => {
                out.push('[');
                for (n, item) in items.iter().enumerate() {
                    new_line(n > 0, depth + 1, out);
                    item.write_at(depth + 1, out);
                }
                new_line(false, depth, out);
                out.push(']');
            }
            Value::Object(entries) if entries.is_empty() => out.push_str("{}"),
            Value::Object(entries) => {
                out.push('{');
                for (n, (key, value)) in entries.iter().enumerate() {
                    new_line(n > 0, depth + 1, out);
                    write_text(key, out);
                    out.push_str(": ");
                    value.write_at(depth + 1, out);
                }
                new_line(false, depth, out);
                out.push('}');
            }
        }
    }
}

fn new_line(comma: bool, depth: usize, out: &mut String) {
    if comma {
        out.push(',');
    }
    out.push('\n');
    for _ in 0..depth {
        out.push_str("  ");
    }
}

fn write_text(text: &str, out: &mut String) {
    out.push('"');
    for c in text.chars() {
        match c {
            '"' => out.push_str("\\\""),
            '\\' => out.push_str("\\\\"),
            '\n' => out.push_str("\\n"),
            '\r' => out.push_str("\\r"),
            '\t' => out.push_str("\\t"),
            c if (c as u32) < 0x20 => out.push_str(&format!("\\u{:04x}", c as u32)),
            c => out.push(c),
        }
    }
    out.push('"');
}

pub fn text(text: &str) -> Value {
    Value::Text(String::from(text))
}

pub fn number(number: usize) -> Value {
    Value::Number(format!("{number}"))
}

pub fn object(entries: Vec<(&str, Value)>) -> Value {
    Value::Object(entries.into_iter().map(|(key, value)| (String::from(key), value)).collect())
}

/// Reads one JSON value, or says what is wrong and in which line.
pub fn read(source: &str) -> Result<Value, String> {
    let mut reader = Reader { bytes: source.as_bytes(), source, at: 0 };
    reader.skip();
    let value = reader.value(0)?;
    reader.skip();
    if reader.at < reader.bytes.len() {
        return Err(reader.wrong("something follows the value"));
    }
    Ok(value)
}

struct Reader<'a> {
    bytes: &'a [u8],
    source: &'a str,
    at: usize,
}

impl Reader<'_> {
    fn peek(&self) -> u8 {
        if self.at < self.bytes.len() { self.bytes[self.at] } else { 0 }
    }

    fn skip(&mut self) {
        while matches!(self.peek(), b' ' | b'\n' | b'\r' | b'\t') {
            self.at += 1;
        }
    }

    fn wrong(&self, what: &str) -> String {
        let end = self.at.min(self.bytes.len());
        let line = 1 + self.bytes[..end].iter().filter(|b| **b == b'\n').count();
        format!("line {line}: {what}")
    }

    fn word(&mut self, word: &str, value: Value) -> Result<Value, String> {
        if self.bytes[self.at..].starts_with(word.as_bytes()) {
            self.at += word.len();
            Ok(value)
        } else {
            Err(self.wrong("not a value"))
        }
    }

    fn value(&mut self, depth: usize) -> Result<Value, String> {
        if depth > DEEPEST {
            return Err(self.wrong("nested too deeply"));
        }
        match self.peek() {
            b'{' => self.object(depth),
            b'[' => self.list(depth),
            b'"' => Ok(Value::Text(self.string()?)),
            b't' => self.word("true", Value::Bool(true)),
            b'f' => self.word("false", Value::Bool(false)),
            b'n' => self.word("null", Value::Null),
            b'-' | b'0'..=b'9' => {
                let start = self.at;
                while matches!(self.peek(), b'-' | b'+' | b'.' | b'e' | b'E' | b'0'..=b'9') {
                    self.at += 1;
                }
                Ok(Value::Number(String::from(&self.source[start..self.at])))
            }
            _ => Err(self.wrong("not a value")),
        }
    }

    fn object(&mut self, depth: usize) -> Result<Value, String> {
        let mut entries: Vec<(String, Value)> = Vec::new();
        self.at += 1;
        self.skip();
        if self.peek() == b'}' {
            self.at += 1;
            return Ok(Value::Object(entries));
        }
        loop {
            self.skip();
            if self.peek() != b'"' {
                return Err(self.wrong("a name in quotes belongs here"));
            }
            let key = self.string()?;
            if entries.iter().any(|e| e.0 == key) {
                return Err(self.wrong(&format!("'{key}' is given twice")));
            }
            self.skip();
            if self.peek() != b':' {
                return Err(self.wrong("a colon belongs here"));
            }
            self.at += 1;
            self.skip();
            let value = self.value(depth + 1)?;
            entries.push((key, value));
            self.skip();
            match self.peek() {
                b',' => self.at += 1,
                b'}' => {
                    self.at += 1;
                    return Ok(Value::Object(entries));
                }
                _ => return Err(self.wrong("a comma or '}' belongs here")),
            }
        }
    }

    fn list(&mut self, depth: usize) -> Result<Value, String> {
        let mut items = Vec::new();
        self.at += 1;
        self.skip();
        if self.peek() == b']' {
            self.at += 1;
            return Ok(Value::List(items));
        }
        loop {
            self.skip();
            items.push(self.value(depth + 1)?);
            self.skip();
            match self.peek() {
                b',' => self.at += 1,
                b']' => {
                    self.at += 1;
                    return Ok(Value::List(items));
                }
                _ => return Err(self.wrong("a comma or ']' belongs here")),
            }
        }
    }

    fn string(&mut self) -> Result<String, String> {
        let mut out = String::new();
        self.at += 1;
        let mut start = self.at;
        loop {
            if self.at >= self.bytes.len() {
                return Err(self.wrong("a text has no end"));
            }
            match self.bytes[self.at] {
                b'"' => {
                    out.push_str(&self.source[start..self.at]);
                    self.at += 1;
                    return Ok(out);
                }
                b'\\' => {
                    out.push_str(&self.source[start..self.at]);
                    self.at += 1;
                    out.push(self.escaped()?);
                    start = self.at;
                }
                b if b < 0x20 => return Err(self.wrong("a line ends inside a text")),
                _ => self.at += 1,
            }
        }
    }

    fn escaped(&mut self) -> Result<char, String> {
        let c = self.peek();
        self.at += 1;
        Ok(match c {
            b'"' => '"',
            b'\\' => '\\',
            b'/' => '/',
            b'b' => '\u{8}',
            b'f' => '\u{c}',
            b'n' => '\n',
            b'r' => '\r',
            b't' => '\t',
            b'u' => {
                let first = self.hex()?;
                let code = if (0xd800..0xdc00).contains(&first)
                    && self.bytes[self.at..].starts_with(b"\\u")
                {
                    self.at += 2;
                    let second = self.hex()?;
                    if !(0xdc00..0xe000).contains(&second) {
                        return Err(self.wrong("half a character"));
                    }
                    0x10000 + (first - 0xd800) * 0x400 + (second - 0xdc00)
                } else {
                    first
                };
                match char::from_u32(code) {
                    Some(c) => c,
                    None => return Err(self.wrong("half a character")),
                }
            }
            _ => return Err(self.wrong("an unknown escape")),
        })
    }

    fn hex(&mut self) -> Result<u32, String> {
        let mut code = 0;
        for _ in 0..4 {
            let digit = match (self.peek() as char).to_digit(16) {
                Some(digit) => digit,
                None => return Err(self.wrong("four hexadecimal digits belong here")),
            };
            code = code * 16 + digit;
            self.at += 1;
        }
        Ok(code)
    }
}

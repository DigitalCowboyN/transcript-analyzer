# DA-ORIG Original

- **Kind:** Entity
- **Owner:** EL-INTAKE
- **Relates to:** DA-CONV
- **Meaning:** The text of a conversation as it was received.

## Fields

| Field | Holds |
| --- | --- |
| Bytes | the file or text as received |
| Text | the bytes read as characters; every position counts in this |
| Encoding | how the bytes were read |
| Fingerprint | made from the bytes |
| Came with it | timed passages, labels, and confidences from a transcriber, by position |
| Unreadable | places that could not be read |

## DR-ORIG-001 Count positions one way

The original shall have one text in which every position in the system is counted, by character from the start.

- **Derived:** Places kept by one part and used by another would not agree if they counted differently.
- **Verification:** Test
- **Acceptance:** A place stored by each component that makes one cuts the same words from the text.

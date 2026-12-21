# IF-COPY Backup copies

- **Kind:** Data
- **Provided by:** EX-VAULT
- **Used by:** EL-BACKUP
- **Responsibility:** Keep encrypted copies of the lasting records, and give them back.

## Definition

Write a copy, list copies, read a copy, delete a copy. The storage never holds the key.

## DR-COPY-001 Keep the key elsewhere

Backup copies shall be encrypted before they leave, with a key kept apart from the backup storage.

- **Satisfies:** DR-STORE-003
- **Verification:** Test
- **Acceptance:** A copy taken straight from backup storage is unreadable.

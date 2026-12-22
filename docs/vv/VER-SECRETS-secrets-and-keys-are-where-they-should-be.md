# VER-SECRETS Secrets and keys are where they should be

- **Verifies:** DR-SIGNIN-001, DR-RECS-002, DR-AIP-001, DR-STORE-003
- **Method:** Inspection
- **Level:** Item test
- **Purpose:** Show that a stolen file or an everyday credential opens little.

## Procedure

List every credential with what holds it and what it allows. Read a disk and a backup file without the key. Look for a password field in every request and table.

## Pass when

No credential is in a source file, log, message, or reply, the everyday one cannot delete an original or a log entry, the files cannot be read, and there is no password field.

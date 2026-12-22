# VER-RECIPE The key names the inputs

- **Verifies:** DR-RECIPE-001
- **Method:** Test
- **Level:** Unit test
- **Purpose:** Show that a result is reused only when nothing it depends on changed.

## Procedure

Build the key twice from the same inputs, then change each input in turn, then only the time and the person.

## Pass when

Only a changed input changes the key.

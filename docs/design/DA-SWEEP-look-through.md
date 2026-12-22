# DA-SWEEP Look-through

- **Kind:** Entity
- **Owner:** EL-STEPS
- **Relates to:** DA-LENSDEF, DA-RUN, DA-CONV, DA-PROJ
- **Meaning:** One analysis looking through many past conversations of a project, asked for once.

## Fields

| Field | Holds |
| --- | --- |
| Asked for by, at | a person, or an assistant for a person |
| Analysis | its name and version |
| Choice | as it was made: all, or by date, kind, participant, likely content, or by hand |
| List | the conversations the choice came to at the start, and the number of the project's last entry then |
| Left out | each with the reason: analysis not agreed to, sending out not agreed to, not readable |
| Coming ones too | yes or no |
| For each on the list | not yet, looked through (its run), passed over (its share), or failed (the reason) |
| Judged | how many of the first results people marked right, wrong, or missing |
| Expected, actual | cost and time |
| State | see SM-THROUGH |

A choice over several projects makes one of these in each, shown together.

## DR-SWEEP-001 Name what it came to

A look-through shall hold both the choice as it was made and the list of conversations it came to.

- **Satisfies:** REQ-13.5.5
- **Rationale:** "All interviews" comes to more of them next month.
- **Acceptance:** A month and ten interviews later, a look-through of all interviews still names those it looked through, and offers the ten.

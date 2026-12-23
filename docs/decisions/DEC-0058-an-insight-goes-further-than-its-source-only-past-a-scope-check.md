# DEC-0058 An insight goes further than its source only past a scope check

- **Status:** Accepted
- **Date:** 2026-12-23
- **Decided by:** Owner ("does not require a person. It does require a check on scope", 2026-12-23), who had asked for the need: "access to certain insights about a tool from a board meeting"
- **Applies to:** trace down from UC-18.4; EL-RELEASE; from EL-RELEASE follow parts, provides, owns

## Context

Some insights need the whole meeting, and the people who need them may see none of it. The rule that an insight is as open as the least open of its sources (DEC-0056) would keep it from
them for good. Having a person read every one of them would keep most of them back too, since nobody has the time.

## Decision

An insight has a **scope**: who may have it, and what it tells them. Before it goes to anybody who may not see what it rests on, the system compares its scope with that of its sources.

| The check finds | Then |
| --- | --- |
| The scope does not grow | It is shown, as any insight is |
| It grows a little | It goes out without waiting |
| It grows a lot | It waits until a person says yes |
| The check could not be made | It waits as well |

No text goes out unchecked, and one that was changed is checked again.

What counts as a lot is DEC-0060. That every growth is recorded and told is DEC-0061. What becomes of the words is DEC-0062.

## Alternatives considered

- **A person reads and releases each one**: what was proposed first. Nothing leaves unread. But every insight costs somebody a minute, most of them hold nothing to worry about, and whoever says yes all day
  stops reading.
- **No check, since the insight is not the source**: quick. But "due in April, because engineering gets a new head" tells what was closed.
- **Only ever open parts**: nothing to check. Then what follows from the whole can never be told, and people tell it in the corridor.

## Consequences

- A person's time goes where the scope grows a lot.
- Some text will go out by itself that its custodian would have held back. They hear of it at once and can end it. It cannot be called back from someone's memory.
- An insight that rests only on an opened part needs none of this.

## Revisions

- 2026-12-23: was "An insight goes further than its source only when a person releases it". The owner asks for a check on scope instead, with a person only where the scope grows a lot, and for the rule to be broken out.

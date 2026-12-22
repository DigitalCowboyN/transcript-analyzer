# IF-OUTSIDE Outside work

- **Kind:** Call
- **Provided by:** EL-GATE
- **Used by:** EL-SPEAK, EL-TOPIC, EL-EXT, EL-JOIN, EL-SECOND, EL-SYN, EL-MASK
- **Responsibility:** Have an outside service do one piece of analysis.

## Definition

Takes the purpose, method version, conversations used, instructions, material, shape wanted, and
whether someone is waiting. It can also take means to look things up: the service then asks for
one, the caller answers, and so on for a set number of rounds.
Returns the result in that shape with the method that made it and the use it took; or a failure
marked short or lasting with a reason. Reasons: service not approved, use not permitted, over the
spending limit, unavailable, refused by the service, reply does not fit.

## DR-OUTSIDE-001 Name every conversation used

Each request for outside work shall name every conversation whose content it holds.

- **Satisfies:** DR-GATE-002, DR-GATE-003
- **Verification:** Test
- **Acceptance:** A request with content it does not account for is refused.

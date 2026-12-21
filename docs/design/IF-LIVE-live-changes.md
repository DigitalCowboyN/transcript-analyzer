# IF-LIVE Live changes

- **Kind:** Stream
- **Provided by:** EL-API
- **Used by:** EL-WLIVE
- **Carries:** DA-NEWS
- **Technology:** Server-sent events (DEC-0022, proposed)
- **Responsibility:** Push changes in a project to those viewing it.

## Definition

One stream for each project on screen. Each change says what kind it is, what it touches, its
new version, and its number in order. Kinds: progress, findings produced, correction, conflict,
note, theme changed, conversation added or removed, access ended.

## DR-LIVE-001 Resume from a number

The live stream shall send everything after a given change number when a viewer returns, or say that they need to load again.

- **Satisfies:** DR-WLIVE-002
- **Verification:** Test
- **Acceptance:** After a break with three changes, exactly those three arrive, and after a very long one, the reply says to load again.

## DR-LIVE-002 End with access

The live stream shall close as soon as the viewer's access ends.

- **Satisfies:** DR-SYS-005
- **Verification:** Test
- **Acceptance:** Withdrawing access closes an open stream before the next change is sent.

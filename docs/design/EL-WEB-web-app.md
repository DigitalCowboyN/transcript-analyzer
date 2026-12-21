# EL-WEB Web app

- **Level:** Software item
- **Parent:** EL-SYS
- **Technology:** TypeScript, React (DEC-0019, proposed)
- **Responsibility:** Let people add, read, correct, ask about, and share conversations and findings.

## Overview

Runs wholly in the browser, from plain files the front door hands out, and reaches everything through
the analysis service. Its components follow what people do rather than how the data is laid out.

## DR-WEB-001 Decide nothing about access

The web app shall show and allow only what the analysis service returns as allowed.

- **Satisfies:** DR-SYS-005
- **Rationale:** A rule enforced only in a browser is not enforced.
- **Verification:** Test
- **Acceptance:** Requests forged past the interface are refused by the service, and the app holds no list of rights of its own.

## DR-WEB-002 Keep no conversation content on the device

The web app shall leave no conversation content on a person's device after they sign out.

- **Satisfies:** DR-SYS-005
- **Verification:** Test
- **Acceptance:** After sign-out, browser storage and cache hold no text from any reference conversation.

## DR-WEB-003 Say what went wrong

The web app shall show the reason the service gives for any refusal or failure, next to what the person was doing.

- **Satisfies:** REQ-01.1.4, REQ-10.2.1
- **Verification:** Test
- **Acceptance:** Each refusal and failure in the service's published list appears in the app with its reason.

# POL-0006 Policies rest on decisions

- **Applies to:** domain Policies
- **Mode:** Warn
- **Check:** rests-on-decision
- **Status:** Active
- **Rests on:** DEC-0008
- **Date:** 2026-12-20

## Rule

Every active policy names, in `Rests on`, at least one accepted decision that it enforces.

## Why

A policy enforces a choice. With no decision behind it, nobody can say why it holds, and when
the decision changes, nothing shows that the policy should change too.

## What it flags

An active policy whose `Rests on` is missing or names no decision, or names one that is
proposed, withdrawn, or superseded. Retired policies are skipped.

## How to resolve

Name the decision the policy enforces. If that decision was superseded, rest the policy on the
one that replaced it, or retire the policy. If no decision exists yet, record one.

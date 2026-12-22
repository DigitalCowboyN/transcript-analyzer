# EL-LANG Language plugin

- **Level:** Software item
- **Parent:** EL-SYS
- **Technology:** A folder of text and JSON files (DEC-0028, proposed)
- **Responsibility:** Give the pipeline what it needs to analyze one language.

## Overview

One plugin per added language, all in the same published shape (IF-PLUGIN). English has the same
shape and ships with the service (EL-EN). A plugin is data: how the language is written, what a good
finding looks like in it, and conversations to measure it by. The outside service supplies the
knowledge of the language itself.

## DR-LANG-001 Stand alone

A language plugin shall install, upgrade, and uninstall without a change to any other software item.

- **Satisfies:** DR-SYS-013
- **Met by:** the whole: it is a folder of data that nothing else refers to by name (DR-PLUGIN-001)
- **Acceptance:** Doing each with a trial plugin leaves every other item's files and settings unchanged.

## DR-LANG-002 Name its reference conversations

A language plugin shall name the reference conversations that measure its language.

- **Satisfies:** REQ-08.1.6
- **Acceptance:** A plugin naming none is loaded as unmeasured.

## DR-LANG-003 Hold no code

A language plugin shall hold nothing that the service, or the machine it is installed on, runs.

- **Derived:** Whoever knows a language can then write a plugin, and installing one needs no trust in its author's code.
- **Met by:** every part
- **Acceptance:** A plugin with a program added to it is refused at start, naming the file.

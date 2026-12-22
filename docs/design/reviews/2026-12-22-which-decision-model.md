# Which decision model, and is it any good?

The owner pointed out that there are plenty of open decision models beside Jev and Nemotron, that one of them could run the trial of [DEC-0051](../../decisions/DEC-0051-how-meaning-is-judged-is-settled-by-a-trial.md), and then:

> Make sure its a valid test. Just because its small does not mean it will work well.

So this note has two parts: which models there are, and a check that a model has to pass before the trial may use it. The pass marks were written down before any model had answered a question that counts.

## What there is

Figures from [JevBench](https://github.com/fstandhartinger/jevbench/tree/main/results/v1.4.2.2), a benchmark run by none of these makers (version 1.4.2.2). *Public* is 231 questions anyone can look up. *Sealed* is 308 harder ones that were never published, on which guessing gets 29%, and where five points either way are chance.

| Model | Open | Public | Sealed |
| --- | --- | --- | --- |
| Jev 1.13, from TypeSafe AI | no | 87% | 37% |
| Plumb 4B | yes | 90% | 38% |
| Imajev 4B | yes | 86% | 37% |
| [decider 4B](https://github.com/Mapika/decider), version 2 | yes | 84% | 35% |
| Gemma 4 12B, untrained for it, read as a decision model | yes | 88% | 34% |
| Gemma 4 31B, behind a hosted service (Autoloops) | the model only | 93% | 46% |
| decider 2B | yes | 71% | 25% |
| A language model that thinks first: DeepSeek V4.1 Flash | yes | 98% | 95% |

1. **The owner is right.** Open models of a few gigabytes are level with Jev.
2. **Too small does not work.** At two billion parameters a model falls behind on plain questions already.
3. **On hard questions no decision model is good, Jev included.** Where dates, conditions, or several steps have to be put together, the small ones hardly beat guessing and the best gets 46%. A language model that thinks first gets nearly all of them. So a decision model may be asked plain questions only, and whether ours are plain has to be shown.

## What the settings give away

decider answers yes-or-no questions as shipped with shares pushed to 0 or 1, because a benchmark counts doubt as a mistake. Its [own notes](https://huggingface.co/Mapika/decider-12b) say that such shares neither rank nor hold, and which setting to use instead. A model that has to mean it when it says how sure it is (REQ-16.3.3) must not be used that way. The check puts every question as a choice, which that setting does not touch.

## The check

**Is it set up right?** It answers the public questions of JevBench, and has to get as many right as its maker reports for the same file, give or take four.

**Is it any good at our kind of question?** It answers 587 questions about 12 real meetings that people have marked ([REF-MEETINGS](../../vv/REF-MEETINGS-real-meetings-marked-by-people.md)).

| Question | How it is made fair |
| --- | --- |
| Does this "yeah" agree, or only listen? | 200, with the same words on both sides, so that the words alone give nothing away |
| Which of six things does this statement do? | 187, three words or longer, about equally many of each |
| Which of six earlier statements does it respond to? | 200, equally often the nearest, the second, the third, and the fourth |

**To compare with.** Guessing, simple counting methods taught on 51 other meetings, and a language model that read 90 of the same questions blind.

| | Listening or agreeing | What it does | Which it answers, as in real life |
| --- | --- | --- | --- |
| Without looking around the statement | 50% | 80% | 68% (always the nearest) |
| Counting, with what is before and after | 71% | 74% | 58% |
| A language model (Claude, 50 and 40 questions) | 76% | not asked | 90% |

The people who marked could hear the voices. Reading alone therefore cannot reach 100% on the first, and the language model shows about how far it gets.

**Pass marks, for each kind of question by itself.**

1. Better than the first row, and not by chance: the lower end of the 95% range lies above it.
2. The third it is surest of is right at least 15 points more often than the third it is least sure of.
3. The same answer in at least 85% when the options are turned around.

All three: fit for the trial. The first only: its answers may be used, its shares not. Not the first: not fit for that kind of question.

**Wording.** Forty questions from other meetings showed that the wording decides a lot. Asked one way, decider 4B took listening for agreeing in 17 cases of 20, the mistake this project fears most. Asked another way, in 9 of 20. So every model gets four wordings on those forty, and takes its best into the check.

## Results

Not in yet. The models under check are decider 4B, decider 2B, and Gemma 4 12B, so that size can be seen for what it is worth.

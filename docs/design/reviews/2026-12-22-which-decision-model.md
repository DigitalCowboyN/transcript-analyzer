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

These three came first, and they mostly count right and wrong. The owner on the first practice results:

> Even a false positive can be routed if it comes with a probability. One of the possibilities for routing is simply to have an LLM pass over content below a certain threshold. [...] "I dont know" say 20% or "maybe" say 40%, gives you more data than yes or no.

So two more were added. The 4B had begun seconds before; none of its answers had been read.

4. **It steers.** Sorted by how sure it is, the surer half holds at most a third of all its mistakes. Shares that say nothing would leave half of them there.
5. **It holds.** After one correction learned on other meetings, what it says and what proves right differ by at most 10 points on average.

| What it passes | What it is good for |
| --- | --- |
| 3 and 4 | going first, and sending what is unsure to somebody else |
| 5 as well | shares that may be shown to people and handed on as they are |
| 1 as well | answers that may stand without being passed on |

Failing the first mark no longer rules a model out. It does not need the last word to be of use. Reported besides: every threshold with how much it lets stand and how many mistakes it passes on; the mistakes made with
certainty, which nothing can pass on; and what comes out when the unsure ones go to a language model.

**Wording.** Forty questions from other meetings showed that the wording decides a lot. Asked one way, decider 4B took listening for agreeing in 17 cases of 20, the mistake this project fears most. Asked another way, in 9 of 20. So every model gets four wordings on those forty, and takes its best into the check.

## What practice shows

Decider 4B on questions from other meetings. The lines were drawn while looking at these same answers, so they flatter. The check draws them on other meetings.

| Question | Right in all | Line | Stand | Of those right | Passed on | Mistakes among them |
| --- | --- | --- | --- | --- | --- | --- |
| Which earlier statement does it answer? | 29 of 40 | 60% | 17 | 16 | 23 | 10 of 11 |
| What does it do? | 29 of 36 | 70% | 18 | 17 | 18 | 6 of 7 |
| Agree, or only listen? (best wording) | 26 of 40 | 80% | 23 | 16 | 17 | 7 of 14 |

By right and wrong, the first two look middling. By their shares they are useful: about half of the questions can stand, nearly all of them right, and nearly every mistake is in the other half. The third is the other way round. Its shares
point to a mistake no better than a coin would, and it is often wrong while sure.

## Results

Not in yet. The models under check are decider 4B, decider 2B, and Gemma 4 12B, so that size can be seen for what it is worth.

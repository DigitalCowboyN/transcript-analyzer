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

**It is set up right.** Decider 4B, version 3, got 190 of the 231 public questions right: 48 of 48 easy ones, 71 of 72 standard ones, and 71 of 111 hard ones. That is
[what its maker reports](https://huggingface.co/Mapika/decider-4b) on each of the three, to the last figure. So what follows is what this model can do, and not a fault in how it was run.

**Decider 4B, 587 questions: it may go first for one kind of question out of three.**

| | What it does | Which it answers | Listening or agreeing |
| --- | --- | --- | --- |
| Right in all, once corrected | 138 of 187, 74% | 108 of 200, 54% (as in real life 68%) | 109 of 200, 55% |
| 1. Better than without looking around | no (80%) | no (68%) | no (50%, within chance) |
| 2. The surest third against the least sure | yes: 95 to 45% | yes: 68 to 44% | yes, just: 64 to 45% |
| 3. The same when turned around | yes, 90% | no, 82% | yes, 91% |
| 4. **It steers**: mistakes left in the surer half | **yes, 18%** | no, 38% | no, 52% |
| 5. It holds, after correction | yes, off by 6 points | yes, off by 5 | yes, off by 4 |
| Good for | going first, with shares that may be shown | nothing yet | nothing yet |

What its shares are worth, once corrected on other meetings:

| Let stand from | What it does: stand, of those right | Mistakes passed on | Which it answers: stand, right | Mistakes passed on | Listening or agreeing: stand, right | Mistakes passed on |
| --- | --- | --- | --- | --- | --- | --- |
| 60% | 148 of 187, 84% | 26 of 49 | 70 of 200, 65% | 68 of 92 | 72 of 200, 58% | 61 of 91 |
| 70% | 134, 85% | 30 | 40, 67% | 79 | 11, 72% | 88 |
| 80% | 103, 89% | 38 | 13, 69% | 88 | none | 91 |
| 90% | 56, 94% | 46 | 1, 0% | 91 | none | 91 |

1. **For what a statement does, the owner's idea works.** Its shares run from 95% down to 49%, and what proves right runs with them from 95% to 32%. More than half of the statements can stand at nine in ten right, and
   three quarters of the mistakes are among those passed on. Three of 187 mistakes were made at 90% or more, which nothing would catch.
2. **For the "okay" it says that it does not know.** Corrected, 19 of 20 of its shares are below 70%. That is honest, and of no help: everything would go to the next judge. On the 50 that a language model read too, no way of dividing the work did better than the
   language model by itself, with 38.
3. **For which statement a reply answers, it falls short of two marks, one of them closely.** It also leans to the nearest one.
4. **Practice had flattered.** On 40 questions, which statement is answered looked like its strength (16 of 17 right above the line). On 200 it is not.

### What teaching does

The counting methods know no language. They were taught on 51 meetings that people had marked. The 4B was used as it comes. Put to marks 4 and 5 as well, which was thought of only after the results were in:

| | What it does | Listening or agreeing |
| --- | --- | --- |
| Counting: right in all | 149 of 187, 80% | 141 of 200, 71% |
| Mistakes left in the surer half | 8% | 39% |
| Off by | 5 points | 9 points |
| Decider 4B: right, mistakes left in the surer half | 74%, 18% | 55%, 52% |

Counting words does better than a model of four billion parameters, with better shares. Where the two agree on what a statement does, 120 of 133 are right (90%). So having seen marked examples of this kind of talk counts for more here than size.
It is a lead and not a verdict: both were tried on meetings of the same few groups the teaching came from.

### What follows

- Decider 4B may take part in the trial for what a statement does, going first (way F of DEC-0051). For the two others it may not.
- **The next one to check is a decision model taught on marked meetings.** The marks for it are the same five, and the counting methods are what it has to beat.
- Decider 2B and Gemma 4 12B have not been run. After this, they would show what size is worth, which now matters less.
- Not shown: how any of this carries over to interviews, to other groups, or to what was meant in full.

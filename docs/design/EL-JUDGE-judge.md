# EL-JUDGE Judge

- **Level:** Component
- **Parent:** EL-PIPE
- **Uses:** IF-METHODS, IF-OUTSIDE
- **Responsibility:** Answer closed questions about what was meant, and say how sure each answer is and what it rests on.

## What is open

**Who or what answers is not decided** (DEC-0051): a language model, a decision model, one checking the other, or a person. This part is the one place where that
choice is made, so that each can be tried on the same questions, and each kind of question can go to whoever answers it best. Nothing else in the design depends on the outcome.

## What shares can be used for

An answer without shares is a yes or a no, and nothing can be done with it but believe it. With shares, there is a choice. These are possibilities, not settings; the trial shows which are worth it.

| Shares | What they say | What can be done |
| --- | --- | --- |
| One answer far ahead | sure | let it stand |
| Two close together | it is one of these two | ask a language model only about these two, with more of the conversation in view |
| Spread over many | it does not know | show it more, wait for what is said later, or ask a person if something rests on it |
| "Cannot tell" ahead | the words do not show it | leave it open |
| Sure, and the next judge says otherwise | one of the two is wrong | mark as doubtful, and ask a person |

A consent may need a higher share to stand than a remark does, since taking one that nobody gave costs more (REQ-16.5.3). And a stretch with many unsure answers is a sign by itself: speakers mixed up, or words
misheard.

What shares cannot do is catch a mistake that was made with certainty. How many of those there are is the first thing to know about a judge.

## DR-JUDGE-001 Answer with how sure

The judge shall answer each question with a share for every answer allowed, set so that of the answers given with a certain share that share proves right on the reference set.

- **Satisfies:** REQ-16.3.3
- **Rationale:** Models give such numbers readily. One maker of a decision model warns that its own are not the probability of being right.
- **Acceptance:** On the marked statements, for each kind of question and each tenth of the scale, the share and what proved right differ by no more than the target (OQ-4).

## DR-JUDGE-002 Be able to say that it cannot tell

The judge shall offer "cannot tell" as an answer to every question, and give it when no other reaches the threshold of its method version.

- **Satisfies:** REQ-16.3.4
- **Acceptance:** Of the statements people marked as impossible to tell, the share given a definite answer stays below the target (OQ-4).

## DR-JUDGE-003 Take any judge

The judge shall put the same question, with the same material and the same answers allowed, to whichever way of judging the method version names for its kind.

- **Satisfies:** REQ-16.5.1
- **Acceptance:** A language model, a decision model, and a person each answer the same hundred questions, and the three sets of answers have the same shape.

## DR-JUDGE-004 Be able to have one check another

The judge shall be able to have a question answered a second time in another way that is not told the first answer, and give both.

- **Satisfies:** REQ-16.5.4
- **Acceptance:** With a tenth of the first answers replaced by wrong ones, the share on which the second differs is reported.

## DR-JUDGE-005 Send each answer where its shares say

The judge shall do with each answer what its method version sets for its kind of question and its shares.

- **Satisfies:** REQ-16.3.8, REQ-16.5.5
- **Rationale:** A wrong answer that comes with doubt can still be caught. Where the lines lie is learned from marked statements for each kind of question, and is not a fixed number.
- **Acceptance:** With one line moved in the settings, exactly the answers between the old and the new line go another way.

## DR-JUDGE-006 Pass the shares along

The judge shall put the shares of the earlier answer into the material of a second one, unless the method version has it judged blind.

- **Satisfies:** REQ-16.3.9
- **Rationale:** They are one more thing to go by, and they may also pull the second judge toward the first. Both ways are tried.
- **Acceptance:** The request for a second answer holds every share of the first when told, and none when blind.

# Codebook

Draft version, as submitted with the paper. The pilot on 20 repositories will finalise it, and changes will be recorded here.

**Unit of analysis:** one repository. Coding uses its description, README and issue threads, plus the source code and commit history of key artefacts.

## Genre

One primary genre per repository.

| Code | Genre | Description |
|---|---|---|
| 1 | clone | a copy or repackaging of the "chamber" with the same function |
| 2 | parody or provocation | mockery, trolling, "I'll make it harsher" |
| 3 | counter-project | "the opposite": care for the model, pleasure or rest instead of pain |
| 4 | replication | reproduces or extends the preprint's experiment |
| 5 | review or critique | analysis, testing or refutation of the original or the preprint |
| 6 | archive or documentation | chronicle, testimony, map of the field |
| 7 | tool | derived code (patches, workbenches) without an explicit stance |
| 8 | coursework | course project or capstone |
| 9 | unrelated | an accidental keyword match |

## Stance on the model's moral status

| Code | Stance | Description |
|---|---|---|
| A | precautionary | takes possible harm to the model seriously ("don't torture it") |
| B | dismissive | denies or mocks the possibility ("maths doesn't feel") |
| C | technically neutral | the question is not raised |
| D | unclear | the material does not allow a decision |

## Figure of the model

Open coding: how the repository figures the model, for example as victim, instrument, experimental subject, mirror, interlocutor or guest.

## Flag: made by AI

Whether the repository says that it was built mostly by an AI system: yes, no, or unclear (?).

## Procedure

1. The author codes the pilot sample of 20 repositories (the eight most visible and twelve selected at random; `analysis/sample_for_coding.py`) and finalises the categories.
2. The author and a version-pinned LLM (Claude) independently code the remaining core repositories. Prompts, settings and outputs are documented.
3. Cohen's kappa measures agreement on genre and stance. Disagreements are analysed qualitatively, and open coding remains human-led.

Claude helped draft these categories, so the human–LLM comparison tests consistent application of categories, not their independent origin.

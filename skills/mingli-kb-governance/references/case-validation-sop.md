# Case Validation SOP

Use this file for 命例, 案例, case pools, verification queues, blind tests, and benchmark mappings.

## Case Card Minimum

A case card or case section should record:

- source identity and recoverable path;
- chart or input facts used for judgment;
- verified real-world event or answer label;
- rule or structure being tested;
- reasoning chain from condition to conclusion;
- what the case cannot prove;
- whether the case was seen before the rule was written.

## Case Tiers

| Tier | Meaning | Use |
|---|---|---|
| Tier 1 | Complete input facts and verified event | Strong support for bounded rules |
| Tier 2 | Mostly complete facts, some uncertainty | Medium support; avoid exact claims |
| Tier 3 | Incomplete chart, ASR/OCR, anecdote, derived example | Illustration only |

## Blindness Rules

- If a rule was built from a case, that case is self-consistency evidence, not independent validation.
- If the answer label was visible during method construction, do not call the result blind.
- If a model has seen the same case in few-shot context, mark the result few-shot or contaminated.
- For repeat benchmark use, keep training cases and validation cases separate whenever possible.

## Promotion Use

A case can support promotion when it tests a bounded claim and includes both hit and miss handling. Multiple same-source cases increase confidence less than cross-source cases.

Do not use cases to promote:

- exact child count;
- exact marriage count;
- death or severe illness;
- jail/fraud as deterministic fate;
- exact year when multiple trigger windows are plausible.

These can still be recorded as `candidate` evidence and used to design later tests.

## Case-to-Rule Trace

Use this trace when reporting:

```text
source case -> extracted facts -> tested structure -> matched/missed event -> rule effect -> level/status decision
```

Name the point where the case stops supporting the rule. This is usually the most important sentence in the review.

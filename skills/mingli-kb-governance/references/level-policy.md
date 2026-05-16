# Level Policy

Use this file when assigning or reviewing `knowledge_category`, `canonical_layer`, `status`, or `level`.

## Recommended Frontmatter

```yaml
knowledge_category: 基础理论 | 应用技法 | 实战案例 | 治理 | 来源摘要
level: L1 | L2 | L3
canonical_layer: source | summary | concept | method | application | verification | index | governance
status: raw_only | summary_only | partial | integrated | verified | candidate
source_refs: []
summary_refs: []
case_refs: []
applicable_domains: []
```

Do not require every old note to have every field before useful work can proceed. For new or rewritten governance-sensitive notes, prefer the full shape.

## Layers

| Layer | Role | Level use |
|---|---|---|
| `source` | Raw source, transcript, OCR, book chapter, video note | Do not use confidence level for claims; use provenance status |
| `summary` | Searchable source summary | Do not promote directly; it feeds main knowledge |
| `concept` | Reusable domain concept | Eligible for L1/L2/L3 |
| `method` | Judgment process, algorithm, workflow | Eligible for L1/L2/L3 |
| `application` | Domain-specific decision page | Eligible, but high-risk claims need verification |
| `verification` | Case pool, blind test, benchmark, validation note | Supports promotion; not itself proof of a universal rule |
| `index` | Navigation page | Level means entry importance only if legacy requires it; do not treat as claim confidence |
| `governance` | Policy, roadmap, matrix | Level means operational priority only if legacy requires it |

## Status

| Status | Meaning | Next action |
|---|---|---|
| `raw_only` | Source exists but no summary | Distill source first |
| `summary_only` | Summary exists but no main rule | Route to concept/method/application |
| `partial` | Some chain exists, coverage or backlink incomplete | Fill missing link or mark boundary |
| `integrated` | Source, summary, main page, and links are coherent | Add verification only where needed |
| `verified` | Claim has independent case, benchmark, blind-test, or cross-source support | Eligible for L1 if bounded |
| `candidate` | Useful but unproven, single-case, risky, or disputed | Keep out of high-confidence output |

## Levels

`L1` is highest confidence. Use it only for bounded reusable claims with strong provenance and verification.

`L2` is usable but bounded. Use it for source-backed methods with clear conditions, known limits, or incomplete independent validation.

`L3` is candidate or low-confidence. Use it for single-source, single-case, ASR/OCR-dependent, newly extracted, disputed, or high-risk claims.

## Promotion Requirements

Promote `L3 -> L2` when:

- source or summary refs are recoverable;
- the condition-to-conclusion chain is explicit;
- the note states applicability and non-applicability;
- it links to the correct concept/method/application page.

Promote `L2 -> L1` only when:

- evidence comes from more than one source type, or a source plus independent case/blind-test support;
- at least one failure mode or counterexample is documented;
- the rule is bounded enough to be used without overclaiming;
- high-risk outputs are phrased as risk, tendency, or review-first unless directly verified.

## Demotion Triggers

Demote or split claims when:

- a page uses exact-year, count, death, jail, divorce, miscarriage, or illness language without independent validation;
- a case is reused as both training material and proof without blind separation;
- a rule relies on unreviewed ASR/OCR or incomplete chart data;
- BaZi and ZiWei terms are mixed without a domain adapter;
- source links are broken or point only to another derivative note.

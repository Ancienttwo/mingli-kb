---
name: mingli-kb-governance
description: Govern Mingli knowledge bases in Obsidian vaults, especially BaZi and ZiWei repositories. Use when working on knowledge_category, level L1/L2/L3 confidence, source-summary-main-verification chains, case libraries, promotion/demotion rules, vault structure governance, Obsidian wikilink/frontmatter quality, or when adapting BaZi knowledge governance patterns to ZiWei.
---

# Mingli KB Governance

## Goal

Use this skill to keep Mingli vault work evidence-led. It governs how notes move from source material to reusable rules and how rules earn, keep, or lose confidence levels.

If raw Twitter/X, video, subtitle, or transcript material has not yet been captured as source-layer artifacts, use `$mingli-source-ingest` first.

## Inputs

Accept one or more of:

- a BaZi/ZiWei vault path;
- changed note paths;
- a request to assign or review `knowledge_category`, `level`, `canonical_layer`, or `status`;
- a case library, benchmark, blind-test, or validation note;
- a migration request from BaZi governance patterns to ZiWei.

If the request lacks target paths, inspect the current working directory and relevant `bazi/` or `ziwei/` authority docs before deciding scope.

## Workflow

1. Confirm the working path with `pwd`; never assume the active vault or repo.
2. Read local instructions first: `AGENTS.md`, `CLAUDE.md`, `.claude/rules/*.md`, then the relevant vault docs.
3. Map the current structure before changing anything:
   - BaZi: start with `bazi/README.md`, `bazi/docs/structure-governance-roadmap.md`, and `bazi/docs/source-distillation-coverage-matrix.md`.
   - ZiWei: start with `ziwei/README-index.md`, `ziwei/README-目录结构.md`, `ziwei/docs/knowledge-template.md`, and `ziwei/README-维护计划.md`.
4. Trace one concrete evidence path from source to user-facing rule before promotion or refactor.
5. Decide the layer, status, and level by loading `references/level-policy.md`.
6. For any case/example work, load `references/case-validation-sop.md`.
7. For BaZi or ZiWei-specific mapping, load `references/domain-adapters.md`.
8. For repeated or batch governance work, run `scripts/audit_vault.py` before and after the change.
9. Before reporting completion, load `references/checks.md` and run the smallest meaningful checks.

## Evidence Chain

Use this chain as the default truth model:

```text
source/raw -> summary -> concept/method/application -> verification/case/blind-test -> index/agent retrieval
```

Do not promote a rule because it is eloquent, repeated, or traditional. Promote only when the chain shows recoverable source, bounded conditions, and independent verification appropriate to the claim strength.

## Hard Rules

- Do not make `source`, `summary`, `index`, or `governance` pages L1 just because they are important. Confidence levels apply to reusable claims in `concept`, `method`, or `application` layers.
- Do not let one case card create a high-confidence rule. A case can support, challenge, or illustrate a rule; it is not the rule.
- Do not copy BaZi semantics into ZiWei. Reuse the governance mechanism, not the domain ontology.
- Keep high-risk predictions conservative: death, jail, fraud, divorce, miscarriage, severe illness, child count, exact years, and irreversible life events stay `candidate` or review-first unless independently verified.
- Prefer editing existing canonical pages over creating parallel near-duplicates.
- Preserve Obsidian wikilinks and frontmatter. Use the `obsidian-markdown` skill when creating or rewriting notes.

## Boundaries

Own governance decisions: evidence chains, layers, status, level, case validation, promotion/demotion, and BaZi-to-ZiWei governance adaptation.

Do not own raw external capture, ASR, subtitle extraction, social scraping, or transcript normalization. Use `$mingli-source-ingest` for those.

## Source Patterns

Treat these local patterns as evidence to follow:

- BaZi governance: `bazi/docs/structure-governance-roadmap.md`, `bazi/docs/source-distillation-coverage-matrix.md`.
- BaZi entry model: `bazi/README.md`, domain `INDEX.md` files, `wiki/concepts/`.
- ZiWei current structure: `ziwei/README-index.md`, `ziwei/README-目录结构.md`, `ziwei/docs/knowledge-template.md`.
- Verification examples: case libraries, benchmark mappings, blind-test notes, and raw source refs.

## Scripted Audit

Use `scripts/audit_vault.py` when the task touches multiple notes, promotion levels, case libraries, or BaZi/ZiWei migration state:

```bash
python3 /path/to/mingli-kb-governance/scripts/audit_vault.py /path/to/vault --domains bazi ziwei
```

The script uses only Python standard library and reports frontmatter, level/status distribution, suspicious high-confidence claims, and domain adoption signals. It is an audit aid, not a replacement for reading the canonical source and verification pages.

## Promotion Gate

Use this short decision flow:

```text
Is the note source-backed?
  no -> L3/candidate or source cleanup
  yes -> Is the rule bounded and reusable?
    no -> summary or case layer only
    yes -> Does it have cross-source or case/blind-test support?
      no -> L2 bounded method/application
      yes -> L1 only if contradictions and failure modes are documented
```

When a claim fails its current level, demote the claim, not necessarily the whole page. Mixed pages may contain L1 foundations, L2 methods, and L3 candidate sections.

## Reporting Shape

For architecture reviews, risky refactors, evidence migrations, or promotion decisions, report:

- **P1 Map**: relevant directories, authority files, scale signals, and out-of-scope areas.
- **P2 Trace**: one real source-to-rule or case-to-rule path.
- **P3 Decision**: why the current design exists, what invariant is preserved, and why the change is the smallest coherent one.

For small note edits, report only what changed, why, and which check passed.

## Outputs

Produce one or more of:

- reviewed or updated Obsidian notes with preserved wikilinks/frontmatter;
- a promotion/demotion decision with evidence path and boundary;
- a governance audit report from `scripts/audit_vault.py`;
- a concise P1/P2/P3 report for larger architecture or migration decisions.

Do not output raw source extraction artifacts; those belong to `$mingli-source-ingest`.

## Exit Conditions

Finish only when:

- the relevant authority docs and local instructions have been checked;
- one concrete evidence path has been traced for promotion or migration work;
- any changed claim has a layer, status, and level consistent with `references/level-policy.md`;
- high-risk claims are candidate/review-first unless independently verified;
- the smallest meaningful check from `references/checks.md` has run or the missing check is explicitly reported.

## How to Verify

For batch or migration work, run:

```bash
python3 /path/to/mingli-kb-governance/scripts/audit_vault.py /path/to/vault --domains bazi ziwei
```

For targeted edits, verify the specific frontmatter fields, source refs, case refs, and wikilinks with `rg`, then re-read the changed note.

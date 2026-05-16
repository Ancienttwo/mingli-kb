# Checks

Use the smallest checks that prove the current slice. Prefer targeted checks over vault-wide rewrites.

## Discovery

```bash
pwd
find .. -name AGENTS.md -o -name CLAUDE.md -o -path '*/.claude/rules/*.md'
rg --files bazi ziwei -g '*.md' | wc -l
```

## Scripted Audit

For batch governance work, use the bundled auditor:

```bash
python3 /path/to/mingli-kb-governance/scripts/audit_vault.py /path/to/vault --domains bazi ziwei
python3 /path/to/mingli-kb-governance/scripts/audit_vault.py /path/to/vault --domains bazi --json
```

Use `--strict` only when the current slice is expected to have zero warnings.

## Scale Signals

```bash
printf 'bazi files: '; rg --files bazi -g '*.md' | wc -l
printf 'ziwei files: '; rg --files ziwei -g '*.md' | wc -l
rg -n '^knowledge_category:' bazi ziwei -g '*.md' | wc -l
rg -n '^level: *L?[123]' bazi ziwei -g '*.md' | sed -E 's/.*level: *//' | sort | uniq -c
```

## Targeted Evidence Search

```bash
rg -n 'source_refs:|summary_refs:|case_refs:|canonical_layer:|status:|knowledge_category:|level:' <path> -g '*.md'
rg -n '命例|案例|验证|blind|回测|candidate|verified|partial|integrated' <path> -g '*.md'
```

## Frontmatter Completeness

When a project has existing check scripts, use them. If not, use targeted `rg` checks and report the gap instead of claiming full validation.

Expected BaZi health signals, when scripts exist:

```text
missing_yaml: 0
missing_knowledge_category: 0
missing_level: 0
malformed_frontmatter: 0
MISSING_COUNT 0
generated_wiki_remnants []
```

## Wikilink Safety

Before deleting or renaming notes:

```bash
rg -n '\[\[.*旧名.*\]\]' bazi ziwei -g '*.md'
rg -n '\[\[.*目标名.*\]\]' bazi ziwei -g '*.md'
```

Do not rely on git diff alone when the vault is not a clean git repo. Use targeted frontmatter, wikilink, and coverage metrics as the acceptance surface.

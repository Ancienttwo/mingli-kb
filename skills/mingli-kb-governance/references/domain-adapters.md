# Domain Adapters

Use this file to reuse the same governance mechanism across BaZi and ZiWei without mixing their ontologies.

## Shared Governance Model

Both domains use:

```text
source/raw -> summary -> concept/method/application -> verification -> index/agent retrieval
```

Both domains can use:

```yaml
knowledge_category:
level:
canonical_layer:
status:
source_refs:
summary_refs:
case_refs:
applicable_domains:
```

## BaZi Adapter

Common layers:

- `concept`: 天干, 地支, 十神, 六亲, 相互作用, 原命局, 用神.
- `method`: 格局用神, 盲派技法, 行运应期, 做功, 宾主体用.
- `application`: 断事/姻缘合婚, 财富, 子女, 父母, 健康, 事业.
- `verification`: 实战案例, 命例验证队列, 回测, benchmark mapping.

BaZi promotion usually requires:

- source/summary refs from book, video, or child KB;
- explicit structure chain such as 十神 -> 宫位 -> 作用关系 -> 喜忌/虚实 -> 岁运触发;
- conservative handling for marriage count, child count, severe events, and exact years.

## ZiWei Adapter

Common layers:

- `concept`: 星曜, 宫位, 四化, 自化, 来因宫, 格局.
- `method`: 飞宫四化, 三合星曜组合, 大限流年, 应期与时空, 双象平衡.
- `application`: 婚姻桃花, 财官事业, 子女, 健康寿元, 意外, 合伙, 贵人.
- `verification`: 案例总汇, raw chapter cases, report evals, user-visible regression samples.

ZiWei promotion usually requires:

- source refs from raw archives or source-specific knowledge bases;
- clear relation chain such as 宫位 -> 星曜/四化 -> 飞宫/自化 -> 大限/流年触发;
- separation between star-combination summaries and actual report-safe conclusions.

## Porting BaZi Governance To ZiWei

Reuse:

- layer/status/level policy;
- source-summary-main-verification chain;
- case contamination rules;
- frontmatter and wikilink checks.

Do not reuse directly:

- BaZi ten-god or useful-god logic;
- BaZi marriage spouse-star rules;
- BaZi child-gender rules;
- BaZi benchmark labels as ZiWei confidence evidence.

When adapting, first create ZiWei governance docs or update existing `ziwei/docs/knowledge-template.md` instead of modifying hundreds of notes.

---
id: hold-monster-condition
title_en: Hold Monster (condition)
section: conditions
source_url: https://bg3.wiki/wiki/Hold_Monster_(condition)
source_revision: 446860
source_lastmod: '2026-11-28T13:56:50Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- No stack ID (temp)
- No stack type (temp)
- No stack priority (temp)
- Has status groups
- Has tick type
- Has status properties
- Conditions
uids:
- HOLD_MONSTER
---

# Hold Monster (condition)

**Hold Monster**

- Affected entity can't [Move](../core-rules/resources.md) or take [Actions](../core-rules/resources.md), [Bonus Actions](../core-rules/resources.md), or [Reactions](../core-rules/resources.md).
- Attacks against the entity have [Advantage](../core-rules/advantage.md).
- Attacks against the entity are always [Critical Hits](../core-rules/critical-hit.md) if the attacker is within 3 m (10 ft).
- Affected entity automatically fails all [Strength](../core-rules/abilities/strength.md) and [Dexterity](../core-rules/abilities/dexterity.md) [Saving Throws](../core-rules/saving-throws.md).
- At the end of each turn, the affected entity makes a [Wisdom](../core-rules/abilities/wisdom.md) [Saving Throw](../core-rules/saving-throws.md). On a successful save, the condition is removed.

[Incapacitated](technical/incapacitated-status-group.md)

## Technical details

UID

`HOLD_MONSTER`

[Status groups](../core-rules/status-groups.md): [SG_Incapacitated](technical/incapacitated-status-group.md), [SG_Condition](technical/sg-condition.md), [SG_Paralyzed](technical/paralyzed-status-group.md)

[Loses duration](../core-rules/conditions.md): end of turn

[More properties](../core-rules/conditions.md): [OverheadOnTurn](technical/status-properties-overheadonturn.md)

## Sources of Hold Monster

- [Scroll of Hold Monster](../items/consumables/scroll-of-hold-monster.md)
- [Hold Monster](../spells/level-5/hold-monster.md)

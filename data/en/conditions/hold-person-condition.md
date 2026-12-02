---
id: hold-person-condition
title_en: Hold Person (condition)
section: conditions
source_url: https://bg3.wiki/wiki/Hold_Person_(condition)
source_revision: 446861
source_lastmod: '2026-11-28T13:54:16Z'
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
- HOLD_PERSON
- HOLD_PERSON_MONK
---

# Hold Person (condition)

**Hold Person**

- Affected entity can't [Move](../core-rules/resources.md) or take [Actions](../core-rules/resources.md), [Bonus Actions](../core-rules/resources.md), or [Reactions](../core-rules/resources.md).
- Attacks against the entity automatically succeed their [Attack Roll](../core-rules/attacks.md).
- Attacks against the entity are always [Critical Hits](../core-rules/critical-hit.md) if the attacker is within Range: 3 m (10 ft).
- Affected entity automatically fails all [Strength](../core-rules/abilities/strength.md) and [Dexterity](../core-rules/abilities/dexterity.md) [Saving Throws](../core-rules/saving-throws.md).
- At the end of each turn, the affected entity makes a [Wisdom](../core-rules/abilities/wisdom.md) [Saving Throw](../core-rules/saving-throws.md). On a successful save, the condition is removed.

[Incapacitated](technical/incapacitated-status-group.md)

## Technical details

UIDs

`HOLD_PERSON`

`HOLD_PERSON_MONK`

[Status groups](https://bg3.wiki/wiki/Status_groups): [SG_Incapacitated](technical/incapacitated-status-group.md), [SG_Condition](https://bg3.wiki/wiki/SG_Condition), [SG_Paralyzed](technical/paralyzed-status-group.md)

[Loses duration](../core-rules/conditions.md): end of turn

[More properties](../core-rules/conditions.md): [OverheadOnTurn](technical/status-properties-overheadonturn.md)

## Sources of Hold Person

- [Scroll of Hold Person](https://bg3.wiki/wiki/Scroll_of_Hold_Person)
- [Clench of the North Wind](../features/actions/clench-of-the-north-wind.md)
- [Dread Embrace](https://bg3.wiki/wiki/Dread_Embrace)
- [Hold Person](../spells/level-2/hold-person.md)

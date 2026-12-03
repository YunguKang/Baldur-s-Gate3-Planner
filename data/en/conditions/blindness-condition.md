---
id: blindness-condition
title_en: Blindness (condition)
section: conditions
source_url: https://bg3.wiki/wiki/Blindness_(condition)
source_revision: 438829
source_lastmod: '2026-11-28T13:57:04Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Has stack ID
- Has status groups
- Has tick type
- No stack type
- No stack priority
- Has status properties
- Conditions
uids:
- BLINDNESS
- BLINDNESS
---

# Blindness (condition)

> Not to be confused with [Blinded](blinded.md)

**Blindness**

- Has [Disadvantage](../core-rules/advantage.md) on [Attack Rolls](../core-rules/attacks.md). Range of attacks and spells reduced to 3 m (10 ft).
- Attack Rolls against Blinded creatures have [Advantage](../core-rules/advantage.md).
- At the end of each turn, the affected creature rolls a [Constitution](../core-rules/abilities/constitution.md) [Saving Throw](../core-rules/saving-throws.md) against the [Spell Save DC](../core-rules/dice-rolls.md) of the caster. If successful, the condition is removed.

[Blinded](technical/blinded-status-group.md)

## Technical details

UID

`BLINDNESS`

[Stack ID](../core-rules/conditions.md): `BLINDNESS`

[Status groups](../core-rules/status-groups.md): [SG_Blinded](technical/blinded-status-group.md), [SG_Condition](technical/sg-condition.md)

[Loses duration](../core-rules/conditions.md): end of turn

[More properties](../core-rules/conditions.md): [Blind](technical/status-properties-blind.md), [InitiateCombat](technical/status-properties-initiatecombat.md)

## Notes

- Blindness has no effect on the range of [Throw](../features/actions/throw.md) or any other action with the [IgnoreVisionBlock](../spells/technical/ignorevisionblock-spell-flag.md) flag.

## Sources of Blindness

- [Scroll of Blindness](../items/consumables/scroll-of-blindness.md)
- [Blindness](../spells/level-2/blindness.md)
- [Urticating Hairs](../features/actions/urticating-hairs.md)

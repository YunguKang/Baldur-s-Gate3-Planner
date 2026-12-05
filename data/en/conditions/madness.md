---
id: madness
title_en: Madness
section: conditions
source_url: https://bg3.wiki/wiki/Madness
source_revision: 447023
source_lastmod: '2026-11-28T13:54:41Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Has stack ID
- No tick type (temp)
- No stack type (temp)
- No stack priority (temp)
- Has status groups
- Has status properties
- Conditions with shared stack IDs
- Conditions
uids:
- MADNESS
- MADNESS
---

# Madness

**Madness**

- [Hostile](../core-rules/hostile.md) to everyone in the vicinity.

## Technical details

UID

`MADNESS`

[Stack ID](../core-rules/conditions.md): `MADNESS`

[Status groups](../core-rules/status-groups.md): [SG_Mad](technical/sg-mad.md)

[More properties](../core-rules/conditions.md): [BringIntoCombat](technical/status-properties-bringintocombat.md), [InitiateCombat](technical/status-properties-initiatecombat.md), [LoseControl](technical/status-properties-losecontrol.md), [OverheadOnTurn](technical/status-properties-overheadonturn.md)

## Notes

- An affected party member is fully controlled by the game's AI, which may behave in unexpected ways.

## Sources of Madness

- [Yeenoghu's Gift](yeenoghus-gift-condition.md)
- [Flail of Dread Skulls](../equipment/weapons/flail-of-dread-skulls.md)
- [Toxic Secretions](../features/passive/toxic-secretions.md)
- [Multiattack (Flind)](../features/actions/multiattack-flind.md)
- [Flail of Madness](../features/actions/flail-of-madness.md)

## Conditions with the same stack ID

Conditions with the [stack ID](../core-rules/conditions.md) `MADNESS`, only one of these can be applied at the same time:

| Condition | Effects |
|---|---|
| [Confused](confused.md) | • Affected entity is [hostile](../core-rules/hostile.md) to everyone, wanders around aimlessly, and occasionally skips turns in its stupor |
| [Insanity's Kiss](insanitys-kiss-condition.md) | • [Hostile](../core-rules/hostile.md) to all other creatures for the condition's duration. |
| Madness | • [Hostile](../core-rules/hostile.md) to everyone in the vicinity. |

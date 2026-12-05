---
id: hungover
title_en: Hungover
section: conditions
source_url: https://bg3.wiki/wiki/Hungover
source_revision: 446874
source_lastmod: '2026-11-28T13:56:25Z'
retrieved: '2026-12-02'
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
- HUNGOVER
- DRUNK
---

# Hungover

**Hungover**

- You have [Disadvantage](../core-rules/advantage.md) on [Dexterity](../core-rules/abilities/dexterity.md) and [Charisma](../core-rules/abilities/charisma.md) [Checks](../core-rules/abilities.md).
- You tell yourself 'I'm never drinking again'. You're a liar.

## Technical details

UID

`HUNGOVER`

[Stack ID](../core-rules/conditions.md): `DRUNK`

[Status groups](../core-rules/status-groups.md): [SG_Drunk](technical/sg-drunk.md)

[More properties](../core-rules/conditions.md): [DisableCombatlog](technical/status-properties-disablecombatlog.md)

## Sources of Hungover

- [Long resting](../core-rules/resting.md) using only Alcohol as camp supplies applies this condition to the party for 10 turns.

## Notes

- Introduced in Patch #6

## Conditions with the same stack ID

Conditions with the [stack ID](../core-rules/conditions.md) `DRUNK`, only one of these can be applied at the same time:

| Condition | Effects |
|---|---|
| [Drunk](drunk.md) | • Has [Disadvantage](../core-rules/advantage.md) on [Dexterity](../core-rules/abilities/dexterity.md) and [Charisma](../core-rules/abilities/charisma.md) [Checks](../core-rules/abilities.md). |
| [Firewine Belly](firewine-belly.md) | • Drunk on Firewine. Has [Disadvantage](../core-rules/advantage.md) on [Charisma](../core-rules/abilities/charisma.md) and [Dexterity](../core-rules/abilities/dexterity.md) [Checks](../core-rules/abilities.md)<br>• If the drunk entity is killed with [Fire](../core-rules/damage-types/fire.md), a [Firewine Explosion](../features/actions/firewine-explosion.md) occurs. |
| Hungover | • You have [Disadvantage](../core-rules/advantage.md) on [Dexterity](../core-rules/abilities/dexterity.md) and [Charisma](../core-rules/abilities/charisma.md) [Checks](../core-rules/abilities.md).<br>• You tell yourself 'I'm never drinking again'. You're a liar. |
| [Ingested Karabasan's Gift](ingested-karabasans-gift.md) | • After 1 turn the affected entity will become [Paralysed](paralysed.md) |

## Achievements

- **Bottoms Up**: Long Rest using only alcohol - a time-honoured dwarven tradition.

---
id: rotting
title_en: Rotting
section: conditions
source_url: https://bg3.wiki/wiki/Rotting
source_revision: 447759
source_lastmod: '2026-11-28T13:54:21Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Has stack ID
- No tick type (temp)
- No stack type (temp)
- No stack priority (temp)
- Has status groups
- Has status properties
- Conditions
- Constitution saving throws
uids:
- HAG_ROT
- HAG_ROT
---

# Rotting

**Rotting**

- Open wound is starting to rot.
- [Disadvantage](../core-rules/advantage.md) on [Ability Checks](../core-rules/abilities.md) and [Saving Throws](../core-rules/saving-throws.md) using Charisma.
- [DC](../core-rules/dice-rolls.md) 15 [Constitution](../core-rules/abilities/constitution.md) [Saving Throw](../core-rules/saving-throws.md) to remove condition when the condition expires from duration. Failure will lead to you gaining [Flesh Rot](flesh-rot.md).

[Diseased](technical/diseased-status-group.md)

## Technical details

UID

`HAG_ROT`

[Stack ID](../core-rules/conditions.md): `HAG_ROT`

[Status groups](../core-rules/status-groups.md): [SG_Disease](https://bg3.wiki/wiki/SG_Disease)

[More properties](../core-rules/conditions.md): [IgnoreResting](technical/status-properties-ignoreresting.md)

## Condition: Flesh Rot

**[Flesh Rot](flesh-rot.md)**

Duration: 25 turns

[CON](../core-rules/abilities/constitution.md) [Save](../core-rules/saving-throws.md) ([DC](../core-rules/dice-rolls.md) 15)

- Flesh is decaying.
- [Disadvantage](../core-rules/advantage.md) on [Ability Checks](../core-rules/abilities.md) and [Saving Throws](../core-rules/saving-throws.md) using Charisma.
- [Vulnerable](../core-rules/damage.md) to all damage.
- [DC](../core-rules/dice-rolls.md) 15 [Constitution](../core-rules/abilities/constitution.md) [Saving Throw](../core-rules/saving-throws.md) to remove condition when the duration ends, otherwise it is reapplied.

## Notes

- Can be ended early by anything that cures a [Disease](https://bg3.wiki/wiki/Diseased), such as [Lesser Restoration](../spells/level-2/lesser-restoration.md), [Lay on Hands](../features/actions/lay-on-hands.md), or [Potion of Vitality](../items/consumables/potion-of-vitality.md).

## Sources of Rotting

- [Open Wound](open-wound.md)

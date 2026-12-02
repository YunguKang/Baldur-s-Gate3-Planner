---
id: ensnaring-strike-melee
title_en: Ensnaring Strike (Melee)
section: spells/level-1
source_url: https://bg3.wiki/wiki/Ensnaring_Strike_(Melee)
source_revision: 418244
source_lastmod: '2026-11-28T13:21:57Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Spells
- Level 1 Spells
- Conjuration spells
- Spells that gain benefits at higher levels
- Strength saving throws
- Melee weapon attacks
- Actions
- Bonus actions
- Sources of Piercing damage
- Bugs
uids:
- Target_EnsnaringStrike
properties:
  Cost: Action
  Cost on hit: Bonus Action + Level 1 Spell Slot
  'Damage: 1~6': Normal weapon damage + 1d6 Piercing (Per turn)
  Details:
  - Melee Weapon Attack Roll
  - STR Save (Spell save DC)
  - 'Melee: 1.5 m (5 ft)'
  - Concentration
---

# Ensnaring Strike (Melee)

> For the ranged version of this spell, see [Ensnaring Strike (Ranged)](ensnaring-strike-ranged.md).

**Ensnaring Strike (Melee)** is a [level 1 conjuration spell](../spells.md). This spell allows spellcasters to use melee weapon attacks to ensnare enemies with thorny vines and deal Piercing damage to them each turn.

## Description

Your attack summons thorny vines that possibly [Ensnare](../../conditions/ensnared-ensnaring-strike.md) your target.

## Properties

- **Cost**: [Action](../../core-rules/resources.md)
- **Cost on hit**: [Bonus Action](../../core-rules/resources.md) + [Level 1 Spell Slot](../spells.md)
- **Damage: 1~6**: Normal weapon damage+ 1d6 [Piercing](../../core-rules/damage-types/piercing.md) (Per turn)
- **Details**
  - Melee Weapon [Attack Roll](../../core-rules/attacks.md)
  - [STR](../../core-rules/abilities/strength.md) [Save](../../core-rules/saving-throws.md) ([Spell save DC](../../core-rules/dice-rolls.md))
  - Melee: 1.5 m (5 ft)
  - [Concentration](../../core-rules/concentration.md)

## At higher levels

[Upcasting](../../core-rules/upcasting.md): [Ensnared](../../conditions/ensnared-ensnaring-strike.md) condition deals an extra 1d6 [Piercing](../../core-rules/damage-types/piercing.md) damage per level.

## Technical details

UID

`Target_EnsnaringStrike`

Spell flags

[HasVerbalComponent](https://bg3.wiki/wiki/HasVerbalComponent_(spell_flag)), [IsConcentration](https://bg3.wiki/wiki/IsConcentration_(spell_flag)), [IsHarmful](https://bg3.wiki/wiki/IsHarmful_(spell_flag)), [IsMelee](https://bg3.wiki/wiki/IsMelee_(spell_flag)), [IsSpell](https://bg3.wiki/wiki/IsSpell_(spell_flag))

## Condition: Ensnared (Ensnaring Strike)

**[Ensnared](../../conditions/ensnared-ensnaring-strike.md)**

Duration: 10 turns

- Cannot move and takes 1d6 [Piercing](../../core-rules/damage-types/piercing.md) damage per turn.
- [Attack Rolls](../../core-rules/attacks.md) against the creature have [Advantage](../../core-rules/advantage.md), while the creature's Attack Rolls and [Dexterity](../../core-rules/abilities/dexterity.md) [Saving Throws](../../core-rules/saving-throws.md) have [Disadvantage](../../core-rules/advantage.md).
- Remove when [Helped](../../features/actions/help.md).

## How to learn

Granted by items:

- [Thorn Blade](../../equipment/weapons/thorn-blade.md) (Recharge: [Long rest](../../core-rules/resting.md))

This spell is a variation of:<br>[Ensnaring Strike](ensnaring-strike.md)

## Notes

- This spell pairs well with the [Ranger's](../../classes/ranger.md) [Favoured Enemy](../../features/other/favoured-enemy.md) passive [Bounty Hunter](../../features/passive/bounty-hunter.md).

## Bugs

- When upcast to level 3 and 4, the level 2 version of Ensnared is incorrectly applied.

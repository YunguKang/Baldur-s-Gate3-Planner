---
id: heat-metal-reapply-damage
title_en: 'Heat Metal: Reapply Damage'
section: spells/level-2
source_url: https://bg3.wiki/wiki/Heat_Metal:_Reapply_Damage
source_revision: 428671
source_lastmod: '2026-11-28T13:26:36Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Spells
- Level 2 Spells
- Transmutation spells
- Spells that gain benefits at higher levels
- Constitution saving throws
- Bonus actions
- Sources of Fire damage
- Bugs
uids:
- Target_HeatMetal_Reapply
properties:
  Cost: Bonus Action
  'Damage: 2~16': 2d8 Fire
  Details:
  - 'CON Save (Spell save DC) (On Save: Target takes full damage, but suffers Disadvantage on attack rolls instead of being disarmed)'
  - 'Range: 18 m (60 ft)'
  - Concentration
---

# Heat Metal: Reapply Damage

**Heat Metal: Reapply Damage** is a [level 2 transmutation spell](../spells.md). It allows spellcasters to repeat the effects of [Heat Metal](heat-metal.md) on the target.

## Description

Make the heated metal pulse with fire and force the creature touching it to drop it or receive [Disadvantage](../../core-rules/advantage.md) on [Attack Rolls](../../core-rules/attacks.md) and [Ability Checks](../../core-rules/abilities.md).

## Properties

- **Cost**: [Bonus Action](../../core-rules/resources.md)
- **Damage: 2~16**: 2d8 [Fire](../../core-rules/damage-types/fire.md)
- **Details**
  - [CON](../../core-rules/abilities/constitution.md) [Save](../../core-rules/saving-throws.md) ([Spell save DC](../../core-rules/dice-rolls.md)) (On Save: Target takes full damage, but suffers [Disadvantage](../../core-rules/advantage.md) on attack rolls instead of being disarmed)
  - Range: 18 m (60 ft)
  - [Concentration](../../core-rules/concentration.md)

## At higher levels

[Upcasting](../../core-rules/upcasting.md): Casting [Heat Metal](heat-metal.md) at a higher level deals an extra 1d8 [Fire](../../core-rules/damage-types/fire.md) damage for each spell slot level above 2nd when reapplying it.

## Technical details

UID

`Target_HeatMetal_Reapply`

Spell flags

[IsSpell](https://bg3.wiki/wiki/IsSpell_(spell_flag)), [Temporary](https://bg3.wiki/wiki/Temporary_(spell_flag))

## Condition: Weapon Dropped!

**[Weapon Dropped!](https://bg3.wiki/wiki/Weapon_Dropped!)**

[CON](../../core-rules/abilities/constitution.md) [Save](../../core-rules/saving-throws.md) ([Spell save DC](../../core-rules/dice-rolls.md))

- An enemy has made you drop your weapon to the ground.

## Condition: Heat Metal: Disadvantage

**[Heat Metal: Disadvantage](https://bg3.wiki/wiki/Heat_Metal:_Disadvantage)**

Duration: 1 turn

- Has [Disadvantage](../../core-rules/advantage.md) on [Attack Rolls](../../core-rules/attacks.md) and [Ability Checks](../../core-rules/abilities.md) until the start of the caster's next Turn.

## How to learn

Other ways to learn:

- Granted the following turn after casting [Heat Metal](heat-metal.md) on a target so long as concentration is maintained.

## Bugs

- Due to a khn scripting error, Heat Metal: Reapply can *never* cause an enemy to drop their weapon and will always apply Disadvantage.

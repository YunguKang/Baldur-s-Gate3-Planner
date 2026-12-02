---
id: destructive-wave
title_en: Destructive Wave
section: spells/level-5
source_url: https://bg3.wiki/wiki/Destructive_Wave
source_revision: 365059
source_lastmod: '2026-11-28T13:23:56Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Spells
- Level 5 Spells
- Evocation spells
- Constitution saving throws
- Actions
- Sources of Thunder damage
- Sources of Radiant damage
- Bugs
- Sources of Necrotic damage
uids:
- Shout_DestructiveWave
properties:
  Cost: Action + Level 5 Spell Slot
  'Damage: 10~60': 5d6 Thunder + 5d6 Radiant
  Details:
  - 'CON Save (On Save: Targets still take half damage.)'
  - 'Range: 9 m (30 ft)'
  - 'Targets: Enemies only'
---

# Destructive Wave

**Destructive Wave** is a [level 5 evocation spell](../spells.md). It allows the caster to create a massive shockwave that damages enemies and can possibly knock them prone.

## Description

Create a shockwave of either divine or malevolent thunder that damages nearby enemies and possibly knocks them [Prone](../../conditions/prone.md).

## Properties

- **Cost**: [Action](../../core-rules/resources.md) + [Level 5 Spell Slot](../spells.md)
- **Damage: 10~60**: 5d6 [Thunder](../../core-rules/damage-types/thunder.md)+ 5d6 [Radiant](../../core-rules/damage-types/radiant.md)
- **Details**
  - [CON](../../core-rules/abilities/constitution.md) [Save](../../core-rules/saving-throws.md) (On Save: Targets still take half damage.)
  - Range: 9 m (30 ft)
  - Targets: Enemies only

## At higher levels

Casting this spell at a higher level grants no additional benefit.

## Technical details

UID

`Shout_DestructiveWave`

Spell flags

[HasVerbalComponent](https://bg3.wiki/wiki/HasVerbalComponent_(spell_flag)), [IsHarmful](https://bg3.wiki/wiki/IsHarmful_(spell_flag)), [IsLinkedSpellContainer](https://bg3.wiki/wiki/IsLinkedSpellContainer_(spell_flag)), [IsSpell](https://bg3.wiki/wiki/IsSpell_(spell_flag))

## Variants

- [Destructive Wave: Necrotic](https://bg3.wiki/wiki/Destructive_Wave:_Necrotic)
- [Destructive Wave: Radiant](https://bg3.wiki/wiki/Destructive_Wave:_Radiant)

## Condition: Prone

**[Prone](../../conditions/prone.md)**

Duration: 1 turn

[CON](../../core-rules/abilities/constitution.md) [Save](../../core-rules/saving-throws.md) ([Spell save DC](../../core-rules/dice-rolls.md))

- Can't move or take [Actions](../../core-rules/resources.md), [Bonus Actions](../../core-rules/resources.md), or [Reactions](../../core-rules/resources.md), and has [Disadvantage](../../core-rules/advantage.md) on [Strength](../../core-rules/abilities/strength.md) and [Dexterity](../../core-rules/abilities/dexterity.md) [Saving Throws](../../core-rules/saving-throws.md).
- Attacks against a Prone creature have [Advantage](../../core-rules/advantage.md) if they're made within 3 m (10 ft) of the creature.
- A Prone creature must spend half its [Movement Speed](../../core-rules/resources.md) to stand up.
- Falling Prone immediately ends [Concentration](../../core-rules/concentration.md).
- If a creatures falls Prone on its turn, the turn immediately ends.

## How to learn

Classes:

- Class level 9: [Tempest Domain](../../classes/subclasses/tempest-domain.md) (Domain Spell) and [Light Domain](../../classes/subclasses/light-domain.md) (Domain Spell)

Other ways to learn:

- Granted by [Markoheshkir](../../equipment/weapons/markoheshkir.md) with [Bone-shaking Thunder](https://bg3.wiki/wiki/Bone-shaking_Thunder) active (Recharge: [Short rest](../../core-rules/resting.md))

## Notes

- This spell only affects enemies, so it can be used without risk of friendly fire.
- This spell can only be learned by [Tempest clerics](https://bg3.wiki/wiki/Tempest_cleric) and [Light clerics](https://bg3.wiki/wiki/Light_cleric) despite being a [paladin spell](https://bg3.wiki/wiki/Paladin_spells) in D&D 5e, as [paladins](../../classes/paladin.md) do not get access to level 5 spells until level 17 in D&D 5e.

## Bugs

- This spell is classified as a [Radiant](../../core-rules/damage-types/radiant.md) or [Necrotic](../../core-rules/damage-types/necrotic.md) spell depending on the variant rather than a [Thunder](../../core-rules/damage-types/thunder.md) spell. This means it will not work with Tempest Domain's [Destructive Wrath](../../features/passive/destructive-wrath.md) or [Bone-shaking Thunder's](https://bg3.wiki/wiki/Bone-shaking_Thunder) bonus damage.

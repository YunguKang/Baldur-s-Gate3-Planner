---
id: recast-dazzling-ray
title_en: Recast Dazzling Ray
section: features/actions
source_url: https://bg3.wiki/wiki/Recast_Dazzling_Ray
source_revision: 448667
source_lastmod: '2026-11-28T13:28:03Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Weapon actions
- Dexterity saving throws
- Actions
- Sources of Radiant damage
- Bugs
uids:
- Zone_MAG_Automaton_SunbeamShot_Recreate
properties:
  Cost: Action
  'Damage: 2~20': 2d10 Radiant
  Details:
  - 'DEX Save (Spell save DC) (On Save: Targets still take half damage.)'
  - 'AoE: 18 m (60 ft) Line'
  - Must be proficient with weapon
---

# Recast Dazzling Ray

**Recast Dazzling Ray** is a weapon action granted by [Fabricated Arbalest](../../equipment/weapons/fabricated-arbalest.md) after using the initial [Dazzling Ray](dazzling-ray.md) action. It is equivalent to the initial attack, but has a chance to burn the caster on each recast.

## Description

Unleash a beam of brilliant light that [Blinds](../../conditions/blinded.md) all creatures in its path.

Recasting this spell may [Burn](../../conditions/burning.md) you.

## Properties

- **Cost**: [Action](../../core-rules/resources.md)
- **Damage: 2~20**: 2d10 [Radiant](../../core-rules/damage-types/radiant.md)
- **Details**
  - [DEX](../../core-rules/abilities/dexterity.md) [Save](../../core-rules/saving-throws.md) ([Spell save DC](../../core-rules/dice-rolls.md)) (On Save: Targets still take half damage.)
  - AoE: 18 m (60 ft) Line
  - Must be [proficient](../../core-rules/proficiency.md) with weapon

## Technical details

UID

`Zone_MAG_Automaton_SunbeamShot_Recreate`

Spell flags

[HasSomaticComponent](../../spells/technical/hassomaticcomponent-spell-flag.md), IsDefaultWeaponAction, [IsHarmful](../../spells/technical/isharmful-spell-flag.md)

## Condition: Blinded (Sunbeam)

**[Blinded](../../conditions/blinded-sunbeam.md)**

Duration: 1 turn

[DEX](../../core-rules/abilities/dexterity.md) [Save](../../core-rules/saving-throws.md) ([Spell save DC](../../core-rules/dice-rolls.md))

- Has [Disadvantage](../../core-rules/advantage.md) on [Attack Rolls](../../core-rules/attacks.md). Range of attacks and spells reduced to 3 m (10 ft).
- Attack Rolls against Blinded creatures have [Advantage](../../core-rules/advantage.md).

## Condition: Burning

**[Burning](../../conditions/burning.md)**

Duration: 2 turns

[CON](../../core-rules/abilities/constitution.md) [Save](../../core-rules/saving-throws.md) ([DC](../../core-rules/dice-rolls.md) 14)

- Takes 1d4 [Fire](../../core-rules/damage-types/fire.md) damage per turn.

## How to learn

Granted by spells:

- [Dazzling Ray](dazzling-ray.md)

## Notes

- Dazzling Ray uses the wielder's [spell save DC](../../core-rules/dice-rolls.md) rather than their [weapon action DC](https://bg3.wiki/wiki/Weapon_action_DC) and does not involve an attack roll. Consequently, it does not count as an attack for [Extra Attack](../passive/extra-attack.md).
- When casting Recast Dazzling Ray, the wielder makes a hidden [DC](../../core-rules/dice-rolls.md) 14 [Constitution](../../core-rules/abilities/constitution.md) [Saving Throw](../../core-rules/saving-throws.md) to avoid being [Burned](../../conditions/burning.md) for 2 turns.
- When the wielder is burned, they immediately take 1d4 [Fire](../../core-rules/damage-types/fire.md) which may break their concentration on Dazzling Ray.

## Bugs

- The saving throw to avoid being burned is incorrectly attributed to the target of the attack, rather than the attacker, in the combat log.

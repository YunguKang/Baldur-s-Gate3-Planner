---
id: immolating-gaze
title_en: Immolating Gaze
section: features/actions
source_url: https://bg3.wiki/wiki/Immolating_Gaze
source_revision: 361243
source_lastmod: '2026-11-28T13:25:02Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Class actions
- Intelligence saving throws
- Actions
- Sources of Fire damage
- Bugs
uids:
- Target_MAG_Legendary_ImmolatingGaze
properties:
  Cost: Action
  'Damage: 2~16': 2d8 Fire
  Details:
  - 'INT Save (Spell save DC) (On Save: Target still takes half damage.)'
  - 'Range: 9 m (30 ft)'
  - 'Recharge: Short rest'
---

# Immolating Gaze

**Immolating Gaze** is a class action granted by the [Helldusk Helmet](../../equipment/headwear/helldusk-helmet.md) that deals fire damage and potentially frightens the target.

## Description

Sear and [Frighten](../../conditions/fearful.md) a target with nothing but your glower.

You deal an additional 2d8 [Fire](../../core-rules/damage-types/fire.md) damage against [Burning](../../conditions/burning.md) creatures.

## Properties

- **Cost**: [Action](../../core-rules/resources.md)
- **Damage: 2~16**: 2d8 [Fire](../../core-rules/damage-types/fire.md)
- **Details**
  - [INT](../../core-rules/abilities/intelligence.md) [Save](../../core-rules/saving-throws.md) ([Spell save DC](../../core-rules/dice-rolls.md)) (On Save: Target still takes half damage.)
  - Range: 9 m (30 ft)
  - Recharge: [Short rest](../../core-rules/resting.md)

## Technical details

UID

`Target_MAG_Legendary_ImmolatingGaze`

Spell flags

[HasSomaticComponent](../../spells/technical/hassomaticcomponent-spell-flag.md), [IsHarmful](../../spells/technical/isharmful-spell-flag.md)

## Condition: Fearful

**[Fearful](../../conditions/fearful.md)**

Duration: 3 turns

[INT](../../core-rules/abilities/intelligence.md) [Save](../../core-rules/saving-throws.md) ([Spell save DC](../../core-rules/dice-rolls.md))

- Has [Disadvantage](../../core-rules/advantage.md) on [Ability Checks](../../core-rules/abilities.md) and [Attack Rolls](../../core-rules/attacks.md).
- It must run from the source of its fear and cannot take any additional actions.
- Targets can make a [Saving Throw](../../core-rules/saving-throws.md) to shake off this effect if they end their turn out of sight from their source of fear.

## How to learn

Granted by items:

- [Helldusk Helmet](../../equipment/headwear/helldusk-helmet.md)

## Notes

- This ability is not affected by effects providing advantage or disadvantage on saving throws against being [Frightened](../../conditions/frightened.md), such as [Countercharm](countercharm.md) or [Shield of the Undevout](../../equipment/shields/shield-of-the-undevout.md).

## Bugs

- The additional damage against [Burning](../../conditions/burning.md) creatures only applies on a successful saving throw in which case it deals (4d8)/2 [Fire](../../core-rules/damage-types/fire.md) damage. On a failed save, the damage is still 2d8 [Fire](../../core-rules/damage-types/fire.md).

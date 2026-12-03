---
id: arcane-shot-seeking-arrow
title_en: 'Arcane Shot: Seeking Arrow'
section: features/actions
source_url: https://bg3.wiki/wiki/Arcane_Shot:_Seeking_Arrow
source_revision: 416036
source_lastmod: '2026-11-28T13:28:46Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Weapon actions
- Dexterity saving throws
- Actions
- Sources of Force damage
- Bugs
- Patch 8 content
uids:
- Projectile_ArcaneShot_SeekingArrow
properties:
  Cost: Action + Arcane Arrow
  'Damage: 1~6': Normal weapon damage + 1d6 Force
  Details:
  - 'DEX Save (Spell save DC) (On Save: Target takes full damage but is not marked with Faerie Fire.)'
  - 'Range: Normal weapon range'
---

# Arcane Shot: Seeking Arrow

**Arcane Shot: Seeking Arrow** is a special arcane arrow attack available to [Arcane Archers](../../classes/subclasses/arcane-archer.md) which is guaranteed to hit and deals an extra 1d6 [Force](../../core-rules/damage-types/force.md) damage and potentially marks the target with [Faerie Fire](../../conditions/faerie-fire-condition.md).

## Description

Use Divination magic to make your arrow seek a target. The arrow deals an additional 1d6 [Force](../../core-rules/damage-types/force.md) damage and possibly applies [Faerie Fire](../../conditions/faerie-fire-condition.md).

This arrow always hits its target.

## Properties

- **Cost**: [Action](../../core-rules/resources.md) + [Arcane Arrow](../other/arcane-arrow.md)
- **Damage: 1~6**: Normal weapon damage+ 1d6 [Force](../../core-rules/damage-types/force.md)
- **Details**
  - [DEX](../../core-rules/abilities/dexterity.md) [Save](../../core-rules/saving-throws.md) ([Spell save DC](../../core-rules/dice-rolls.md)) (On Save: Target takes full damage but is not marked with [Faerie Fire](../../conditions/faerie-fire-condition.md).)
  - Range: Normal weapon range

## Technical details

UID

`Projectile_ArcaneShot_SeekingArrow`

Spell flags

[HasHighGroundRangeExtension](../../spells/technical/hashighgroundrangeextension-spell-flag.md), [IsAttack](../../spells/technical/isattack-spell-flag.md), [IsHarmful](../../spells/technical/isharmful-spell-flag.md), [RangeIgnoreVerticalThreshold](../../spells/technical/rangeignoreverticalthreshold-spell-flag.md)

## Condition: Faerie Fire

**[Faerie Fire](../../conditions/faerie-fire-condition.md)**

Duration: 2 turns

[DEX](../../core-rules/abilities/dexterity.md) [Save](../../core-rules/saving-throws.md) ([Spell save DC](../../core-rules/dice-rolls.md))

- Shedding dim light. Incoming attacks have [Advantage](../../core-rules/advantage.md). Cannot be [Invisible](../../core-rules/conditions.md).

## How to learn

Classes:

- Class level 3: [Arcane Archer](../../classes/subclasses/arcane-archer.md)

## Notes

- Like [Magic Missile](../../spells/level-1/magic-missile.md), this arrow does not require a direct line of sight to the target. The arrow will curve around obstacles and walls to reach its target.
- This attack is one of the small handful of abilities without attack rolls that work with [Extra Attack](../passive/extra-attack.md).
- The hit chance shown in the preview when targeting an enemy is for the saving throw to apply [Faerie Fire](../../conditions/faerie-fire-condition.md).

## Bugs

- Since this attack does not involve an attack roll, it does not benefit from certain bonus damage sources which check the attack roll type despite listing the additional damage on the tooltip. These include:
  - [Arcane Synergy](../../conditions/arcane-synergy.md)
  - [Gloves of Archery](../../equipment/handwear/gloves-of-archery.md)
  - [Hunter's Mark](../../spells/level-1/hunters-mark.md)
  - [Sharpshooter: All In](../passive/sharpshooter-all-in.md)
  - [Titanstring Bow](../../equipment/weapons/titanstring-bow.md)

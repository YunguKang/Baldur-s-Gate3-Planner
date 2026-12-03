---
id: arcane-shot-piercing-arrow
title_en: 'Arcane Shot: Piercing Arrow'
section: features/actions
source_url: https://bg3.wiki/wiki/Arcane_Shot:_Piercing_Arrow
source_revision: 441899
source_lastmod: '2026-11-28T13:28:46Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Weapon actions
- Dexterity saving throws
- Actions
- Bugs
- Patch 8 content
uids:
- Zone_ArcaneShot_PiercingArrow
properties:
  Cost: Action + Arcane Arrow
  'Damage: 1~6': Normal weapon damage + 1d6 Weapon
  Details:
  - 'DEX Save (Spell save DC) (On Save: Targets still take half damage.)'
  - 'Range: Self'
  - 'AoE: 10 m (33 ft) Line'
---

# Arcane Shot: Piercing Arrow

**Arcane Shot: Piercing Arrow** is a special arcane arrow attack available to [Arcane Archers](../../classes/subclasses/arcane-archer.md) which hits all targets within a line and deals an extra 1d6 [Piercing](../../core-rules/damage-types/piercing.md) damage. This attack does not require an attack roll and instead has targets save for half damage.

## Description

Use Transmutation magic to attack all those within the line of your shot. Each target must succeed a [Saving Throw](../../core-rules/saving-throws.md) or be dealt an additional 1d6 [Piercing](../../core-rules/damage-types/piercing.md) damage.

## Properties

- **Cost**: [Action](../../core-rules/resources.md) + [Arcane Arrow](../other/arcane-arrow.md)
- **Damage: 1~6**: Normal weapon damage+ 1d6 [Weapon](../../equipment/weapons/weapons.md)
- **Details**
  - [DEX](../../core-rules/abilities/dexterity.md) [Save](../../core-rules/saving-throws.md) ([Spell save DC](../../core-rules/dice-rolls.md)) (On Save: Targets still take half damage.)
  - Range: Self
  - AoE: 10 m (33 ft) Line

## Technical details

UID

`Zone_ArcaneShot_PiercingArrow`

Spell flags

[HasHighGroundRangeExtension](../../spells/technical/hashighgroundrangeextension-spell-flag.md), [IsAttack](../../spells/technical/isattack-spell-flag.md), [IsHarmful](../../spells/technical/isharmful-spell-flag.md), [RangeIgnoreVerticalThreshold](../../spells/technical/rangeignoreverticalthreshold-spell-flag.md)

## How to learn

Classes:

- Class level 3: [Arcane Archer](../../classes/subclasses/arcane-archer.md)

## Notes

- This attack is one of the small handful of actions without attack rolls that work with [Extra Attack](../passive/extra-attack.md).
- The tooltip indicates that a target only saves to avoid the extra d6 damage, but, in fact, the overall damage from this attack is reduced by half on a successful saving throw.
- Despite what the in-game tooltip indicates, this attack does not necessarily deal [Piercing](../../core-rules/damage-types/piercing.md) damage. It inherits the damage type of the weapon it is used with, so it deals [Force](../../core-rules/damage-types/force.md) damage with the [Ne'er Misser](../../equipment/weapons/neer-misser.md).
- The AoE can include targets at different height levels, including targets at the player's height and the ground below.

## Bugs

- Since this attack does not involve an attack roll, it does not benefit from certain bonus damage sources which check the attack roll type despite listing the additional damage on the tooltip. These include:
  - [Arcane Synergy](../../conditions/arcane-synergy.md)
  - [Gloves of Archery](../../equipment/handwear/gloves-of-archery.md)
  - [Hunter's Mark](../../spells/level-1/hunters-mark.md)
  - [Sharpshooter: All In](../passive/sharpshooter-all-in.md)
  - [Titanstring Bow](../../equipment/weapons/titanstring-bow.md)

---
id: lightning-breath-ansur
title_en: Lightning Breath (Ansur)
section: features/actions
source_url: https://bg3.wiki/wiki/Lightning_Breath_(Ansur)
source_revision: 420486
source_lastmod: '2026-11-28T13:27:31Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Class actions
- Dexterity saving throws
- Actions
- Sources of Lightning damage
uids:
- Projectile_LightningBreath_Dragon_Skeletal
- Projectile_LightningBreathRetaliate_Dragon_Skeletal
properties:
  Cost: Action
  'Damage: 12~72': 12d6 Lightning
  Details:
  - 'DEX Save (Spell save DC) (On Save: Targets still take half damage.)'
  - 'Range: 60 m (200 ft)'
  - 'AoE: 6 m (20 ft) Radius'
  - 'Recharge: Per turn'
---

# Lightning Breath (Ansur)

> This article is about the lightning breath attack used by Ansur. For the attack used by Blue and Bronze Dragonborn, see [Lightning Breath](lightning-breath.md).

**Lightning Breath** is a special class action used by [Ansur](../../creatures/ansur.md). This ability allows him to breathe a column of damaging lightning in a target direction. He can use this attack as an action or as a reaction to retaliate against attackers with [Legendary Action: Draconic Wrath](../passive/legendary-action-draconic-wrath.md) in [Tactician](../../core-rules/difficulty.md) difficulty and above.

## Description

Breathe bolts of lightning that strike and possibly [Shock](../../conditions/shocked.md) your foes.

## Properties

- **Cost**: [Action](../../core-rules/resources.md)
- **Damage: 12~72**: 12d6 [Lightning](../../core-rules/damage-types/lightning.md)
- **Details**
  - [DEX](../../core-rules/abilities/dexterity.md) [Save](../../core-rules/saving-throws.md) ([Spell save DC](../../core-rules/dice-rolls.md)) (On Save: Targets still take half damage.)
  - Range: 60 m (200 ft)
  - AoE: 6 m (20 ft) Radius
  - Recharge: Per turn

## Technical details

UIDs

`Projectile_LightningBreath_Dragon_Skeletal`

`Projectile_LightningBreathRetaliate_Dragon_Skeletal`

Spell flags

[CanAreaDamageEvade](../../spells/technical/canareadamageevade-spell-flag.md), [HasHighGroundRangeExtension](../../spells/technical/hashighgroundrangeextension-spell-flag.md), [HasSomaticComponent](../../spells/technical/hassomaticcomponent-spell-flag.md), [IsHarmful](../../spells/technical/isharmful-spell-flag.md), RangeIgnoreSourceBounds, RangeIgnoreTargetBounds, [RangeIgnoreVerticalThreshold](../../spells/technical/rangeignoreverticalthreshold-spell-flag.md)

## Condition: Shocked

**[Shocked](../../conditions/shocked.md)**

Duration: 2 turns

- Cannot take [Reactions](../../core-rules/resources.md) and has [Disadvantage](../../core-rules/advantage.md) on [Ability Checks](../../core-rules/abilities.md) and [Saving Throws](../../core-rules/saving-throws.md) using [Dexterity](../../core-rules/abilities/dexterity.md).

## How to learn

Used by creatures: [Ansur](../../creatures/ansur.md)

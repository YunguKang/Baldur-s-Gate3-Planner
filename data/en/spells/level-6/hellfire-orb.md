---
id: hellfire-orb
title_en: Hellfire Orb
section: spells/level-6
source_url: https://bg3.wiki/wiki/Hellfire_Orb
source_revision: 330224
source_lastmod: '2026-11-28T13:27:31Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Spells
- Level 6 Spells
- Evocation spells
- Dexterity saving throws
- Actions
- Sources of Fire damage
uids:
- Projectile_HellfireOrb_DeathKnight
properties:
  Cost: Action
  'Damage: 20~120': 20d6 Fire
  Details:
  - 'DEX Save (DC 18) (On Save: Targets still take half damage.)'
  - 'Range: 18 m (60 ft)'
  - 'AoE: 4 m (13 ft) Radius'
  - 'Recharge: Per combat'
---

# Hellfire Orb

**Hellfire Orb** is a [level 6 evocation spell](../spells.md). It allows spellcasters to unleash a streak of fire from their hands that ignites into a large explosion at a chosen point within range. It cannot be learned by party members.

## Description

Hurl an exploding ball of hellfire that damages all nearby creatures and objects.

Hellfire ignores [resistance](../../core-rules/resistances.md) and [immunity](https://bg3.wiki/wiki/Damage_types#Immunity) to [Fire](../../core-rules/damage-types/fire.md) damage.

## Properties

- **Cost**: [Action](../../core-rules/resources.md)
- **Damage: 20~120**: 20d6 [Fire](../../core-rules/damage-types/fire.md)
- **Details**
  - [DEX](../../core-rules/abilities/dexterity.md) [Save](../../core-rules/saving-throws.md) ([DC](../../core-rules/dice-rolls.md) 18) (On Save: Targets still take half damage.)
  - Range: 18 m (60 ft)
  - AoE: 4 m (13 ft) Radius
  - Recharge: Per combat

## At higher levels

Casting this spell at a higher level grants no additional benefit.

## Technical details

UID

`Projectile_HellfireOrb_DeathKnight`

Spell flags

[CanAreaDamageEvade](../technical/canareadamageevade-spell-flag.md), [HasHighGroundRangeExtension](../technical/hashighgroundrangeextension-spell-flag.md), [HasSomaticComponent](../technical/hassomaticcomponent-spell-flag.md), [HasVerbalComponent](../technical/hasverbalcomponent-spell-flag.md), [IsHarmful](../technical/isharmful-spell-flag.md), [IsSpell](../technical/isspell-spell-flag.md), [RangeIgnoreVerticalThreshold](../technical/rangeignoreverticalthreshold-spell-flag.md)

## How to learn

Used by creatures: [That Which Guards](../../creatures/that-which-guards.md) and [Stalker Svignee](../../creatures/stalker-svignee.md)

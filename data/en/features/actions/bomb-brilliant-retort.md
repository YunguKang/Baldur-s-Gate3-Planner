---
id: bomb-brilliant-retort
title_en: Bomb (Brilliant Retort)
section: features/actions
source_url: https://bg3.wiki/wiki/Bomb_(Brilliant_Retort)
source_revision: 447394
source_lastmod: '2026-11-28T13:29:06Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Class actions
- Dexterity saving throws
- Bonus actions
- Sources of Force damage
uids:
- Projectile_UNI_BrilliantRetort
properties:
  Cost: Bonus Action
  'Damage: 12~21': 3d4 + 9 Force (halved on save)
  Details:
  - DEX Save (DC 12)
  - 'Range: 18 m (60 ft)'
  - 'AoE: 4 m (13 ft) Radius'
---

# Bomb (Brilliant Retort)

**Bomb** is an action used when a [Brilliant Retort](../../items/consumables/brilliant-retort.md) is thrown.

## Properties

- **Cost**: [Bonus Action](../../core-rules/resources.md)
- **Damage: 12~21**: 3d4 + 9 [Force](../../core-rules/damage-types/force.md) (halved on save)
- **Details**
  - [DEX](../../core-rules/abilities/dexterity.md) [Save](../../core-rules/saving-throws.md) ([DC](../../core-rules/dice-rolls.md) 12)
  - Range: 18 m (60 ft)
  - AoE: 4 m (13 ft) Radius

## Technical details

UID

`Projectile_UNI_BrilliantRetort`

Spell flags

[CanAreaDamageEvade](../../spells/technical/canareadamageevade-spell-flag.md), DisplayInItemTooltip, ImmediateCast, [IsHarmful](../../spells/technical/isharmful-spell-flag.md)

## Condition: Silenced

**[Silenced](../../conditions/silenced.md)**

Duration: 2 turns

[DEX](../../core-rules/abilities/dexterity.md) [Save](../../core-rules/saving-throws.md) ([DC](../../core-rules/dice-rolls.md) 12)

- Creature can't speak or cast spells with a verbal component, and is immune to [Thunder](../../core-rules/damage-types/thunder.md) damage.

## How to learn

Other ways to learn:

- Triggered by throwing a [Brilliant Retort](../../items/consumables/brilliant-retort.md)

## Notes

- Deals double damage against objects with [Sturdy](../../conditions/sturdy.md), [Medium Toughness](../../conditions/medium-toughness.md), or [Greater Toughness](../../conditions/greater-toughness.md).

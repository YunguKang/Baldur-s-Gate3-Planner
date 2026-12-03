---
id: combustible-coins
title_en: Combustible Coins
section: features/actions
source_url: https://bg3.wiki/wiki/Combustible_Coins
source_revision: 335612
source_lastmod: '2026-11-28T13:27:58Z'
retrieved: '2026-12-03'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Class actions
- Dexterity saving throws
- Actions
- Sources of Force damage
uids:
- Shout_CoinBomb_TollCollector
properties:
  Cost: Action
  'Damage: 3~24': 3d8 Force
  Details:
  - 'DEX Save (On Save: Targets still take half damage.)'
  - 'AoE: 5 m (17 ft) Radius'
  - 'Recharge: Per turn'
---

# Combustible Coins

**Combustible Coins** is an action available to [Gerringothe Thorm](../../creatures/gerringothe-thorm.md), which creates several piles of coins which will detonate at the end of the next round, dealing force damage.

## Description

Enchant a pile of coins to explode.

## Properties

- **Cost**: [Action](../../core-rules/resources.md)
- **Damage: 3~24**: 3d8 [Force](../../core-rules/damage-types/force.md)
- **Details**
  - [DEX](../../core-rules/abilities/dexterity.md) [Save](../../core-rules/saving-throws.md) (On Save: Targets still take half damage.)
  - AoE: 5 m (17 ft) Radius
  - Recharge: Per turn

## Technical details

UID

`Shout_CoinBomb_TollCollector`

Spell flags

[HasSomaticComponent](../../spells/technical/hassomaticcomponent-spell-flag.md), [IsEnemySpell](../../spells/technical/isenemyspell-spell-flag.md)

## Condition: Explosive Hoard

**[Explosive Hoard](../../conditions/explosive-hoard.md)**

Duration: 1 turn

- This mound of coins is primed to explode.

## How to learn

Used by creatures: [Gerringothe Thorm](../../creatures/gerringothe-thorm.md)

## Notes

- Can be removed by simply picking up the pile of enchanted coins.
- The summary is a bit misleading. Gerringothe does *not* create piles of coins for this action but instead enchants existing piles.
- Gerringothe and [Grim Visages](../../races/grim-visage.md) are immune to this damage.
- Gerringothe can only make this action if at least one pile of 100 gold from a destroyed piece of coin armour is on the floor. Such a coin pile dropped by the party does not work (but any coin pile can be exploded).
- Exploded piles of coins are not destroyed and can be picked up afterwards.

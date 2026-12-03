---
id: detonate
title_en: Detonate
section: features/actions
source_url: https://bg3.wiki/wiki/Detonate
source_revision: 417664
source_lastmod: '2026-11-28T13:27:46Z'
retrieved: '2026-12-03'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Class actions
- Actions
- Sources of Force damage
- Bugs
uids:
- Shout_GOB_DetonateSelf
properties:
  Cost: Action
  'Damage: 44~68': 8d4 + 36 Force
  Details: 'AoE: 2 m (7 ft) Radius'
---

# Detonate

**Detonate** is a class action available to [Goblin Sappers](../../creatures/goblin-sapper.md) during the [Raid the Emerald Grove](../../quests/raid-the-emerald-grove.md) quest. It detonates the powder keg carried by the sapper to deal massive damage to nearby creatures and objects. Sappers will attempt to use this action to destroy the Emerald Grove gate.

## Description

Blow up the powder keg on your back, damaging all nearby creatures and objects.

Doesn't affect creatures that have total cover from you.

## Properties

- **Cost**: [Action](../../core-rules/resources.md)
- **Damage: 44~68**: 8d4 + 36 [Force](../../core-rules/damage-types/force.md)
- **Details**: AoE: 2 m (7 ft) Radius

## Technical details

UID

`Shout_GOB_DetonateSelf`

Spell flags

[HasSomaticComponent](../../spells/technical/hassomaticcomponent-spell-flag.md), [IsEnemySpell](../../spells/technical/isenemyspell-spell-flag.md)

## How to learn

Used by creatures: [Gald](../../creatures/gald.md), [Moke](../../creatures/moke.md), and [Dextor](../../creatures/dextor.md)

## Notes

- The explosion damage is the equivalent of two [Smokepowder Barrels](../../items/consumables/smokepowder-barrel.md) (minus the secondary smokepowder surface ignition).

## Bugs

- The tooltip says this attack deals 100 [Fire](../../core-rules/damage-types/fire.md). This is incorrect as applied to creatures and the Overgrown Portcullis.
- A sapper raised as a spore servant using [Animating Spores](animating-spores.md) only deals 2d6 [Force](../../core-rules/damage-types/force.md) and 2d6 [Fire](../../core-rules/damage-types/fire.md), with a saving throw to negate the fire damage (the equivalent of a smokepowder surface igniting)

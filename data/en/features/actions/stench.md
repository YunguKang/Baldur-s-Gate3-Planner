---
id: stench
title_en: Stench
section: features/actions
source_url: https://bg3.wiki/wiki/Stench
source_revision: 440790
source_lastmod: '2026-11-28T13:27:36Z'
retrieved: '2026-12-03'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Class actions
- Bonus actions
uids:
- Shout_Stench_Ghast
properties:
  Cost: Bonus Action
  Details:
  - 'Range: Self'
  - 'AoE: 2 m (7 ft) Radius'
  - 'Creates Area: Stinking Cloud'
  - 'Recharge: Per combat'
---

# Stench

**Stench** is an action unique to [ghasts](../../races/ghast.md). It creates lingering clouds of [Nauseating](../../conditions/nauseous.md) fumes wherever the ghast moves.

## Description

Emit the stench of tomb mould and abattoirs to [Nauseate](../../conditions/ghastly-fume.md) nearby foes.

Nausea can be cleared if targets become [Wet](../../conditions/wet.md).

## Properties

- **Cost**: [Bonus Action](../../core-rules/resources.md)
- **Details**
  - Range: Self
  - AoE: 2 m (7 ft) Radius
  - Creates Area: Stinking Cloud
  - Recharge: Per combat

## Technical details

UID

`Shout_Stench_Ghast`

Spell flags

[IsEnemySpell](../../spells/technical/isenemyspell-spell-flag.md)

## Condition: Ghastly Fume

**[Ghastly Fume](../../conditions/ghastly-fume.md)**

Duration: Until [long rest](../../core-rules/resting.md)

The affected entity's foul stench creates a pungent cloud that [Nauseates](../../conditions/nauseous.md) all creatures around it.

## Area: Stinking Cloud

**[Stinking Cloud](../../core-rules/surfaces/stinking-cloud-cloud.md)**Duration: 10 turnsAoE: 2 m (7 ft) Radius Creatures caught in this cloud might be prevented from taking actions due to its foul smell. Type: [Cloud](../../core-rules/areas.md) Condition: Nauseous **[Nauseous](../../conditions/nauseous.md)**[CON](../../core-rules/abilities/constitution.md) [Save](../../core-rules/saving-throws.md) ([Spell save DC](../../core-rules/dice-rolls.md)) • Can't take [Actions](../../core-rules/resources.md)

## How to learn

Used by creatures: [Ghast (creature)](../../creatures/ghast-creature.md) and [Fallen Gur Hunter](../../creatures/fallen-gur-hunter.md)

## Notes

- The nauseating cloud does not move with the ghast. Instead, a new cloud will be created at the ghast's position at the start of each of its turns.
- A healer wearing the [Herbalist's Gloves](../../equipment/handwear/herbalists-gloves.md) can remove the [Nauseous](../../conditions/nauseous.md) condition from creatures they heal.

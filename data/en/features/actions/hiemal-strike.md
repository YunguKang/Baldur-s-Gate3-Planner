---
id: hiemal-strike
title_en: Hiemal Strike
section: features/actions
source_url: https://bg3.wiki/wiki/Hiemal_Strike
source_revision: 373860
source_lastmod: '2026-11-28T13:26:03Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Weapon actions
- Melee weapon attacks
- Actions
- Sources of Cold damage
uids:
- Target_FreezingStrike_Myrmidon_Water
properties:
  Cost: Action
  'Damage: 1~10': Normal weapon damage + 1d10 Cold
  Details:
  - Melee Weapon Attack Roll
  - 'Melee: 1.5 m (5 ft)'
---

# Hiemal Strike

**Hiemal Strike** is a [weapon action](https://bg3.wiki/wiki/Weapon_action) granted by [Trident of the Depths](../../equipment/weapons/trident-of-the-depths.md).

## Description

Pierce a creature with your frost-rimed trident and [Chill](../../conditions/chilled.md) it.

## Properties

- **Cost**: [Action](../../core-rules/resources.md)
- **Damage: 1~10**: Normal weapon damage+ 1d10 [Cold](../../core-rules/damage-types/cold.md)
- **Details**
  - Melee Weapon [Attack Roll](../../core-rules/attacks.md)
  - Melee: 1.5 m (5 ft)

## Technical details

UID

`Target_FreezingStrike_Myrmidon_Water`

Spell flags

[IsHarmful](../../spells/technical/isharmful-spell-flag.md), Wildshape

## Condition: Chilled

**[Chilled](../../conditions/chilled.md)**

Duration: 2 turns

[CON](../../core-rules/abilities/constitution.md) [Save](../../core-rules/saving-throws.md) ([DC](../../core-rules/dice-rolls.md) 13)

- Affected entity is [vulnerable](../../core-rules/resistances.md) to [Cold](../../core-rules/damage-types/cold.md) damage and [resistant](../../core-rules/resistances.md) to [Fire](../../core-rules/damage-types/fire.md) damage.
- Applying [Wet](../../conditions/wet.md) to a chilled entity will make it [Frozen](../../conditions/frozen.md) for Duration: 1 turn.

## How to learn

Granted by items:

- [Trident of the Depths](../../equipment/weapons/trident-of-the-depths.md)

Used by creatures: [Water Myrmidon](../../creatures/water-myrmidon.md)

## Notes

- This weapon action has no recharge time or other limitations and is strictly better than the myrmidon's standard attack.

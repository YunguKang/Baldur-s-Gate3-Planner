---
id: bursting-brood
title_en: Bursting Brood
section: features/actions
source_url: https://bg3.wiki/wiki/Bursting_Brood
source_revision: 448881
source_lastmod: '2026-11-28T13:25:02Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Actions with unspecified attack roll type
- Class actions
- Actions
- Sources of Piercing damage
uids:
- Projectile_BurstingBrood_Spider
properties:
  Cost: Action
  'Damage: 2~20': 2d10 Piercing
  Details:
  - Attack Roll
  - 'Range: 9 m (30 ft)'
---

# Bursting Brood

**Bursting Brood** is an action available to the level 11 or higher [Wolf Spider Companion](wolf-spider-companion.md) from the [Beast Master](../../classes/subclasses/beast-master.md) ranger that deals damage and infests a target.

## Description

Launch of clutch of brood to [Infest](../../conditions/infested-bursting-brood.md) your target.

## Properties

- **Cost**: [Action](../../core-rules/resources.md)
- **Damage: 2~20**: 2d10 [Piercing](../../core-rules/damage-types/piercing.md)
- **Details**
  - [Attack Roll](../../core-rules/attacks.md)
  - Range: 9 m (30 ft)

## Technical details

UID

`Projectile_BurstingBrood_Spider`

Spell flags

[HasHighGroundRangeExtension](../../spells/technical/hashighgroundrangeextension-spell-flag.md), [IsHarmful](../../spells/technical/isharmful-spell-flag.md)

## Condition: Infested (Bursting Brood)

**[Infested](../../conditions/infested-bursting-brood.md)**

Duration: Until [long rest](../../core-rules/resting.md)

- Crawling with tiny spiders that deal 1d4 Piercing damage and 1d4 Necrotic damage each turn.
- At the start of your turn you can make a [Dexterity](../../core-rules/abilities/dexterity.md) [Saving Throw](../../core-rules/saving-throws.md) to try and remove the infestation.

## How to learn

Classes:

- Class level 11: [Beast Master](../../classes/subclasses/beast-master.md)

Used by creatures: [Aranea Aculeata](../../creatures/aranea-aculeata.md)

## Notes

- The [Attack Roll](../../core-rules/attacks.md) uses Strength unlike all of [Wolf Spider Companion](wolf-spider-companion.md)'s other abilities which use Dexterity. At level 11, the spider will have 18 Dexterity, but only 12 Strength, so this attack roll will be significantly more difficult than its other attacks.
- Both the [Piercing](../../core-rules/damage-types/piercing.md) and [Necrotic](../../core-rules/damage-types/necrotic.md) components of [Infested](../../conditions/infested-bursting-brood.md) will be boosted by [Companion's Bond](../passive/companions-bond.md) and [Prey's Scent](../passive/preys-scent.md) for as long as the spider is alive. If the spider dies these bonuses will no longer apply.

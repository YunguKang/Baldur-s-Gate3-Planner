---
id: explosive-icicle
title_en: Explosive Icicle
section: features/actions
source_url: https://bg3.wiki/wiki/Explosive_Icicle
source_revision: 441508
source_lastmod: '2026-11-28T13:26:03Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Class actions
- Ranged spell attacks
- Actions
- Sources of Cold damage
uids:
- Projectile_ExplosiveIcicle_Myrmidon_Water
- Projectile_ExplosiveIcicle_Wildshape_Myrmidon_Water
properties:
  Cost: Action
  'Damage: 9~72': 3d8 Cold + 3d8 Cold + 3d8 Cold
  Details:
  - Ranged Spell Attack Roll
  - 'Range: 18 m (60 ft)'
  - 'AoE: 2 m (7 ft) Radius'
  - 'Creates Area: Ice'
---

# Explosive Icicle

**Explosive Icicle** is a [Water Myrmidon](../../creatures/water-myrmidon.md) action. Myrmidons use this ability to shoot three explosive blasts of ice, freezing the surrounding ground.

## Description

Hurl three tridents forged of glistening ice that pierce targets and create ice surfaces on impact.

## Properties

- **Cost**: [Action](../../core-rules/resources.md)
- **Damage: 9~72**: 3d8 [Cold](../../core-rules/damage-types/cold.md)+ 3d8 [Cold](../../core-rules/damage-types/cold.md)+ 3d8 [Cold](../../core-rules/damage-types/cold.md)
- **Details**
  - Ranged Spell [Attack Roll](../../core-rules/attacks.md)
  - Range: 18 m (60 ft)
  - AoE: 2 m (7 ft) Radius
  - Creates Area: Ice

## Technical details

UIDs

`Projectile_ExplosiveIcicle_Myrmidon_Water`

Version used by NPC and summoned myrmidons

`Projectile_ExplosiveIcicle_Wildshape_Myrmidon_Water`

Version used used in Wild Shape form which does magical damage

Spell flags

[IsMelee](../../spells/technical/ismelee-spell-flag.md), Wildshape

## Area: Ice

**[Ice](../../core-rules/surfaces/ice.md)**Duration: 2 turnsAoE: 2 m (7 ft) Radius Difficult terrain - [movement speed](../../core-rules/resources.md) is halved and creatures may fall Prone. Type: [Surface](../../core-rules/areas.md) Condition: Prone **[Prone](../../conditions/prone.md)**Duration: 1 turn[DEX](../../core-rules/abilities/dexterity.md) [Save](../../core-rules/saving-throws.md) ([Spell save DC](../../core-rules/dice-rolls.md)) • Can't move or take [Actions](../../core-rules/resources.md), [Bonus Actions](../../core-rules/resources.md), or [Reactions](../../core-rules/resources.md), and has [Disadvantage](../../core-rules/advantage.md) on [Strength](../../core-rules/abilities/strength.md) and [Dexterity](../../core-rules/abilities/dexterity.md) [Saving Throws](../../core-rules/saving-throws.md).<br>• Attacks against a Prone creature have [Advantage](../../core-rules/advantage.md) if they're made within 3 m (10 ft) of the creature.<br>• A Prone creature must spend half its [Movement Speed](../../core-rules/resources.md) to stand up.<br>• Falling Prone immediately ends [Concentration](../../core-rules/concentration.md).<br>• If a creatures falls Prone on its turn, the turn immediately ends. Condition: Difficult Terrain **[Difficult Terrain](../../conditions/difficult-terrain.md)**Duration: Whilst on surface • [Movement Speed](../../core-rules/resources.md) halved

## How to learn

Used by creatures: [Water Myrmidon](../../creatures/water-myrmidon.md) and [Wild Shape: Water Myrmidon](wild-shape-water-myrmidon.md)

## Notes

- The three projectiles can be targeted independently.
- A separate attack roll is made for each target hit in the explosion radius by each projectile.
- Allies can suffer collateral damage from the explosion, but it does not damage the myrmidon itself.
- This ability uses a ranged spell attack roll. The spellcasting ability for a myrmidon summoned with [Conjure Elemental: Water Myrmidon](../../spells/level-6/conjure-elemental-water-myrmidon.md) is [Intelligence](../../core-rules/abilities/intelligence.md), but it has an Intelligence score of just 8. As a result, this ability will be considerably less accurate when used by a summoned myrmidon than when used by a druid with [Wild Shape: Water Myrmidon](wild-shape-water-myrmidon.md).

---
id: elemental-retort
title_en: Elemental Retort
section: spells/level-5
source_url: https://bg3.wiki/wiki/Elemental_Retort
source_revision: 418113
source_lastmod: '2026-11-28T13:25:45Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Spells
- Level 5 Spells
- Evocation spells
- Dexterity saving throws
- Sources of Lightning damage
- Sources of Poison damage
- Sources of Fire damage
- Sources of Cold damage
- Bugs
uids:
- Target_LOW_RamazithsTower_Dummy
properties:
  Details:
  - 'DEX Save (Spell save DC) (On Save: Target still takes half damage)'
  - 'Range: 18 m (60 ft)'
---

# Elemental Retort

> For the passive feature/reaction that triggers this class action, see [Elemental Retort](https://bg3.wiki/wiki/Elemental_Retort_(passive_feature)).

**Elemental Retort** is a [level 5 evocation spell](../spells.md). It is unique to [Lorroakan](../../creatures/lorroakan.md), allowing him to retaliate with elemental damage siphoned from his myrmidons when attacked. Each of Lorroakan's myrmidons adds 3d8 damage to to this spell and an additional [Reaction](../../core-rules/resources.md) to cast it with. It cannot be learned by party members.

## Description

When you take damage, you can retaliate, blasting your attacker with the elemental damage of each myrmidon currently [Siphoned](https://bg3.wiki/wiki/Elemental_Siphon).

## Properties

Damage: 12~963d8 [Lightning](../../core-rules/damage-types/lightning.md) (If Air Myrmidon is alive)+ 3d8 [Poison](../../core-rules/damage-types/poison.md) (If Earth Myrmidon is alive)+ 3d8 [Fire](../../core-rules/damage-types/fire.md) (If Fire Myrmidon is alive)+ 3d8 [Cold](../../core-rules/damage-types/cold.md) (If Water Myrmidon is alive)

- **Details**
  - [DEX](../../core-rules/abilities/dexterity.md) [Save](../../core-rules/saving-throws.md) ([Spell save DC](../../core-rules/dice-rolls.md)) (On Save: Target still takes half damage)
  - Range: 18 m (60 ft)

## At higher levels

Casting this spell at a higher level grants no additional benefit.

## Technical details

UID

`Target_LOW_RamazithsTower_Dummy`

Spell flags

[HasHighGroundRangeExtension](https://bg3.wiki/wiki/HasHighGroundRangeExtension_(spell_flag)), [HasSomaticComponent](https://bg3.wiki/wiki/HasSomaticComponent_(spell_flag)), [HasVerbalComponent](https://bg3.wiki/wiki/HasVerbalComponent_(spell_flag)), [IsEnemySpell](https://bg3.wiki/wiki/IsEnemySpell_(spell_flag)), [IsHarmful](https://bg3.wiki/wiki/IsHarmful_(spell_flag)), [IsSpell](https://bg3.wiki/wiki/IsSpell_(spell_flag)), [RangeIgnoreVerticalThreshold](https://bg3.wiki/wiki/RangeIgnoreVerticalThreshold_(spell_flag))

## How to learn

Used by creatures: [Lorroakan](../../creatures/lorroakan.md)

## Notes

- At full power, this spell can be devastating as it deals 12d8 damage and can be used up to 5 times per round. It even penetrates resistances on [Tactician](../../core-rules/difficulty.md) because of Lorroakan's [Elemental Adept](../../feats/feats.md) feats.
- Killing a myrmidon will remove 3d8 damage and one [Reaction](../../core-rules/resources.md).
- Killing all four myrmidons will completely negate the spell.
- Aside from killing the myrmidons, this spell can be blocked by any of the normal [reaction blocking conditions](../../core-rules/actions.md).
  - Actions that successfully inflict a reaction blocking condition don't necessarily trigger elemental retort themselves.[*verify*]

## Bugs

- [Silence](../../conditions/silenced.md) does not prevent Lorroakan from casting this spell despite technically requiring a verbal component.
- This reaction can trigger off any action that targets Lorroakan, not just ones that damage him as the tooltip claims.

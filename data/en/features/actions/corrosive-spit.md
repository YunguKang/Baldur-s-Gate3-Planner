---
id: corrosive-spit
title_en: Corrosive Spit
section: features/actions
source_url: https://bg3.wiki/wiki/Corrosive_Spit
source_revision: 446409
source_lastmod: '2026-11-28T13:25:11Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Class actions
- Constitution saving throws
- Actions
- Sources of Acid damage
- Bugs
uids:
- Projectile_CorrosiveSpit_Dilophosaurus
properties:
  Cost: Action
  'Damage: 4~34': 2d8 + 1d8 Acid + 1d10 Acid (Per turn)
  Details:
  - 'CON Save (Spell save DC) (On Save: Target takes no damage)'
  - 'Range: 18 m (60 ft)'
---

# Corrosive Spit

**Corrosive Spit** is an action available in [Wild Shape: Dilophosaurus](https://bg3.wiki/wiki/Wild_Shape:_Dilophosaurus) form which weakens a target's [Armour Class](https://bg3.wiki/wiki/Armour_Class) over time.

## Description

Spray a target with corrosive fluids that slowly melt away its [Armour Class](https://bg3.wiki/wiki/Armour_Class).

The target's Armour Class decreases by 1 per turn, to a maximum penalty of -5. Water removes the spit and its effects.

## Properties

- **Cost**: [Action](https://bg3.wiki/wiki/Resources#Action)
- **Damage: 4~34**: 2d8 + 1d8 [Acid](https://bg3.wiki/wiki/Acid)+ 1d10 [Acid](https://bg3.wiki/wiki/Acid) (Per turn)
- **Details**
  - [CON](https://bg3.wiki/wiki/Constitution) [Save](https://bg3.wiki/wiki/Saving_throws) ([Spell save DC](https://bg3.wiki/wiki/Dice_rolls#Spell_save_DC)) (On Save: Target takes no damage)
  - Range: 18 m (60 ft)

## At higher levels

At level 12, the damage increases to:

**Damage: 4~36**

2d8 + 1d10 [Acid](https://bg3.wiki/wiki/Acid)

+ 1d10 [Acid](https://bg3.wiki/wiki/Acid) (Per turn)

## Technical details

UID

`Projectile_CorrosiveSpit_Dilophosaurus`

## Condition: Corrosive Spit: Dissolving (-1)

**[Corrosive Spit: Dissolving](https://bg3.wiki/wiki/Corrosive_Spit:_Dissolving_(-1))**

Duration: 5 turns

[CON](https://bg3.wiki/wiki/Constitution) [Save](https://bg3.wiki/wiki/Saving_throws) ([Spell save DC](https://bg3.wiki/wiki/Dice_rolls#Spell_save_DC))

- Takes 1d10 [Acid](https://bg3.wiki/wiki/Acid) damage per turn.
- Affected entity's [Armour Class](https://bg3.wiki/wiki/Armour_Class) has been reduced by 1. The spit will keep eating away at its defences, further reducing its Armour Class, unless it is washed away with water.

## How to learn

Used by creatures: [Wild Shape: Dilophosaurus](https://bg3.wiki/wiki/Wild_Shape:_Dilophosaurus)

## Notes

- Corrosive Spit does not count as an attack for the purposes of [Wild Strike](https://bg3.wiki/wiki/Wild_Strike) or [Improved Wild Strike](https://bg3.wiki/wiki/Improved_Wild_Strike).
- Corrosive Spit: Dissolving immediately deals 1d10 [Acid](https://bg3.wiki/wiki/Acid) to the target upon application, and then deals an additional 1d10 [Acid](https://bg3.wiki/wiki/Acid) to the target on the end of its next four turns, for a total of 5d10 [Acid](https://bg3.wiki/wiki/Acid) damage.

## Bugs

- This action lacks the [IsHarmful](https://bg3.wiki/wiki/IsHarmful_(spell_flag)) [spell flag](https://bg3.wiki/wiki/Spell_flags), and as such is able to target creatures affected by [Sanctuary](https://bg3.wiki/wiki/Sanctuary_(condition)).

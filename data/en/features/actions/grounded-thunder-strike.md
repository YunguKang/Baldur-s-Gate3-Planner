---
id: grounded-thunder-strike
title_en: Grounded Thunder Strike
section: features/actions
source_url: https://bg3.wiki/wiki/Grounded_Thunder_Strike
source_revision: 419183
source_lastmod: '2026-11-28T13:26:03Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Class actions
- Melee unarmed attacks
- Actions
- Sources of Bludgeoning damage
- Sources of Thunder damage
- Bugs
uids:
- Target_ThunderousPunch_Wildshape_Myrmidon_Earth
- Target_ThunderousPunch_Myrmidon_Earth
properties:
  Cost: Action
  'Damage: 8~35 + modifiers': 5 + Strength modifier Bludgeoning + 3d10 Thunder
  Details:
  - Melee Unarmed Attack Roll
  - 'Melee: 1.5 m (5 ft)'
---

# Grounded Thunder Strike

**Grounded Thunder Strike** is a melee attack available to [Earth Myrmidons](https://bg3.wiki/wiki/Earth_Myrmidon) which deals significant [Thunder](https://bg3.wiki/wiki/Thunder) damage and has a chance to knock targets [Prone](https://bg3.wiki/wiki/Prone).

## Description

Wallop a foe with a fist of stone and thunder, potentially knocking them [Prone](https://bg3.wiki/wiki/Prone).

## Properties

- **Cost**: [Action](https://bg3.wiki/wiki/Resources#Action)
- **Damage: 8~35 + modifiers**: 5 + [Strength modifier](https://bg3.wiki/wiki/Strength#Strength_modifier_chart) [Bludgeoning](https://bg3.wiki/wiki/Bludgeoning)+ 3d10 [Thunder](https://bg3.wiki/wiki/Thunder)
- **Details**
  - Melee Unarmed [Attack Roll](https://bg3.wiki/wiki/Attack_Roll)
  - Melee: 1.5 m (5 ft)

## Technical details

UIDs

`Target_ThunderousPunch_Wildshape_Myrmidon_Earth`

`Target_ThunderousPunch_Myrmidon_Earth`

Spell flags

DisableBlood, [IsAttack](https://bg3.wiki/wiki/IsAttack_(spell_flag)), [IsHarmful](https://bg3.wiki/wiki/IsHarmful_(spell_flag)), [IsMelee](https://bg3.wiki/wiki/IsMelee_(spell_flag))

## Condition: Prone

**[Prone](https://bg3.wiki/wiki/Prone)**

Duration: 2 turns

[CON](https://bg3.wiki/wiki/Constitution) [Save](https://bg3.wiki/wiki/Saving_throws) ([DC](https://bg3.wiki/wiki/DC) 13)

- Can't move or take [Actions](https://bg3.wiki/wiki/Resources#Action), [Bonus Actions](https://bg3.wiki/wiki/Resources#Bonus_Action), or [Reactions](https://bg3.wiki/wiki/Resources#Reaction), and has [Disadvantage](https://bg3.wiki/wiki/Disadvantage) on [Strength](https://bg3.wiki/wiki/Strength) and [Dexterity](https://bg3.wiki/wiki/Dexterity) [Saving Throws](https://bg3.wiki/wiki/Saving_Throw).
- Attacks against a Prone creature have [Advantage](https://bg3.wiki/wiki/Advantage) if they're made within 3 m (10 ft) of the creature.
- A Prone creature must spend half its [Movement Speed](https://bg3.wiki/wiki/Resources#Movement_speed) to stand up.
- Falling Prone immediately ends [Concentration](https://bg3.wiki/wiki/Concentration).
- If a creatures falls Prone on its turn, the turn immediately ends.

## How to learn

Used by creatures: [Earth Myrmidon](https://bg3.wiki/wiki/Earth_Myrmidon) and [Wild Shape: Earth Myrmidon](https://bg3.wiki/wiki/Wild_Shape:_Earth_Myrmidon)

## Notes

- [Tavern Brawler](https://bg3.wiki/wiki/Tavern_Brawler) will add your Strength modifier to both the Thunder and Bludgeoning damage rolls. This is a total of twice for Bludgeoning, and once for Thunder (including Honour mode).

## Bugs

- The tooltip incorrectly shows the damage as 1d10 + Strength Modifier [Bludgeoning](https://bg3.wiki/wiki/Bludgeoning) + 1d10 [Thunder](https://bg3.wiki/wiki/Thunder) damage.

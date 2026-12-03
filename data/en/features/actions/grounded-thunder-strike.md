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

**Grounded Thunder Strike** is a melee attack available to [Earth Myrmidons](../../creatures/earth-myrmidon.md) which deals significant [Thunder](../../core-rules/damage-types/thunder.md) damage and has a chance to knock targets [Prone](../../conditions/prone.md).

## Description

Wallop a foe with a fist of stone and thunder, potentially knocking them [Prone](../../conditions/prone.md).

## Properties

- **Cost**: [Action](../../core-rules/resources.md)
- **Damage: 8~35 + modifiers**: 5 + [Strength modifier](../../core-rules/abilities/strength.md) [Bludgeoning](../../core-rules/damage-types/bludgeoning.md)+ 3d10 [Thunder](../../core-rules/damage-types/thunder.md)
- **Details**
  - Melee Unarmed [Attack Roll](../../core-rules/attacks.md)
  - Melee: 1.5 m (5 ft)

## Technical details

UIDs

`Target_ThunderousPunch_Wildshape_Myrmidon_Earth`

`Target_ThunderousPunch_Myrmidon_Earth`

Spell flags

DisableBlood, [IsAttack](../../spells/technical/isattack-spell-flag.md), [IsHarmful](../../spells/technical/isharmful-spell-flag.md), [IsMelee](../../spells/technical/ismelee-spell-flag.md)

## Condition: Prone

**[Prone](../../conditions/prone.md)**

Duration: 2 turns

[CON](../../core-rules/abilities/constitution.md) [Save](../../core-rules/saving-throws.md) ([DC](../../core-rules/dice-rolls.md) 13)

- Can't move or take [Actions](../../core-rules/resources.md), [Bonus Actions](../../core-rules/resources.md), or [Reactions](../../core-rules/resources.md), and has [Disadvantage](../../core-rules/advantage.md) on [Strength](../../core-rules/abilities/strength.md) and [Dexterity](../../core-rules/abilities/dexterity.md) [Saving Throws](../../core-rules/saving-throws.md).
- Attacks against a Prone creature have [Advantage](../../core-rules/advantage.md) if they're made within 3 m (10 ft) of the creature.
- A Prone creature must spend half its [Movement Speed](../../core-rules/resources.md) to stand up.
- Falling Prone immediately ends [Concentration](../../core-rules/concentration.md).
- If a creatures falls Prone on its turn, the turn immediately ends.

## How to learn

Used by creatures: [Earth Myrmidon](../../creatures/earth-myrmidon.md) and [Wild Shape: Earth Myrmidon](wild-shape-earth-myrmidon.md)

## Notes

- [Tavern Brawler](../passive/tavern-brawler.md) will add your Strength modifier to both the Thunder and Bludgeoning damage rolls. This is a total of twice for Bludgeoning, and once for Thunder (including Honour mode).

## Bugs

- The tooltip incorrectly shows the damage as 1d10 + Strength Modifier [Bludgeoning](../../core-rules/damage-types/bludgeoning.md) + 1d10 [Thunder](../../core-rules/damage-types/thunder.md) damage.

---
id: pounce-panther
title_en: Pounce (Panther)
section: features/actions
source_url: https://bg3.wiki/wiki/Pounce_(Panther)
source_revision: 449273
source_lastmod: '2026-11-28T13:25:06Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Class actions
- Strength saving throws
- Actions
- Movement-expending actions
- Sources of Piercing damage
- Bugs
uids:
- Projectile_Pounce_Panther_Summon
properties:
  Cost: Action + Movement Speed
  'Damage: 2~16 + modifiers': 2d8 + Dexterity modifier Piercing
  Details:
  - STR Save (Spell save DC)
  - 'Range: Jump range'
  - 'Recharge: Per turn'
---

# Pounce (Panther)

> This article is about the panther attack. For other uses, see [Pounce (disambiguation)](https://bg3.wiki/wiki/Pounce_(disambiguation)).

**Pounce** is an action available in [Wild Shape: Panther](https://bg3.wiki/wiki/Wild_Shape:_Panther) form. It can be used to knock a target [Prone](https://bg3.wiki/wiki/Prone), making it susceptible to [Jugular Strike](https://bg3.wiki/wiki/Jugular_Strike).

## Description

Leap at a target to bite it and potentially knock it [Prone](https://bg3.wiki/wiki/Prone).

## Properties

- **Cost**: [Action](https://bg3.wiki/wiki/Resources#Action) + [Movement Speed](https://bg3.wiki/wiki/Resources#Movement_speed)
- **Damage: 2~16 + modifiers**: 2d8 + [Dexterity modifier](https://bg3.wiki/wiki/Dexterity#Dexterity_modifier_chart) [Piercing](https://bg3.wiki/wiki/Piercing)
- **Details**
  - [STR](https://bg3.wiki/wiki/Strength) [Save](https://bg3.wiki/wiki/Saving_throws) ([Spell save DC](https://bg3.wiki/wiki/Dice_rolls#Spell_save_DC))
  - Range: [Jump](https://bg3.wiki/wiki/Jump) range
  - Recharge: Per turn

## At higher levels

- At level 4, this attack deals an additional 1d6 [Bludgeoning](https://bg3.wiki/wiki/Bludgeoning) damage.
- At level 8, this additional damage becomes 1d8 [Bludgeoning](https://bg3.wiki/wiki/Bludgeoning).
- At level 12, this additional damage becomes 1d10 [Bludgeoning](https://bg3.wiki/wiki/Bludgeoning).

## Technical details

UID

`Projectile_Pounce_Panther_Summon`

Spell flags

[IgnoreVisionBlock](https://bg3.wiki/wiki/IgnoreVisionBlock_(spell_flag)), [IsJump](https://bg3.wiki/wiki/IsJump_(spell_flag))

## Condition: Prone

**[Prone](https://bg3.wiki/wiki/Prone)**

Duration: 2 turns

[STR](https://bg3.wiki/wiki/Strength) [Save](https://bg3.wiki/wiki/Saving_throws) ([Spell save DC](https://bg3.wiki/wiki/Dice_rolls#Spell_save_DC))

- Can't move or take [Actions](https://bg3.wiki/wiki/Resources#Action), [Bonus Actions](https://bg3.wiki/wiki/Resources#Bonus_Action), or [Reactions](https://bg3.wiki/wiki/Resources#Reaction), and has [Disadvantage](https://bg3.wiki/wiki/Disadvantage) on [Strength](https://bg3.wiki/wiki/Strength) and [Dexterity](https://bg3.wiki/wiki/Dexterity) [Saving Throws](https://bg3.wiki/wiki/Saving_Throw).
- Attacks against a Prone creature have [Advantage](https://bg3.wiki/wiki/Advantage) if they're made within 3 m (10 ft) of the creature.
- A Prone creature must spend half its [Movement Speed](https://bg3.wiki/wiki/Resources#Movement_speed) to stand up.
- Falling Prone immediately ends [Concentration](https://bg3.wiki/wiki/Concentration).
- If a creatures falls Prone on its turn, the turn immediately ends.

## How to learn

Used by creatures: [Wild Shape: Panther](https://bg3.wiki/wiki/Wild_Shape:_Panther)

## Notes

- The range is equal to the normal [Jump](https://bg3.wiki/wiki/Jump) range which with the panther's [Strength](https://bg3.wiki/wiki/Strength) of 14 is 6.5 m (22 ft). Any modifiers that affect jump range also apply to Pounce.
- Unlike a normal jump, the movement cost of Pounce is equal to the distance travelled. With jump range bonuses like [Enhance Leap](https://bg3.wiki/wiki/Enhance_Leap), the range of Pounce will be limited by your movement speed.
- Also, unlike similar wild shape pounce abilities such as [Pounce (Dilophosaurus)](https://bg3.wiki/wiki/Pounce_(Dilophosaurus)) or [Crushing Flight](https://bg3.wiki/wiki/Crushing_Flight_(Owlbear_Wild_Shape)), the panther's pounce requires a full [Action](https://bg3.wiki/wiki/Resources#Action).
- Pounce does not count as an attack for the purposes of [Wild Strike](https://bg3.wiki/wiki/Wild_Strike) and [Improved Wild Strike](https://bg3.wiki/wiki/Improved_Wild_Strike) so you cannot pounce and attack with the same [Action](https://bg3.wiki/wiki/Resources#Action).

## Bugs

- The in-game tooltip says the damage dealt is [Piercing](https://bg3.wiki/wiki/Piercing), but it actually is [Bludgeoning](https://bg3.wiki/wiki/Bludgeoning).

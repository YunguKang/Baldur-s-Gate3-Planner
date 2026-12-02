---
id: stormheart-nova
title_en: Stormheart Nova
section: features/actions
source_url: https://bg3.wiki/wiki/Stormheart_Nova
source_revision: 433258
source_lastmod: '2026-11-28T13:27:31Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Class actions
- Dexterity saving throws
- Actions
- Sources of Lightning damage
- Bugs
- Actions that push or pull
uids:
- Projectile_SuperNova_Dragon_Skeletal
properties:
  Cost: Action
  'Damage: 18~180': 18d10 Lightning
  Details:
  - 'DEX Save (Spell save DC) (On Save: Targets still take half damage and are not pushed back. [ See: Bugs ])'
  - 'Range: Self'
  - 'AoE: 40 m (133 ft) Radius'
  - 'Pushes: 2 m (7 ft)'
  - 'Recharge: Per turn'
---

# Stormheart Nova

> See also: [Gather Power](https://bg3.wiki/wiki/Gather_Power)

**Stormheart Nova** is a unique class action available only to [Ansur](https://bg3.wiki/wiki/Ansur). After [Gathering Power](https://bg3.wiki/wiki/Gather_Power), Ansur will use this action to unleash a devastating blast of lightning damage, hitting every creature who has not taken cover.

## Description

Blast the entire arena with an explosion of lightning, possibly [Shocking](https://bg3.wiki/wiki/Shocked) your foes.

## Properties

- **Cost**: [Action](https://bg3.wiki/wiki/Resources#Action)
- **Damage: 18~180**: 18d10 [Lightning](https://bg3.wiki/wiki/Lightning)
- **Details**
  - [DEX](https://bg3.wiki/wiki/Dexterity) [Save](https://bg3.wiki/wiki/Saving_throws) ([Spell save DC](https://bg3.wiki/wiki/Dice_rolls#Spell_save_DC)) (On Save: Targets still take half damage and are not pushed back.*[See: Bugs]*)
  - Range: Self
  - AoE: 40 m (133 ft) Radius
  - Pushes: 2 m (7 ft)
  - Recharge: Per turn

## Technical details

UID

`Projectile_SuperNova_Dragon_Skeletal`

Spell flags

[CanAreaDamageEvade](https://bg3.wiki/wiki/CanAreaDamageEvade_(spell_flag)), CannotTargetCharacter, CannotTargetItems, [HasSomaticComponent](https://bg3.wiki/wiki/HasSomaticComponent_(spell_flag)), [IsHarmful](https://bg3.wiki/wiki/IsHarmful_(spell_flag)), RangeIgnoreSourceBounds, RangeIgnoreTargetBounds, [RangeIgnoreVerticalThreshold](https://bg3.wiki/wiki/RangeIgnoreVerticalThreshold_(spell_flag))

## Condition: Shocked

**[Shocked](https://bg3.wiki/wiki/Shocked)**

Duration: 2 turns

[DEX](https://bg3.wiki/wiki/Dexterity) [Save](https://bg3.wiki/wiki/Saving_throws) ([Spell save DC](https://bg3.wiki/wiki/Dice_rolls#Spell_save_DC))

- Cannot take [Reactions](https://bg3.wiki/wiki/Resources#Reaction) and has [Disadvantage](https://bg3.wiki/wiki/Disadvantage) on [Ability Checks](https://bg3.wiki/wiki/Ability_Check) and [Saving Throws](https://bg3.wiki/wiki/Saving_Throws) using [Dexterity](https://bg3.wiki/wiki/Dexterity).

## Condition: Prone

**[Prone](https://bg3.wiki/wiki/Prone)**

Duration: 2 turns

[DEX](https://bg3.wiki/wiki/Dexterity) [Save](https://bg3.wiki/wiki/Saving_throws) ([Spell save DC](https://bg3.wiki/wiki/Dice_rolls#Spell_save_DC))

- Can't move or take [Actions](https://bg3.wiki/wiki/Resources#Action), [Bonus Actions](https://bg3.wiki/wiki/Resources#Bonus_Action), or [Reactions](https://bg3.wiki/wiki/Resources#Reaction), and has [Disadvantage](https://bg3.wiki/wiki/Disadvantage) on [Strength](https://bg3.wiki/wiki/Strength) and [Dexterity](https://bg3.wiki/wiki/Dexterity) [Saving Throws](https://bg3.wiki/wiki/Saving_Throw).
- Attacks against a Prone creature have [Advantage](https://bg3.wiki/wiki/Advantage) if they're made within 3 m (10 ft) of the creature.
- A Prone creature must spend half its [Movement Speed](https://bg3.wiki/wiki/Resources#Movement_speed) to stand up.
- Falling Prone immediately ends [Concentration](https://bg3.wiki/wiki/Concentration).
- If a creatures falls Prone on its turn, the turn immediately ends.

## How to learn

Used by creatures: [Ansur](https://bg3.wiki/wiki/Ansur)

## Bugs

- Stormheart Nova is supposed to give targets a saving throw to halve its damage, but because the spell is cast via scripting, this saving throw does not occur, and every character hit by Stormheart Nova takes full damage and is pushed back.

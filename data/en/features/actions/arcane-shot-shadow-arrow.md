---
id: arcane-shot-shadow-arrow
title_en: 'Arcane Shot: Shadow Arrow'
section: features/actions
source_url: https://bg3.wiki/wiki/Arcane_Shot:_Shadow_Arrow
source_revision: 416037
source_lastmod: '2026-11-28T13:28:43Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Weapon actions
- Wisdom saving throws
- Ranged weapon attacks
- Actions
- Sources of Psychic damage
- Bugs
- Patch 8 content
uids:
- Projectile_ArcaneShot_ShadowArrow
properties:
  Cost: Action
  Cost on hit: Arcane Arrow
  'Damage: 2~12': Normal weapon damage + 2d6 Psychic
  Details:
  - Ranged Weapon Attack Roll
  - WIS Save (Spell save DC)
  - 'Range: Normal weapon range'
---

# Arcane Shot: Shadow Arrow

**Arcane Shot: Shadow Arrow** is a special arcane arrow attack available to [Arcane Archers](https://bg3.wiki/wiki/Arcane_Archer) which deals an extra 2d6 [Psychic](https://bg3.wiki/wiki/Psychic) damage and potentially blinds the target.

## Description

Use Illusion magic to deal an additional 2d6 [Psychic](https://bg3.wiki/wiki/Psychic) damage. Target must succeed a [Saving Throw](https://bg3.wiki/wiki/Saving_Throw) or become [Blinded](https://bg3.wiki/wiki/Blinded).

## Properties

- **Cost**: [Action](https://bg3.wiki/wiki/Resources#Action)
- **Cost on hit**: [Arcane Arrow](https://bg3.wiki/wiki/Arcane_Arrow)
- **Damage: 2~12**: Normal weapon damage+ 2d6 [Psychic](https://bg3.wiki/wiki/Psychic)
- **Details**
  - Ranged Weapon [Attack Roll](https://bg3.wiki/wiki/Attack_Roll)
  - [WIS](https://bg3.wiki/wiki/Wisdom) [Save](https://bg3.wiki/wiki/Saving_throws) ([Spell save DC](https://bg3.wiki/wiki/Dice_rolls#Spell_save_DC))
  - Range: Normal weapon range

## Technical details

UID

`Projectile_ArcaneShot_ShadowArrow`

Spell flags

[HasHighGroundRangeExtension](https://bg3.wiki/wiki/HasHighGroundRangeExtension_(spell_flag)), [IsAttack](https://bg3.wiki/wiki/IsAttack_(spell_flag)), [IsHarmful](https://bg3.wiki/wiki/IsHarmful_(spell_flag)), [RangeIgnoreVerticalThreshold](https://bg3.wiki/wiki/RangeIgnoreVerticalThreshold_(spell_flag))

## Condition: Blinded

**[Blinded](https://bg3.wiki/wiki/Blinded)**

Duration: 2 turns

[WIS](https://bg3.wiki/wiki/Wisdom) [Save](https://bg3.wiki/wiki/Saving_throws) ([Spell save DC](https://bg3.wiki/wiki/Dice_rolls#Spell_save_DC))

- Has [Disadvantage](https://bg3.wiki/wiki/Disadvantage) on [Attack Rolls](https://bg3.wiki/wiki/Attack_Roll). Range of attacks and spells reduced to 3 m (10 ft).
- Attack Rolls against Blinded creatures have [Advantage](https://bg3.wiki/wiki/Advantage).

## How to learn

Classes:

- Class level 3: [Arcane Archer](https://bg3.wiki/wiki/Arcane_Archer)

## Bugs

- Due to an incorrectly used `DamageBonus` function, the bonus damage that Arcane Shots deliver on striking an enemy is not doubled on a [critical hit](https://bg3.wiki/wiki/Critical_hit).

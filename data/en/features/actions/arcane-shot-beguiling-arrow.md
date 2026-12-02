---
id: arcane-shot-beguiling-arrow
title_en: 'Arcane Shot: Beguiling Arrow'
section: features/actions
source_url: https://bg3.wiki/wiki/Arcane_Shot:_Beguiling_Arrow
source_revision: 416031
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
- Projectile_ArcaneShot_BeguilingArrow
properties:
  Cost: Action
  Cost on hit: Arcane Arrow
  'Damage: 2~12': Normal weapon damage + 2d6 Psychic
  Details:
  - Ranged Weapon Attack Roll
  - WIS Save (Spell save DC)
  - 'Range: Normal weapon range'
---

# Arcane Shot: Beguiling Arrow

**Arcane Shot: Beguiling Arrow** is a special arcane arrow attack available to [Arcane Archers](https://bg3.wiki/wiki/Arcane_Archer) which deals an extra 2d6 [Psychic](https://bg3.wiki/wiki/Psychic) damage and potentially charms the target.

## Description

Use Enchantment magic to deal an additional 2d6 [Psychic](https://bg3.wiki/wiki/Psychic) damage. Target must succeed a [Saving Throw](https://bg3.wiki/wiki/Saving_Throw) or become [Charmed](https://bg3.wiki/wiki/Charmed).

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

`Projectile_ArcaneShot_BeguilingArrow`

Spell flags

[HasHighGroundRangeExtension](https://bg3.wiki/wiki/HasHighGroundRangeExtension_(spell_flag)), [IsAttack](https://bg3.wiki/wiki/IsAttack_(spell_flag)), [IsHarmful](https://bg3.wiki/wiki/IsHarmful_(spell_flag)), [RangeIgnoreVerticalThreshold](https://bg3.wiki/wiki/RangeIgnoreVerticalThreshold_(spell_flag))

## Condition: Charmed

**[Charmed](https://bg3.wiki/wiki/Charmed)**

Duration: 2 turns

[WIS](https://bg3.wiki/wiki/Wisdom) [Save](https://bg3.wiki/wiki/Saving_throws) ([Spell save DC](https://bg3.wiki/wiki/Dice_rolls#Spell_save_DC))

- Cannot attack the spellcaster. The spellcaster has [Advantage](https://bg3.wiki/wiki/Advantage) on [Charisma](https://bg3.wiki/wiki/Charisma) [Checks](https://bg3.wiki/wiki/Ability_Check) in dialogue.

## How to learn

Classes:

- Class level 3: [Arcane Archer](https://bg3.wiki/wiki/Arcane_Archer)

## Bugs

- Due to an incorrectly used `DamageBonus` function, the bonus damage that Arcane Shots deliver on striking an enemy is not doubled on a [critical hit](https://bg3.wiki/wiki/Critical_hit).

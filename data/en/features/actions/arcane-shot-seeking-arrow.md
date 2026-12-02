---
id: arcane-shot-seeking-arrow
title_en: 'Arcane Shot: Seeking Arrow'
section: features/actions
source_url: https://bg3.wiki/wiki/Arcane_Shot:_Seeking_Arrow
source_revision: 416036
source_lastmod: '2026-11-28T13:28:46Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Weapon actions
- Dexterity saving throws
- Actions
- Sources of Force damage
- Bugs
- Patch 8 content
uids:
- Projectile_ArcaneShot_SeekingArrow
properties:
  Cost: Action + Arcane Arrow
  'Damage: 1~6': Normal weapon damage + 1d6 Force
  Details:
  - 'DEX Save (Spell save DC) (On Save: Target takes full damage but is not marked with Faerie Fire.)'
  - 'Range: Normal weapon range'
---

# Arcane Shot: Seeking Arrow

**Arcane Shot: Seeking Arrow** is a special arcane arrow attack available to [Arcane Archers](https://bg3.wiki/wiki/Arcane_Archer) which is guaranteed to hit and deals an extra 1d6 [Force](https://bg3.wiki/wiki/Force) damage and potentially marks the target with [Faerie Fire](https://bg3.wiki/wiki/Faerie_Fire_(condition)).

## Description

Use Divination magic to make your arrow seek a target. The arrow deals an additional 1d6 [Force](https://bg3.wiki/wiki/Force) damage and possibly applies [Faerie Fire](https://bg3.wiki/wiki/Faerie_Fire_(condition)).

This arrow always hits its target.

## Properties

- **Cost**: [Action](https://bg3.wiki/wiki/Resources#Action) + [Arcane Arrow](https://bg3.wiki/wiki/Arcane_Arrow)
- **Damage: 1~6**: Normal weapon damage+ 1d6 [Force](https://bg3.wiki/wiki/Force)
- **Details**
  - [DEX](https://bg3.wiki/wiki/Dexterity) [Save](https://bg3.wiki/wiki/Saving_throws) ([Spell save DC](https://bg3.wiki/wiki/Dice_rolls#Spell_save_DC)) (On Save: Target takes full damage but is not marked with [Faerie Fire](https://bg3.wiki/wiki/Faerie_Fire_(condition)).)
  - Range: Normal weapon range

## Technical details

UID

`Projectile_ArcaneShot_SeekingArrow`

Spell flags

[HasHighGroundRangeExtension](https://bg3.wiki/wiki/HasHighGroundRangeExtension_(spell_flag)), [IsAttack](https://bg3.wiki/wiki/IsAttack_(spell_flag)), [IsHarmful](https://bg3.wiki/wiki/IsHarmful_(spell_flag)), [RangeIgnoreVerticalThreshold](https://bg3.wiki/wiki/RangeIgnoreVerticalThreshold_(spell_flag))

## Condition: Faerie Fire

**[Faerie Fire](https://bg3.wiki/wiki/Faerie_Fire_(condition))**

Duration: 2 turns

[DEX](https://bg3.wiki/wiki/Dexterity) [Save](https://bg3.wiki/wiki/Saving_throws) ([Spell save DC](https://bg3.wiki/wiki/Dice_rolls#Spell_save_DC))

- Shedding dim light. Incoming attacks have [Advantage](https://bg3.wiki/wiki/Advantage). Cannot be [Invisible](https://bg3.wiki/wiki/Condition#Invisible).

## How to learn

Classes:

- Class level 3: [Arcane Archer](https://bg3.wiki/wiki/Arcane_Archer)

## Notes

- Like [Magic Missile](https://bg3.wiki/wiki/Magic_Missile), this arrow does not require a direct line of sight to the target. The arrow will curve around obstacles and walls to reach its target.
- This attack is one of the small handful of abilities without attack rolls that work with [Extra Attack](https://bg3.wiki/wiki/Extra_Attack).
- The hit chance shown in the preview when targeting an enemy is for the saving throw to apply [Faerie Fire](https://bg3.wiki/wiki/Faerie_Fire_(condition)).

## Bugs

- Since this attack does not involve an attack roll, it does not benefit from certain bonus damage sources which check the attack roll type despite listing the additional damage on the tooltip. These include:
  - [Arcane Synergy](https://bg3.wiki/wiki/Arcane_Synergy)
  - [Gloves of Archery](https://bg3.wiki/wiki/Gloves_of_Archery)
  - [Hunter's Mark](https://bg3.wiki/wiki/Hunter%27s_Mark)
  - [Sharpshooter: All In](https://bg3.wiki/wiki/Sharpshooter:_All_In)
  - [Titanstring Bow](https://bg3.wiki/wiki/Titanstring_Bow)

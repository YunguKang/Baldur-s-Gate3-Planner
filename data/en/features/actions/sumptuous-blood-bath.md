---
id: sumptuous-blood-bath
title_en: Sumptuous Blood Bath
section: features/actions
source_url: https://bg3.wiki/wiki/Sumptuous_Blood_Bath
source_revision: 316905
source_lastmod: '2026-11-28T13:27:35Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Damage Rider As Source
- Class actions
- Constitution saving throws
- Actions
- Sources of Slashing damage
- Bugs
- Slayer actions
uids:
- Target_BloodBath_Slayer
- Target_BloodBath_Slayer_10
properties:
  Cost: Action
  'Damage: 2~20': 2d10 Slashing
  'Healing: 2~12': 2d6 Healing (To self)
  Details:
  - 'CON Save (Spell save DC) (On Save: Targets still takes half damage.)'
  - 'Melee: 1.5 m (5 ft)'
---

# Sumptuous Blood Bath

**Sumptuous Blood Bath** is a special class action available only to the [Slayer](https://bg3.wiki/wiki/Slayer). It allows the Slayer to rip apart its target, causing the target to bleed and covering the Slayer in blood, healing the Slayer.

## Description

Slash open a foe's vital arteries. They start [Bleeding](https://bg3.wiki/wiki/Bleeding), and the ensuing gush continuously heals your wounds.

## Properties

- **Cost**: [Action](https://bg3.wiki/wiki/Resources#Action)
- **Damage: 2~20**: 2d10 [Slashing](https://bg3.wiki/wiki/Slashing)
- **Healing: 2~12**: 2d6 [Healing](https://bg3.wiki/wiki/Healing) (To self)
- **Details**
  - [CON](https://bg3.wiki/wiki/Constitution) [Save](https://bg3.wiki/wiki/Saving_throws) ([Spell save DC](https://bg3.wiki/wiki/Dice_rolls#Spell_save_DC)) (On Save: Targets still takes half damage.)
  - Melee: 1.5 m (5 ft)

## At higher levels

At Level 10, the damage is increased to 3d10 [Slashing](https://bg3.wiki/wiki/Slashing) and the healing is increased to 4d6 [Healing](https://bg3.wiki/wiki/Healing).

## Technical details

UIDs

`Target_BloodBath_Slayer`

Base version

`Target_BloodBath_Slayer_10`

Upgraded level 10 version

Spell flags

[IsHarmful](https://bg3.wiki/wiki/IsHarmful_(spell_flag)), [IsMelee](https://bg3.wiki/wiki/IsMelee_(spell_flag))

## Condition: Bleeding

**[Bleeding](https://bg3.wiki/wiki/Bleeding)**

Duration: 3 turns

[CON](https://bg3.wiki/wiki/Constitution) [Save](https://bg3.wiki/wiki/Saving_throws) ([Spell save DC](https://bg3.wiki/wiki/Dice_rolls#Spell_save_DC))

- Takes 2 [Slashing](https://bg3.wiki/wiki/Slashing)[DRS](https://bg3.wiki/wiki/Damage_rider_as_source) damage at the start of each turn and has [Disadvantage](https://bg3.wiki/wiki/Disadvantage) on [Constitution](https://bg3.wiki/wiki/Constitution) [Saving Throws](https://bg3.wiki/wiki/Saving_Throw).
- Removed by healing.

## Condition: Revitalising Gore

**[Revitalising Gore](https://bg3.wiki/wiki/Revitalising_Gore)**

Duration: 3 turns

[CON](https://bg3.wiki/wiki/Constitution) [Save](https://bg3.wiki/wiki/Saving_throws) ([Spell save DC](https://bg3.wiki/wiki/Dice_rolls#Spell_save_DC))

- Affected entity is drenched in its enemies' blood. It regains 2d6 [Hit Points](https://bg3.wiki/wiki/Hit_points) per turn.
- At level 10, the healing is increased to 4d6 [Hit Points](https://bg3.wiki/wiki/Hit_points) per turn.

## How to learn

Used by creatures: [Slayer](https://bg3.wiki/wiki/Slayer)

## Bugs

- The [spell save DC](https://bg3.wiki/wiki/Spell_save_DC) of the Slayer's actions uses the [spellcasting ability](https://bg3.wiki/wiki/Spells#Spellcasting_ability) of the last class you took a *first* level in, but with the Slayer's ability scores. This results in a very low DC due to the Slayer's low mental ability scores. In particular, Fighters, Rogues, Wizards, Clerics, Druids, Monks, and Rangers have a +0 spellcasting modifier from Intelligence or Wisdom in Slayer form, while Barbarians, Bards, Paladins, Sorcerers, and Warlocks have a -1 spellcasting modifier from Charisma while in Slayer form.

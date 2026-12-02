---
id: piercing-growl
title_en: Piercing Growl
section: features/actions
source_url: https://bg3.wiki/wiki/Piercing_Growl
source_revision: 430866
source_lastmod: '2026-11-28T13:27:35Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Damage Rider As Source
- Class actions
- Constitution saving throws
- Actions
- Sources of Piercing damage
- Bugs
- Slayer actions
uids:
- Zone_Slayer_DeathGrowl
properties:
  Cost: Action
  'Damage: 7~28': 3d8 + 4 Piercing
  Details:
  - 'CON Save (Spell save DC) (On Save: Targets still take half damage. [ See: Bugs ])'
  - 'AoE: 9 m (30 ft) Cone'
---

# Piercing Growl

**Piercing Growl** is a special class action available to the [Slayer](https://bg3.wiki/wiki/Slayer). The Slayer howls so fiercely that nearby foes are wounded.

## Description

Fierce howls rise from your guts and wound nearby foes, possibly inflicting [Bleeding](https://bg3.wiki/wiki/Bleeding) and [Fear](https://bg3.wiki/wiki/Fearful).

## Properties

- **Cost**: [Action](https://bg3.wiki/wiki/Resources#Action)
- **Damage: 7~28**: 3d8 + 4 [Piercing](https://bg3.wiki/wiki/Piercing)
- **Details**
  - [CON](https://bg3.wiki/wiki/Constitution) [Save](https://bg3.wiki/wiki/Saving_throws) ([Spell save DC](https://bg3.wiki/wiki/Dice_rolls#Spell_save_DC)) (On Save: Targets still take half damage.*[See: Bugs]*)
  - AoE: 9 m (30 ft) Cone

## Technical details

UID

`Zone_Slayer_DeathGrowl`

Spell flags

[IsHarmful](https://bg3.wiki/wiki/IsHarmful_(spell_flag)), Wildshape

## Condition: Bleeding

**[Bleeding](https://bg3.wiki/wiki/Bleeding)**

Duration: 2 turns

[CON](https://bg3.wiki/wiki/Constitution) [Save](https://bg3.wiki/wiki/Saving_throws) ([Spell save DC](https://bg3.wiki/wiki/Dice_rolls#Spell_save_DC))

- Takes 2 [Slashing](https://bg3.wiki/wiki/Slashing)[DRS](https://bg3.wiki/wiki/Damage_rider_as_source) damage at the start of each turn and has [Disadvantage](https://bg3.wiki/wiki/Disadvantage) on [Constitution](https://bg3.wiki/wiki/Constitution) [Saving Throws](https://bg3.wiki/wiki/Saving_Throw).
- Removed by healing.

## Condition: Fearful

**[Fearful](https://bg3.wiki/wiki/Fearful)**

Duration: 2 turns

[CON](https://bg3.wiki/wiki/Constitution) [Save](https://bg3.wiki/wiki/Saving_throws) ([Spell save DC](https://bg3.wiki/wiki/Dice_rolls#Spell_save_DC))

- Has [Disadvantage](https://bg3.wiki/wiki/Disadvantage) on [Ability Checks](https://bg3.wiki/wiki/Ability_Check) and [Attack Rolls](https://bg3.wiki/wiki/Attack_Roll).
- It must run from the source of its fear and cannot take any additional actions.
- Targets can make a [Saving Throw](https://bg3.wiki/wiki/Saving_Throw) to shake off this effect if they end their turn out of sight from their source of fear.

## How to learn

Granted by items:

- [Regarding the Slayer](https://bg3.wiki/wiki/Regarding_the_Slayer)

Used by creatures: [Slayer](https://bg3.wiki/wiki/Slayer)

## Bugs

- The [spell save DC](https://bg3.wiki/wiki/Spell_save_DC) of the Slayer's actions uses the [spellcasting ability](https://bg3.wiki/wiki/Spells#Spellcasting_ability) of the last class you took a *first* level in, but with the Slayer's ability scores. This results in a very low DC due to the Slayer's low mental ability scores. In particular, Fighters, Rogues, Wizards, Clerics, Druids, Monks, and Rangers have a +0 spellcasting modifier from Intelligence or Wisdom in Slayer form, while Barbarians, Bards, Paladins, Sorcerers, and Warlocks have a -1 spellcasting modifier from Charisma while in Slayer form.

- Targets actually take full damage on a saving throw.

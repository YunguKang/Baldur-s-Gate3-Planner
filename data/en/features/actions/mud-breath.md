---
id: mud-breath
title_en: Mud Breath
section: features/actions
source_url: https://bg3.wiki/wiki/Mud_Breath
source_revision: 387744
source_lastmod: '2026-11-28T13:26:51Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Class actions
- Dexterity saving throws
- Actions
uids:
- Zone_Mephit_MudBreath
properties:
  Cost: Action
  Details:
  - DEX Save (Spell save DC)
  - 'AoE: 5 m (17 ft) Cone'
  - 'Recharge: Per turn'
---

# Mud Breath

**Mud Breath** is a [Mud Mephit](https://bg3.wiki/wiki/Mud_Mephit) action. Mud Mephits use this ability to vomit mud at all enemies in a cone.

## Description

Belch viscid mud at a foe to [Restrain](https://bg3.wiki/wiki/Muddy) it.

## Properties

- **Cost**: [Action](https://bg3.wiki/wiki/Resources#Action)
- **Details**
  - [DEX](https://bg3.wiki/wiki/Dexterity) [Save](https://bg3.wiki/wiki/Saving_throws) ([Spell save DC](https://bg3.wiki/wiki/Dice_rolls#Spell_save_DC))
  - AoE: 5 m (17 ft) Cone
  - Recharge: Per turn

## Technical details

UID

`Zone_Mephit_MudBreath`

Spell flags

[CanAreaDamageEvade](https://bg3.wiki/wiki/CanAreaDamageEvade_(spell_flag)), [IsEnemySpell](https://bg3.wiki/wiki/IsEnemySpell_(spell_flag)), [IsHarmful](https://bg3.wiki/wiki/IsHarmful_(spell_flag))

## Condition: Muddy

**[Muddy](https://bg3.wiki/wiki/Muddy)**

Duration: 2 turns

[DEX](https://bg3.wiki/wiki/Dexterity) [Save](https://bg3.wiki/wiki/Saving_throws) ([Spell save DC](https://bg3.wiki/wiki/Dice_rolls#Spell_save_DC))

- Affect entity is covered in hardened mud and its [Movement Speed](https://bg3.wiki/wiki/Movement_Speed) is halved.
- [Attack Rolls](https://bg3.wiki/wiki/Attack_Rolls) against it have [Advantage](https://bg3.wiki/wiki/Advantage), while the entity's Attack Rolls and [Dexterity](https://bg3.wiki/wiki/Dexterity) [Saving Throws](https://bg3.wiki/wiki/Saving_Throw) have [Disadvantage](https://bg3.wiki/wiki/Disadvantage).
- [Immune](https://bg3.wiki/wiki/Immune) to [Burning](https://bg3.wiki/wiki/Burning) and [Wild Magic: Burning](https://bg3.wiki/wiki/Wild_Magic:_Burning_(condition)).
- [Resistant](https://bg3.wiki/wiki/Resistant) to [Fire](https://bg3.wiki/wiki/Fire) damage.

## How to learn

Used by creatures: [Mud Mephit](https://bg3.wiki/wiki/Mud_Mephit)

## Notes

- Despite **Mud Breath** saying it [Restrains](https://bg3.wiki/wiki/Restrained) targets, it actually applies [Muddy](https://bg3.wiki/wiki/Muddy).

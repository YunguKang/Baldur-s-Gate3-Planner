---
id: bloody-bonesaw
title_en: Bloody Bonesaw
section: features/actions
source_url: https://bg3.wiki/wiki/Bloody_Bonesaw
source_revision: 286472
source_lastmod: '2026-11-28T13:26:17Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Class actions
- Dexterity saving throws
- Actions
- Sources of Slashing damage
uids:
- Target_SurgeryAttack_Bonesaw_Surgeon
properties:
  Cost: Action
  'Damage: 8~64 + modifiers': 8d8 + Dexterity modifier Slashing
  Details:
  - 'DEX Save (DC 18) (On Save: Target still takes half damage.)'
  - 'Range: 2.5 m (8 ft)'
---

# Bloody Bonesaw

**Bloody Bonesaw** is one of [Malus Thorm](https://bg3.wiki/wiki/Malus_Thorm)'s class actions that allows him to hack at a target with a [Bonesaw](https://bg3.wiki/wiki/Bonesaw). He must have his [assistant](https://bg3.wiki/wiki/Sister_Hunna) hand him the tool first.

## Description

Hack at a target and possibly [Slow](https://bg3.wiki/wiki/Slowed) it.

## Properties

- **Cost**: [Action](https://bg3.wiki/wiki/Resources#Action)
- **Damage: 8~64 + modifiers**: 8d8 + [Dexterity modifier](https://bg3.wiki/wiki/Dexterity#Dexterity_modifier_chart) [Slashing](https://bg3.wiki/wiki/Slashing)
- **Details**
  - [DEX](https://bg3.wiki/wiki/Dexterity) [Save](https://bg3.wiki/wiki/Saving_throws) ([DC](https://bg3.wiki/wiki/DC) 18) (On Save: Target still takes half damage.)
  - Range: 2.5 m (8 ft)

## Technical details

UID

`Target_SurgeryAttack_Bonesaw_Surgeon`

Spell flags

[IsEnemySpell](https://bg3.wiki/wiki/IsEnemySpell_(spell_flag)), [IsHarmful](https://bg3.wiki/wiki/IsHarmful_(spell_flag)), [IsMelee](https://bg3.wiki/wiki/IsMelee_(spell_flag))

## Condition: Slowed

**[Slowed](https://bg3.wiki/wiki/Slowed)**

Duration: 2 turns

[DEX](https://bg3.wiki/wiki/Dexterity) [Save](https://bg3.wiki/wiki/Saving_throws) ([DC](https://bg3.wiki/wiki/DC) 18)

- Affected entity's [Movement Speed](https://bg3.wiki/wiki/Resources#Movement_speed) is halved, and its [Armour Class](https://bg3.wiki/wiki/Armour_Class) and [Dexterity](https://bg3.wiki/wiki/Dexterity) [Saving Throws](https://bg3.wiki/wiki/Saving_Throw) are reduced by 2.
- The entity can't take [Reactions](https://bg3.wiki/wiki/Resources#Reaction)*[[See Notes](https://bg3.wiki/wiki/Slowed#Notes)]* or make more than 1 attack per turn,*[[See: Bugs](https://bg3.wiki/wiki/Slowed#Bugs)]* and can only take either an [Action](https://bg3.wiki/wiki/Resources#Action) or a [Bonus Action](https://bg3.wiki/wiki/Resources#Bonus_Action).
- Spells cast might be delayed for 1 turn.*[[See: Bugs](https://bg3.wiki/wiki/Slowed#Bugs)]*

## How to learn

Granted by spells:

- [Hand Me My Saw](https://bg3.wiki/wiki/Hand_Me_My_Saw)

Used by creatures: [Malus Thorm](https://bg3.wiki/wiki/Malus_Thorm)

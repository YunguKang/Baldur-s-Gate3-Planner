---
id: lethal-leech
title_en: Lethal Leech
section: features/actions
source_url: https://bg3.wiki/wiki/Lethal_Leech
source_revision: 291508
source_lastmod: '2026-11-28T13:26:17Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Damage Rider As Source
- Class actions
- Dexterity saving throws
- Actions
- Sources of Piercing damage
uids:
- Target_SurgeryAttack_Leech_Surgeon
properties:
  Cost: Action
  'Damage: 8~64 + modifiers': 8d8 + Dexterity modifier Piercing
  Details:
  - 'DEX Save (DC 18) (On Save: Target still takes half damage.)'
  - 'Range: 2.5 m (8 ft)'
---

# Lethal Leech

**Lethal Leech** is one of [Malus Thorm](https://bg3.wiki/wiki/Malus_Thorm)'s class actions that allows him to draw blood from his target with his artificial leech, dealing piercing damage and potentially causing [Bleeding](https://bg3.wiki/wiki/Bleeding). Malus must have his [assistant](https://bg3.wiki/wiki/Sister_Geanne) hand him the tool first.

## Description

Suckle a foe with hundreds of piercing teeth, making them [Bleed](https://bg3.wiki/wiki/Bleeding).

## Properties

- **Cost**: [Action](https://bg3.wiki/wiki/Resources#Action)
- **Damage: 8~64 + modifiers**: 8d8 + [Dexterity modifier](https://bg3.wiki/wiki/Dexterity#Dexterity_modifier_chart) [Piercing](https://bg3.wiki/wiki/Piercing)
- **Details**
  - [DEX](https://bg3.wiki/wiki/Dexterity) [Save](https://bg3.wiki/wiki/Saving_throws) ([DC](https://bg3.wiki/wiki/DC) 18) (On Save: Target still takes half damage.)
  - Range: 2.5 m (8 ft)

## Technical details

UID

`Target_SurgeryAttack_Leech_Surgeon`

Spell flags

[IsEnemySpell](https://bg3.wiki/wiki/IsEnemySpell_(spell_flag)), [IsHarmful](https://bg3.wiki/wiki/IsHarmful_(spell_flag)), [IsMelee](https://bg3.wiki/wiki/IsMelee_(spell_flag))

## Condition: Bleeding

**[Bleeding](https://bg3.wiki/wiki/Bleeding)**

Duration: 2 turns

- Takes 2 [Slashing](https://bg3.wiki/wiki/Slashing)[DRS](https://bg3.wiki/wiki/Damage_rider_as_source) damage at the start of each turn and has [Disadvantage](https://bg3.wiki/wiki/Disadvantage) on [Constitution](https://bg3.wiki/wiki/Constitution) [Saving Throws](https://bg3.wiki/wiki/Saving_Throw).
- Removed by healing.

## How to learn

Granted by spells:

- [Hand Me My Leech](https://bg3.wiki/wiki/Hand_Me_My_Leech)

Used by creatures: [Malus Thorm](https://bg3.wiki/wiki/Malus_Thorm)

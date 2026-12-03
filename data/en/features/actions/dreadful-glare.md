---
id: dreadful-glare
title_en: Dreadful Glare
section: features/actions
source_url: https://bg3.wiki/wiki/Dreadful_Glare
source_revision: 441898
source_lastmod: '2026-11-28T13:26:58Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Class actions
- Wisdom saving throws
- Actions
uids:
- Target_DreadfulGlare_Mummy
- Target_DreadfulGlare_Mummy_CreateUndead
- Target_LOW_OskarsBeloved_Mummy_Glare
properties:
  Cost: Action
  Details:
  - WIS Save (DC 11)
  - 'Range: 18 m (60 ft)'
  - 'Recharge: Per turn'
---

# Dreadful Glare

**Dreadful Glare** is an action that possibly frighten a target.

## Description

Affix a target with your baleful gaze to [Frighten](../../conditions/frightened.md) it.

## Properties

- **Cost**: [Action](../../core-rules/resources.md)
- **Details**
  - [WIS](../../core-rules/abilities/wisdom.md) [Save](../../core-rules/saving-throws.md) ([DC](../../core-rules/dice-rolls.md) 11)
  - Range: 18 m (60 ft)
  - Recharge: Per turn

## Technical details

UIDs

`Target_DreadfulGlare_Mummy`

Version used by Ancient Servants

`Target_DreadfulGlare_Mummy_CreateUndead`

Version used by mummies raised with Create Undead

`Target_LOW_OskarsBeloved_Mummy_Glare`

Version used by Vengeful Souls

Spell flags

[IsEnemySpell](../../spells/technical/isenemyspell-spell-flag.md)

## Condition: Frightened

**[Frightened](../../conditions/frightened.md)**

Duration: 2 turns

[WIS](../../core-rules/abilities/wisdom.md) [Save](../../core-rules/saving-throws.md) ([DC](../../core-rules/dice-rolls.md) 11)

- Cannot move. Frightened entities also have [Disadvantage](../../core-rules/advantage.md) on [Ability Checks](../../core-rules/abilities.md) and [Attack Rolls](../../core-rules/attacks.md).

## How to learn

Used by creatures: [Ancient Servant](../../creatures/ancient-servant.md), [Mummy (Create Undead)](../../creatures/mummy-create-undead.md), [Mystic Carrion](../../creatures/mystic-carrion.md), and [Vengeful Soul](../../creatures/vengeful-soul.md)

## Notes

- The DC of this action is fixed to 11 except for the variant used by mummies animated with [Create Undead](../../spells/level-6/create-undead.md). In that case it uses [Spell save DC](../../core-rules/dice-rolls.md) with [Charisma](../../core-rules/abilities/charisma.md) as the casting ability. This results in a DC of 13 which can be further modified by [Elixir of Battlemage's Power](../../items/consumables/elixir-of-battlemages-power.md).

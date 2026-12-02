---
id: challenge-to-duel
title_en: Challenge to Duel
section: features/actions
source_url: https://bg3.wiki/wiki/Challenge_to_Duel
source_revision: 416976
source_lastmod: '2026-11-28T13:24:18Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Class actions
- Wisdom saving throws
- Actions which use weapon action DC
- Bonus actions
- Bugs
uids:
- Target_MAG_Legendary_CompelledDuel
properties:
  Cost: Bonus Action
  Details:
  - WIS Save (Weapon action DC)
  - 'Range: 9 m (30 ft)'
---

# Challenge to Duel

> See also: [Compelled Duel](https://bg3.wiki/wiki/Compelled_Duel)

**Challenge to Duel** is a unique spell-like action which can be cast when wielding [Duellist's Prerogative](https://bg3.wiki/wiki/Duellist%27s_Prerogative). It allows spellcasters to compel an enemy to only attack them.

## Description

Challenge an enemy to attack only you, inflicting [Bleeding](https://bg3.wiki/wiki/Bleeding) on the target.

## Properties

- **Cost**: [Bonus Action](https://bg3.wiki/wiki/Resources#Bonus_Action)
- **Details**
  - [WIS](https://bg3.wiki/wiki/Wisdom) [Save](https://bg3.wiki/wiki/Saving_throws) ([Weapon action DC](https://bg3.wiki/wiki/Dice_rolls#Weapon_action_DC))
  - Range: 9 m (30 ft)

## Technical details

UID

`Target_MAG_Legendary_CompelledDuel`

Spell flags

[HasVerbalComponent](https://bg3.wiki/wiki/HasVerbalComponent_(spell_flag)), [IsHarmful](https://bg3.wiki/wiki/IsHarmful_(spell_flag))

## Condition: Compelled to Duel

**[Compelled to Duel](https://bg3.wiki/wiki/Compelled_to_Duel)**

Duration: 3 turns

[WIS](https://bg3.wiki/wiki/Wisdom) [Save](https://bg3.wiki/wiki/Saving_throws) ([Weapon action DC](https://bg3.wiki/wiki/Dice_rolls#Weapon_action_DC))

- Has [Disadvantage](https://bg3.wiki/wiki/Disadvantage) on [Attack Rolls](https://bg3.wiki/wiki/Attack_Rolls) against anyone but the caster. Might start [Bleeding](https://bg3.wiki/wiki/Bleeding) if struck by the Dueller.

## How to learn

Granted by items:

- [Duellist's Prerogative](https://bg3.wiki/wiki/Duellist%27s_Prerogative)

## Notes

- This action itself does not inflict [Bleeding](https://bg3.wiki/wiki/Bleeding). Instead, every time a target creature with [Compelled to Duel](https://bg3.wiki/wiki/Compelled_to_Duel) is hit with the [Duellist's Prerogative](https://bg3.wiki/wiki/Duellist%27s_Prerogative), the passive Elegant Duellist triggers a [DC](https://bg3.wiki/wiki/Dice_rolls#Save_DCs) 15 [Constitution](https://bg3.wiki/wiki/Constitution) [Saving Throw](https://bg3.wiki/wiki/Saving_Throw) to start bleeding. This saving throw roll is not shown in the combat log.

## Bugs

- Despite being listed as a level 1 [Enchantment](https://bg3.wiki/wiki/Enchantment_(school)) spell (inherited from parent spell [Compelled Duel](https://bg3.wiki/wiki/Compelled_Duel)), this action is not technically a spell (the `IsSpell` flag and [concentration](https://bg3.wiki/wiki/Concentration) requirement from Compelled Duel has been removed). Thus, it does not interact with any spell-specific effects such as [Vivacious Cloak](https://bg3.wiki/wiki/Vivacious_Cloak) or [Split Enchantment](https://bg3.wiki/wiki/Split_Enchantment).
  - It also uses [weapon action DC](https://bg3.wiki/wiki/Dice_rolls#Weapon_save_DC) instead of spellcasting DC and hence benefits from [Heightened Manoeuvre](https://bg3.wiki/wiki/Heightened_Manoeuvre).

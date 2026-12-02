---
id: divine-smite-on-critical-hit
title_en: Divine Smite on Critical Hit
section: features/actions
source_url: https://bg3.wiki/wiki/Divine_Smite_on_Critical_Hit
source_revision: 417818
source_lastmod: '2026-11-24T05:42:48Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Reactions
uids:
- Interrupt_Smite_Divine_Critical
- Interrupt_Smite_Divine_Critical_2
- Interrupt_Smite_Divine_Critical_3
- Interrupt_Smite_Divine_Critical_4
- Interrupt_Smite_Divine_Critical_5
- Interrupt_Smite_Divine_Critical_6
- DivineSmite
properties:
  Cost: Level 1 Spell Slot
  'Damage: 6~48': 4d8 Radiant + 2d8 Radiant (If the target is undead or a fiend)
---

# Divine Smite on Critical Hit

> This article is about the reaction to trigger Divine Smite post-critical hit. For the reaction for non-critical hits, see [Divine Smite (reaction)](https://bg3.wiki/wiki/Divine_Smite_(reaction)).

**Divine Smite on Critical Hit** is a [Paladin](https://bg3.wiki/wiki/Paladin) [Reaction](https://bg3.wiki/wiki/Resources#Reaction) option. It prompts the character to expend a spell slot for [Divine Smite](https://bg3.wiki/wiki/Divine_Smite) upon landing a [critical hit](https://bg3.wiki/wiki/Critical_Hit) with a [melee weapon attack](https://bg3.wiki/wiki/Melee_Attack). It can trigger on multiple attacks within a single turn, such as when using [Extra Attack](https://bg3.wiki/wiki/Extra_Attack) or dual-wielding.

## Description

Your weapon deals an additional 4d8 [Radiant](https://bg3.wiki/wiki/Radiant) damage, increased by 2d8 [Radiant](https://bg3.wiki/wiki/Radiant) damage when attacking [Fiends](https://bg3.wiki/wiki/Fiends) or [Undead](https://bg3.wiki/wiki/Undead).

This reaction only triggers when you land a [Critical Hit](https://bg3.wiki/wiki/Critical_Hit).

## Properties

- **Cost**: [Level 1 Spell Slot](https://bg3.wiki/wiki/Spells#Spell_slots)
- **Damage: 6~48**: 4d8 [Radiant](https://bg3.wiki/wiki/Radiant)+ 2d8 [Radiant](https://bg3.wiki/wiki/Radiant) (If the target is undead or a fiend)

## At higher levels

- When Divine Smite is cast at 2nd level or higher, damage increases by 2d8 [Radiant](https://bg3.wiki/wiki/Radiant) for each [spell slot level](https://bg3.wiki/wiki/Spells#Spell_level) above 1st. This damage is capped to 10d8, so using a spell slot above 4th spell level adds no further damage.

## Technical details

UIDs

`Interrupt_Smite_Divine_Critical`

`Interrupt_Smite_Divine_Critical_2`

`Interrupt_Smite_Divine_Critical_3`

`Interrupt_Smite_Divine_Critical_4`

`Interrupt_Smite_Divine_Critical_5`

`Interrupt_Smite_Divine_Critical_6`

Interrupt Contexts

`OnCastHit`

Enable Contexts

`OnStatusApplied`, `OnStatusRemoved`

Stack

`DivineSmite`

## How to learn

Other ways to learn:

- Gained by learning [Divine Smite](https://bg3.wiki/wiki/Divine_Smite).

## Notes

- See [Divine Smite (reaction)](https://bg3.wiki/wiki/Divine_Smite_(reaction)) for more information and [Smite](https://bg3.wiki/wiki/Smite) for additional details that apply to all variants of Smite.
- By default, Divine Smite on Critical Hit is set to auto-confirm and the Divine Smite is disabled.

## Bugs

- The reaction uses the normal Divine Smite icon instead of a critical version explicitly made for it.
- The description does not show the double damage dice due to the critical hit. The numbers have been adjusted here.

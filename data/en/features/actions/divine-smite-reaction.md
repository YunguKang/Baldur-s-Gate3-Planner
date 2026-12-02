---
id: divine-smite-reaction
title_en: Divine Smite (reaction)
section: features/actions
source_url: https://bg3.wiki/wiki/Divine_Smite_(reaction)
source_revision: 417817
source_lastmod: '2026-11-24T05:43:04Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Reactions
uids:
- Interrupt_Smite_Divine
- Interrupt_Smite_Divine_2
- Interrupt_Smite_Divine_3
- Interrupt_Smite_Divine_4
- Interrupt_Smite_Divine_5
- Interrupt_Smite_Divine_6
- DivineSmite
properties:
  Cost: Level 1 Spell Slot
  'Damage: 3~24': 2d8 Radiant + 1d8 Radiant (If the target is undead or a fiend)
---

# Divine Smite (reaction)

> This article is about the reaction to trigger Divine Smite post-hit. For the action to use Divine Smite directly, see [Divine Smite](https://bg3.wiki/wiki/Divine_Smite). For the critical-hit only version, see [Divine Smite on Critical Hit](https://bg3.wiki/wiki/Divine_Smite_on_Critical_Hit).

**Divine Smite** is a [Paladin](https://bg3.wiki/wiki/Paladin) [Reaction](https://bg3.wiki/wiki/Resources#Reaction) option for [Divine Smite](https://bg3.wiki/wiki/Divine_Smite). It prompts the character to expend a spell slot for Divine Smite upon landing a [melee weapon attack](https://bg3.wiki/wiki/Melee_Attack). It can trigger on multiple attacks within a single turn, such as when using [Extra Attack](https://bg3.wiki/wiki/Extra_Attack) or dual-wielding.

## Description

Your weapon deals an additional 2d8 [Radiant](https://bg3.wiki/wiki/Radiant) damage, increased by 1d8 [Radiant](https://bg3.wiki/wiki/Radiant) damage when attacking [Fiends](https://bg3.wiki/wiki/Fiends) or [Undead](https://bg3.wiki/wiki/Undead).

This reaction won't trigger on a [Critical Hit](https://bg3.wiki/wiki/Critical_Hit).

## Properties

- **Cost**: [Level 1 Spell Slot](https://bg3.wiki/wiki/Spells#Spell_slots)
- **Damage: 3~24**: 2d8 [Radiant](https://bg3.wiki/wiki/Radiant)+ 1d8 [Radiant](https://bg3.wiki/wiki/Radiant) (If the target is undead or a fiend)

## At higher levels

- When Divine Smite is cast at 2nd level or higher, damage increases by 1d8 [Radiant](https://bg3.wiki/wiki/Radiant) for each [spell slot level](https://bg3.wiki/wiki/Spells#Spell_level) above 1st. This damage is capped to 5d8, so using a spell slot above 4th spell level adds no further damage.

## Technical details

UIDs

`Interrupt_Smite_Divine`

`Interrupt_Smite_Divine_2`

`Interrupt_Smite_Divine_3`

`Interrupt_Smite_Divine_4`

`Interrupt_Smite_Divine_5`

`Interrupt_Smite_Divine_6`

Interrupt Contexts

`OnCastHit`

Enable Contexts

`OnStatusApplied`, `OnStatusRemoved`

Stack

`DivineSmite`

## How to learn

Other ways to learn:

- Gained after learning [Divine Smite](https://bg3.wiki/wiki/Divine_Smite).

## Notes

- This does *not* cost a [Reaction](https://bg3.wiki/wiki/Resources#Reaction) point.
- This reaction can be triggered on any melee weapon attack that is not a [Divine Smite](https://bg3.wiki/wiki/Divine_Smite). This allows for smiting on offhand attacks, [weapon actions](https://bg3.wiki/wiki/Weapon_actions) like [Cleave](https://bg3.wiki/wiki/Cleave), or special attacks like [Great Weapon Master: Bonus Attack](https://bg3.wiki/wiki/Great_Weapon_Master:_Bonus_Attack). It can even trigger when using a Smite spell like [Thunderous Smite](https://bg3.wiki/wiki/Thunderous_Smite). Using Divine Smite directly through the action is equivalent to triggering the reaction on a basic attack.
- The reaction is split into one reaction for normal hits called **Divine Smite** and one for critical hits called **Divine Smite: Critical Hit** per spell slot level.
  - This means that with level 2 spell slots, you will have four reactions, two for each level.
  - By default the Divine Smite: Critical Hit reaction is set to auto-confirm and the Divine Smite is disabled.
  - In-game Divine Smite is listed under Class Actions in your spellbook.
- Divine Smite as a reaction cannot be triggered when attacking from invisibility.
- See [Smite](https://bg3.wiki/wiki/Smite) for additional details that apply to all variants of Smite.

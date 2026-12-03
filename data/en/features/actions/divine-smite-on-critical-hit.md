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

> This article is about the reaction to trigger Divine Smite post-critical hit. For the reaction for non-critical hits, see [Divine Smite (reaction)](divine-smite-reaction.md).

**Divine Smite on Critical Hit** is a [Paladin](../../classes/paladin.md) [Reaction](../../core-rules/resources.md) option. It prompts the character to expend a spell slot for [Divine Smite](divine-smite.md) upon landing a [critical hit](../../core-rules/critical-hit.md) with a [melee weapon attack](https://bg3.wiki/wiki/Melee_Attack). It can trigger on multiple attacks within a single turn, such as when using [Extra Attack](../passive/extra-attack.md) or dual-wielding.

## Description

Your weapon deals an additional 4d8 [Radiant](../../core-rules/damage-types/radiant.md) damage, increased by 2d8 [Radiant](../../core-rules/damage-types/radiant.md) damage when attacking [Fiends](../../races/fiend.md) or [Undead](../../races/undead.md).

This reaction only triggers when you land a [Critical Hit](../../core-rules/critical-hit.md).

## Properties

- **Cost**: [Level 1 Spell Slot](../../spells/spells.md)
- **Damage: 6~48**: 4d8 [Radiant](../../core-rules/damage-types/radiant.md)+ 2d8 [Radiant](../../core-rules/damage-types/radiant.md) (If the target is undead or a fiend)

## At higher levels

- When Divine Smite is cast at 2nd level or higher, damage increases by 2d8 [Radiant](../../core-rules/damage-types/radiant.md) for each [spell slot level](../../spells/spells.md) above 1st. This damage is capped to 10d8, so using a spell slot above 4th spell level adds no further damage.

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

- Gained by learning [Divine Smite](divine-smite.md).

## Notes

- See [Divine Smite (reaction)](divine-smite-reaction.md) for more information and [Smite](../../spells/other/smite.md) for additional details that apply to all variants of Smite.
- By default, Divine Smite on Critical Hit is set to auto-confirm and the Divine Smite is disabled.

## Bugs

- The reaction uses the normal Divine Smite icon instead of a critical version explicitly made for it.
- The description does not show the double damage dice due to the critical hit. The numbers have been adjusted here.

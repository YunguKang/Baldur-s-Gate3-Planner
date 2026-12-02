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

> See also: [Compelled Duel](../../spells/level-1/compelled-duel.md)

**Challenge to Duel** is a unique spell-like action which can be cast when wielding [Duellist's Prerogative](../../equipment/weapons/duellists-prerogative.md). It allows spellcasters to compel an enemy to only attack them.

## Description

Challenge an enemy to attack only you, inflicting [Bleeding](../../conditions/bleeding.md) on the target.

## Properties

- **Cost**: [Bonus Action](../../core-rules/resources.md)
- **Details**
  - [WIS](../../core-rules/abilities/wisdom.md) [Save](../../core-rules/saving-throws.md) ([Weapon action DC](../../core-rules/dice-rolls.md))
  - Range: 9 m (30 ft)

## Technical details

UID

`Target_MAG_Legendary_CompelledDuel`

Spell flags

[HasVerbalComponent](https://bg3.wiki/wiki/HasVerbalComponent_(spell_flag)), [IsHarmful](https://bg3.wiki/wiki/IsHarmful_(spell_flag))

## Condition: Compelled to Duel

**[Compelled to Duel](https://bg3.wiki/wiki/Compelled_to_Duel)**

Duration: 3 turns

[WIS](../../core-rules/abilities/wisdom.md) [Save](../../core-rules/saving-throws.md) ([Weapon action DC](../../core-rules/dice-rolls.md))

- Has [Disadvantage](../../core-rules/advantage.md) on [Attack Rolls](../../core-rules/attacks.md) against anyone but the caster. Might start [Bleeding](../../conditions/bleeding.md) if struck by the Dueller.

## How to learn

Granted by items:

- [Duellist's Prerogative](../../equipment/weapons/duellists-prerogative.md)

## Notes

- This action itself does not inflict [Bleeding](../../conditions/bleeding.md). Instead, every time a target creature with [Compelled to Duel](https://bg3.wiki/wiki/Compelled_to_Duel) is hit with the [Duellist's Prerogative](../../equipment/weapons/duellists-prerogative.md), the passive Elegant Duellist triggers a [DC](../../core-rules/dice-rolls.md) 15 [Constitution](../../core-rules/abilities/constitution.md) [Saving Throw](../../core-rules/saving-throws.md) to start bleeding. This saving throw roll is not shown in the combat log.

## Bugs

- Despite being listed as a level 1 [Enchantment](../../lists/enchantment-school.md) spell (inherited from parent spell [Compelled Duel](../../spells/level-1/compelled-duel.md)), this action is not technically a spell (the `IsSpell` flag and [concentration](../../core-rules/concentration.md) requirement from Compelled Duel has been removed). Thus, it does not interact with any spell-specific effects such as [Vivacious Cloak](../../equipment/cloaks/vivacious-cloak.md) or [Split Enchantment](../passive/split-enchantment.md).
  - It also uses [weapon action DC](../../core-rules/dice-rolls.md) instead of spellcasting DC and hence benefits from [Heightened Manoeuvre](https://bg3.wiki/wiki/Heightened_Manoeuvre).

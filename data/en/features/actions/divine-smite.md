---
id: divine-smite
title_en: Divine Smite
section: features/actions
source_url: https://bg3.wiki/wiki/Divine_Smite
source_revision: 426307
source_lastmod: '2026-11-28T13:23:36Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Damage Rider As Source
- Class actions
- Melee weapon attacks
- Actions
- Sources of Radiant damage
- Bugs
uids:
- Target_Smite_Divine
- Target_Smite_Divine_2
- Target_Smite_Divine_3
- Target_Smite_Divine_4
- Target_Smite_Divine_5
- Target_Smite_Divine_6
- Interrupt_Smite_Divine
- Interrupt_Smite_Divine_Critical
properties:
  Cost: Action
  Cost on hit: Level 1 Spell Slot
  'Damage: 3~24': Normal weapon damage + 2d8 Radiant + 1d8 Radiant (If the target is undead or a fiend)
  Details:
  - Melee Weapon Attack Roll
  - 'Range: Normal weapon range'
---

# Divine Smite

> This article is about the action to perform a Divine Smite. For the reaction to apply a Divine Smite after making an attack, see [Divine Smite (reaction)](divine-smite-reaction.md). For general information about smites, see [Smite](../../spells/other/smite.md).

Divine Smite is a spell-like ability that allows a [Paladin](../../classes/paladin.md) to expend a [spell slot](../../spells/spells.md) to deal additional [Radiant](../../core-rules/damage-types/radiant.md) damage with a melee weapon attack.

## Description

Your weapon deals an additional 2d8 [Radiant](../../core-rules/damage-types/radiant.md)[DRS](../../core-rules/damage-mechanics.md) damage, increased by 1d8 [Radiant](../../core-rules/damage-types/radiant.md) damage when attacking [Fiends](../../races/fiend.md) or [Undead](../../races/undead.md).

## Properties

- **Cost**: [Action](../../core-rules/resources.md)
- **Cost on hit**: [Level 1 Spell Slot](../../spells/spells.md)
- **Damage: 3~24**: Normal weapon damage+ 2d8 [Radiant](../../core-rules/damage-types/radiant.md)+ 1d8 [Radiant](../../core-rules/damage-types/radiant.md) (If the target is undead or a fiend)
- **Details**
  - Melee Weapon [Attack Roll](../../core-rules/attacks.md)
  - Range: Normal weapon range

## At higher levels

- When Divine Smite is cast at 2nd level or higher, damage increases by 1d8 [Radiant](../../core-rules/damage-types/radiant.md) for each [spell slot level](../../spells/spells.md) above 1st. This damage is capped to 5d8, so using a spell slot above 4th spell level adds no further damage.

## Technical details

UIDs

`Target_Smite_Divine`

Base spell

`Target_Smite_Divine_2`

Upcasted to level 2 dealing 3d8

`Target_Smite_Divine_3`

Upcasted to level 3 dealing 4d8

`Target_Smite_Divine_4`

Upcasted to level 4 dealing 5d8

`Target_Smite_Divine_5`

Upcasted to level 5 still dealing 5d8

`Target_Smite_Divine_6`

Upcasted to level 6 still dealing 5d8

Spell flags

[IsHarmful](https://bg3.wiki/wiki/IsHarmful_(spell_flag)), [IsMelee](https://bg3.wiki/wiki/IsMelee_(spell_flag))

## Reaction: Divine Smite (reaction)

[Divine Smite](divine-smite-reaction.md) (Level 1 Spell Slot)

Your weapon deals an additional 2d8 [Radiant](../../core-rules/damage-types/radiant.md) damage, increased by 1d8 [Radiant](../../core-rules/damage-types/radiant.md) damage when attacking [Fiends](../../races/fiend.md) or [Undead](../../races/undead.md).

This reaction won't trigger on a [Critical Hit](../../core-rules/critical-hit.md).

- UID `Interrupt_Smite_Divine`

## Reaction: Divine Smite on Critical Hit

[Divine Smite on Critical Hit](https://bg3.wiki/wiki/Divine_Smite_on_Critical_Hit) (Level 1 Spell Slot)

Your weapon deals an additional 4d8 [Radiant](../../core-rules/damage-types/radiant.md) damage, increased by 2d8 [Radiant](../../core-rules/damage-types/radiant.md) damage when attacking [Fiends](../../races/fiend.md) or [Undead](../../races/undead.md).

This reaction only triggers when you land a [Critical Hit](../../core-rules/critical-hit.md).

- UID `Interrupt_Smite_Divine_Critical`

## How to learn

Classes:

- Class level 2: [Paladin](../../classes/paladin.md)

## Notes

- See [Smite](../../spells/other/smite.md) for additional details that apply to all variants of Smite.

## Bugs

- The [Level 1 Spell Slot](../../spells/spells.md) version of this action changes attack animations in Honour mode due to an override in the code.
- The [Level 3 Spell Slot](../../spells/spells.md) version of this action incorrectly plays two sound effects at the same time, one of which is subclass-specific to the paladin.
- The [Level 4 Spell Slot](../../spells/spells.md), [Level 5 Spell Slot](../../spells/spells.md), and [Level 6 Spell Slot](../../spells/spells.md) versions of this action do not lose DRS in Honour mode when used as an attack, while the equivalent [reaction](divine-smite-reaction.md) versions do.

---
id: brace-ranged
title_en: Brace (Ranged)
section: features/actions
source_url: https://bg3.wiki/wiki/Brace_(Ranged)
source_revision: 446316
source_lastmod: '2026-11-28T13:23:43Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Weapon actions
- Movement-expending actions
- Bugs
uids:
- Shout_SteadyRanged
- Shout_SteadyRangedCrossbow
properties:
  Cost: 6 m (20 ft) Movement Speed
  Details:
  - 'Recharge: Short rest'
  - Must be proficient with weapon
  - 'Duration: 1 turn'
---

# Brace (Ranged)

> See also: [Brace (Melee)](brace-melee.md)

**Brace (Ranged)** is a [weapon action](https://bg3.wiki/wiki/Weapon_action) available to characters [proficient](../../core-rules/proficiency.md) in and wielding a [heavy crossbow](../../equipment/other/heavy-crossbows.md) or [longbow](../../equipment/other/longbows.md) in their main hand.

## Description

Spend 6 m (20 ft) of your [movement](../../core-rules/resources.md). For the rest of your turn, roll ranged damage twice and use the highest result.

## Properties

- **Cost**: 6 m (20 ft) [Movement Speed](../../core-rules/resources.md)
- **Details**
  - Recharge: [Short rest](../../core-rules/resting.md)
  - Must be [proficient](../../core-rules/proficiency.md) with weapon
  - Duration: 1 turn

## Technical details

UIDs

`Shout_SteadyRanged`

Longbow version

`Shout_SteadyRangedCrossbow`

Crossbow version

Spell flags

IsDefaultWeaponAction

## Condition: Braced

**[Braced](https://bg3.wiki/wiki/Braced)**

Duration: 1 turn

- On damage rolls, roll twice and use the higher result.

## How to learn

Granted by wielding the following weapon types with [proficiency](../../core-rules/proficiency.md):

- [Heavy Crossbows](../../equipment/other/heavy-crossbows.md)
- [Longbows](../../equipment/other/longbows.md)

## Notes

- Brace breaks [Hiding](../../conditions/hiding.md) and [Invisible](../../conditions/invisible.md).

## Bugs

- The Brace weapon action for heavy crossbows is separate from the one for longbows, so a character can use Brace twice per short rest by swapping between a heavy crossbow and a longbow.
- The longbow variant rerolls damage dice that roll less than 8. This means that if a character swaps the longbow for a heavy crossbow right after using Brace, or has a damage rider such as [Vampire Ascendant](../passive/vampire-ascendant.md), rolls of 8 and 9 on those larger dice are not rerolled.

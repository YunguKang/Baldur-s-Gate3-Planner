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

> See also: [Brace (Melee)](https://bg3.wiki/wiki/Brace_(Melee))

**Brace (Ranged)** is a [weapon action](https://bg3.wiki/wiki/Weapon_action) available to characters [proficient](https://bg3.wiki/wiki/Proficient) in and wielding a [heavy crossbow](https://bg3.wiki/wiki/Heavy_Crossbows) or [longbow](https://bg3.wiki/wiki/Longbows) in their main hand.

## Description

Spend 6 m (20 ft) of your [movement](https://bg3.wiki/wiki/Movement_Speed). For the rest of your turn, roll ranged damage twice and use the highest result.

## Properties

- **Cost**: 6 m (20 ft) [Movement Speed](https://bg3.wiki/wiki/Resources#Movement_speed)
- **Details**
  - Recharge: [Short rest](https://bg3.wiki/wiki/Short_rest)
  - Must be [proficient](https://bg3.wiki/wiki/Proficient) with weapon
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

Granted by wielding the following weapon types with [proficiency](https://bg3.wiki/wiki/Proficiency):

- [Heavy Crossbows](https://bg3.wiki/wiki/Heavy_Crossbows)
- [Longbows](https://bg3.wiki/wiki/Longbows)

## Notes

- Brace breaks [Hiding](https://bg3.wiki/wiki/Hiding) and [Invisible](https://bg3.wiki/wiki/Invisible).

## Bugs

- The Brace weapon action for heavy crossbows is separate from the one for longbows, so a character can use Brace twice per short rest by swapping between a heavy crossbow and a longbow.
- The longbow variant rerolls damage dice that roll less than 8. This means that if a character swaps the longbow for a heavy crossbow right after using Brace, or has a damage rider such as [Vampire Ascendant](https://bg3.wiki/wiki/Vampire_Ascendant), rolls of 8 and 9 on those larger dice are not rerolled.

---
id: martial-arts-bonus-unarmed-strike
title_en: 'Martial Arts: Bonus Unarmed Strike'
section: features/passive
source_url: https://bg3.wiki/wiki/Martial_Arts:_Bonus_Unarmed_Strike
source_revision: 432833
source_lastmod: '2026-11-28T13:22:29Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Bugs
- Class features
- Passive features
uids:
- MartialArts_BonusUnarmedStrike
---

# Martial Arts: Bonus Unarmed Strike

**Martial Arts: Bonus Unarmed Strike** is a [Monk](../../classes/monk.md) passive feature that grants a single follow-up [Unarmed Strike (Monk)](https://bg3.wiki/wiki/Unarmed_Strike_(Monk)) using a [Bonus Action](../../core-rules/resources.md). The initial attack must be unarmed or use a melee [Monk weapon](https://bg3.wiki/wiki/Monk_weapon).

## Description

After making an attack with a melee [Monk weapon](https://bg3.wiki/wiki/Monk_weapon) or while unarmed, you can make another unarmed attack as a bonus action.

## Technical details

UID

`MartialArts_BonusUnarmedStrike`

Property flags: Highlighted

Stats functor context: `OnAttack`, `OnCast`

## Condition: Martial Arts: Unarmed Strike

**[Martial Arts: Unarmed Strike](https://bg3.wiki/wiki/Martial_Arts:_Unarmed_Strike)**

Duration: 1 turn

- You can make an unarmed attack as a [Bonus Action](../../core-rules/resources.md) this turn.

## How to learn

Classes:

- Class level 1: [Monk](../../classes/monk.md)

Used by creatures:

- [G'imre](https://bg3.wiki/wiki/G'imre), [Ghik'lir](https://bg3.wiki/wiki/Ghik'lir), [Hr'ack'la](https://bg3.wiki/wiki/Hr'ack'la), [Jyd'i'](https://bg3.wiki/wiki/Jyd'i'), [K'i'lar](https://bg3.wiki/wiki/K'i'lar), [Lir'i'c](https://bg3.wiki/wiki/Lir'i'c), [Lord Amber's Bodyguard](https://bg3.wiki/wiki/Lord_Amber's_Bodyguard), [Luke](https://bg3.wiki/wiki/Luke), [M'i'hayk](https://bg3.wiki/wiki/M'i'hayk), [Mask of Terror (The Blushing Mermaid)](https://bg3.wiki/wiki/Mask_of_Terror_(The_Blushing_Mermaid)), [Mir'ic](https://bg3.wiki/wiki/Mir'ic), [Nyk](https://bg3.wiki/wiki/Nyk), [Orpheus](https://bg3.wiki/wiki/Orpheus), [Phase](https://bg3.wiki/wiki/Phase), [Sh'ari](https://bg3.wiki/wiki/Sh'ari), [Sina'zith](https://bg3.wiki/wiki/Sina'zith), [Verik](https://bg3.wiki/wiki/Verik), [Way of the Profane Ki](https://bg3.wiki/wiki/Way_of_the_Profane_Ki), [Zelrin](https://bg3.wiki/wiki/Zelrin)

## Notes

- This feature only triggers on melee attacks, and will not trigger on itself.
  - If the user has multiple bonus actions, such as from [Wholeness of Body](https://bg3.wiki/wiki/Wholeness_of_Body) and [Fast Hands](https://bg3.wiki/wiki/Fast_Hands), the first use of **Bonus Unarmed Strike** makes it unavailable to be used again immediately for the second bonus action. To avoid this, the user must perform another monk weapon attack or Unarmed Strike (e.g. level 5 monk with [Extra Attack](https://bg3.wiki/wiki/Extra_Attack)) before using the second bonus action.
- All of the [Way of the Four Elements](https://bg3.wiki/wiki/Way_of_the_Four_Elements) abilities also grant this bonus action attack, even the ones that are not attacks.

## Bugs

- If a character makes an attack that either starts a combat or makes the character [join the first round of an in-progress combat](../../core-rules/initiative.md), and the attack triggers the [Martial Arts: Unarmed Strike](https://bg3.wiki/wiki/Martial_Arts:_Unarmed_Strike) condition, then that condition is removed as soon as the character's turn starts. This effectively means such attacks do not grant Martial Arts: Unarmed Strike.

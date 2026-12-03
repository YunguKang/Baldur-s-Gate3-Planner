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

**Martial Arts: Bonus Unarmed Strike** is a [Monk](../../classes/monk.md) passive feature that grants a single follow-up [Unarmed Strike (Monk)](../actions/unarmed-strike-monk.md) using a [Bonus Action](../../core-rules/resources.md). The initial attack must be unarmed or use a melee [Monk weapon](../../classes/monk.md).

## Description

After making an attack with a melee [Monk weapon](../../classes/monk.md) or while unarmed, you can make another unarmed attack as a bonus action.

## Technical details

UID

`MartialArts_BonusUnarmedStrike`

Property flags: Highlighted

Stats functor context: `OnAttack`, `OnCast`

## Condition: Martial Arts: Unarmed Strike

**[Martial Arts: Unarmed Strike](../../conditions/martial-arts-unarmed-strike.md)**

Duration: 1 turn

- You can make an unarmed attack as a [Bonus Action](../../core-rules/resources.md) this turn.

## How to learn

Classes:

- Class level 1: [Monk](../../classes/monk.md)

Used by creatures:

- [G'imre](../../creatures/gimre.md), [Ghik'lir](../../creatures/ghiklir.md), [Hr'ack'la](../../creatures/hrackla.md), [Jyd'i'](../../creatures/jydi.md), [K'i'lar](../../creatures/kilar.md), [Lir'i'c](../../creatures/liric.md), [Lord Amber's Bodyguard](../../creatures/lord-ambers-bodyguard.md), [Luke](../../creatures/luke.md), [M'i'hayk](../../creatures/mihayk.md), [Mask of Terror (The Blushing Mermaid)](../../creatures/mask-of-terror-the-blushing-mermaid.md), [Mir'ic](../../creatures/miric.md), [Nyk](../../creatures/nyk.md), [Orpheus](../../creatures/orpheus.md), [Phase](../../creatures/phase.md), [Sh'ari](../../creatures/shari.md), [Sina'zith](../../creatures/sinazith.md), [Verik](../../creatures/verik.md), [Way of the Profane Ki](../../creatures/way-of-the-profane-ki.md), [Zelrin](../../creatures/zelrin.md)

## Notes

- This feature only triggers on melee attacks, and will not trigger on itself.
  - If the user has multiple bonus actions, such as from [Wholeness of Body](../actions/wholeness-of-body.md) and [Fast Hands](fast-hands.md), the first use of **Bonus Unarmed Strike** makes it unavailable to be used again immediately for the second bonus action. To avoid this, the user must perform another monk weapon attack or Unarmed Strike (e.g. level 5 monk with [Extra Attack](extra-attack.md)) before using the second bonus action.
- All of the [Way of the Four Elements](../../classes/subclasses/way-of-the-four-elements.md) abilities also grant this bonus action attack, even the ones that are not attacks.

## Bugs

- If a character makes an attack that either starts a combat or makes the character [join the first round of an in-progress combat](../../core-rules/initiative.md), and the attack triggers the [Martial Arts: Unarmed Strike](../../conditions/martial-arts-unarmed-strike.md) condition, then that condition is removed as soon as the character's turn starts. This effectively means such attacks do not grant Martial Arts: Unarmed Strike.

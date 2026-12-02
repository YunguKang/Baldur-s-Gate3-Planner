---
id: deflect-missiles
title_en: Deflect Missiles
section: features/passive
source_url: https://bg3.wiki/wiki/Deflect_Missiles
source_revision: 432259
source_lastmod: '2026-11-28T13:26:51Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Reactions defined in other pages
- Bugs
- Class features
- Passive features
uids:
- DeflectMissiles
- Interrupt_DeflectMissiles
- Interrupt_DeflectMissiles_Return
---

# Deflect Missiles

**Deflect Missiles** is a [Monk](../../classes/monk.md) passive feature/reaction that allows them to reduce the damage of an incoming ranged attack and potentially return it to the attacker.

## Description

Use your reaction to reduce the damage from a ranged weapon attack by 1d10 + your Dexterity [Modifier](../../core-rules/abilities.md) + your monk level.

## Technical details

UID

`DeflectMissiles`

Property flags: Highlighted

Stats functor context: `OnCreate`, `OnLongRest`

## Reaction: Deflect Missiles

Deflect Missiles (Reaction)

Reduce the damage from a ranged weapon attack by 1d10 + your Dexterity [modifier](../../core-rules/abilities.md) + your monk level.

If the damage is reduced to 0, you can use a [Ki Point](../other/ki-point.md) to [Deflect the Missile](../actions/deflect-missiles-redirect.md).

You can only reduce damage from the attack - any additional effects can't be negated.

- Ask
- UID `Interrupt_DeflectMissiles`

## Reaction: Deflect Missiles: Redirect

Deflect Missiles: Redirect (Ki Point)

Catch a projectile from a ranged weapon attack and shoot it back at your attacker using [Deflect Missiles: Redirect](../actions/deflect-missiles-redirect.md).

- Ask
- UID `Interrupt_DeflectMissiles_Return`

## How to learn

Classes:

- Class level 3: [Monk](../../classes/monk.md)

Used by creatures:

- [G'imre](https://bg3.wiki/wiki/G'imre), [Ghik'lir](https://bg3.wiki/wiki/Ghik'lir), [Hr'ack'la](https://bg3.wiki/wiki/Hr'ack'la), [Jyd'i'](https://bg3.wiki/wiki/Jyd'i'), [K'i'lar](https://bg3.wiki/wiki/K'i'lar), [Lir'i'c](../../creatures/liric.md), [Lord Amber's Bodyguard](https://bg3.wiki/wiki/Lord_Amber's_Bodyguard), [Luke](https://bg3.wiki/wiki/Luke), [M'i'hayk](https://bg3.wiki/wiki/M'i'hayk), [Mask of Terror (The Blushing Mermaid)](https://bg3.wiki/wiki/Mask_of_Terror_(The_Blushing_Mermaid)), [Mir'ic](https://bg3.wiki/wiki/Mir'ic), [Nyk](https://bg3.wiki/wiki/Nyk), [Orpheus](../../creatures/orpheus.md), [Phase](../../creatures/phase.md), [Sh'ari](https://bg3.wiki/wiki/Sh'ari), [Verik](https://bg3.wiki/wiki/Verik), [Way of the Profane Ki](https://bg3.wiki/wiki/Way_of_the_Profane_Ki), [Zelrin](https://bg3.wiki/wiki/Zelrin)

## Notes

- Reducing damage does not negate any other effects of the attack. Conditions such as [Gaping Wounds](../../conditions/gaping-wounds.md) from [Piercing Strike](../actions/piercing-strike.md) are still applied, even if the damage is reduced to 0.
- This reaction works against any attack that uses a ranged weapon attack roll.

## Bugs

- Damage does *not* need to be reduced to 0 in order to redirect the attack.
- Against ranged attacks that fire multiple projectiles, such as [Multiattack (Ranged)](https://bg3.wiki/wiki/Multiattack_(Ranged)) or dual wielded [Hand Crossbows](../../equipment/other/hand-crossbows.md), only the last attack can be deflected to reduce its damage. None of the projectiles can be thrown back with [Deflect Missiles: Redirect](../actions/deflect-missiles-redirect.md).

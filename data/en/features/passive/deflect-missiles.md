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

**Deflect Missiles** is a [Monk](https://bg3.wiki/wiki/Monk) passive feature/reaction that allows them to reduce the damage of an incoming ranged attack and potentially return it to the attacker.

## Description

Use your reaction to reduce the damage from a ranged weapon attack by 1d10 + your Dexterity [Modifier](https://bg3.wiki/wiki/Modifier) + your monk level.

## Technical details

UID

`DeflectMissiles`

Property flags: Highlighted

Stats functor context: `OnCreate`, `OnLongRest`

## Reaction: Deflect Missiles

Deflect Missiles (Reaction)

Reduce the damage from a ranged weapon attack by 1d10 + your Dexterity [modifier](https://bg3.wiki/wiki/Modifier) + your monk level.

If the damage is reduced to 0, you can use a [Ki Point](https://bg3.wiki/wiki/Ki_Point) to [Deflect the Missile](https://bg3.wiki/wiki/Deflect_Missiles:_Redirect).

You can only reduce damage from the attack - any additional effects can't be negated.

- Ask
- UID `Interrupt_DeflectMissiles`

## Reaction: Deflect Missiles: Redirect

Deflect Missiles: Redirect (Ki Point)

Catch a projectile from a ranged weapon attack and shoot it back at your attacker using [Deflect Missiles: Redirect](https://bg3.wiki/wiki/Deflect_Missiles:_Redirect).

- Ask
- UID `Interrupt_DeflectMissiles_Return`

## How to learn

Classes:

- Class level 3: [Monk](https://bg3.wiki/wiki/Monk)

Used by creatures:

- [G'imre](https://bg3.wiki/wiki/G%27imre), [Ghik'lir](https://bg3.wiki/wiki/Ghik%27lir), [Hr'ack'la](https://bg3.wiki/wiki/Hr%27ack%27la), [Jyd'i'](https://bg3.wiki/wiki/Jyd%27i%27), [K'i'lar](https://bg3.wiki/wiki/K%27i%27lar), [Lir'i'c](https://bg3.wiki/wiki/Lir%27i%27c), [Lord Amber's Bodyguard](https://bg3.wiki/wiki/Lord_Amber%27s_Bodyguard), [Luke](https://bg3.wiki/wiki/Luke), [M'i'hayk](https://bg3.wiki/wiki/M%27i%27hayk), [Mask of Terror (The Blushing Mermaid)](https://bg3.wiki/wiki/Mask_of_Terror_(The_Blushing_Mermaid)), [Mir'ic](https://bg3.wiki/wiki/Mir%27ic), [Nyk](https://bg3.wiki/wiki/Nyk), [Orpheus](https://bg3.wiki/wiki/Orpheus), [Phase](https://bg3.wiki/wiki/Phase), [Sh'ari](https://bg3.wiki/wiki/Sh%27ari), [Verik](https://bg3.wiki/wiki/Verik), [Way of the Profane Ki](https://bg3.wiki/wiki/Way_of_the_Profane_Ki), [Zelrin](https://bg3.wiki/wiki/Zelrin)

## Notes

- Reducing damage does not negate any other effects of the attack. Conditions such as [Gaping Wounds](https://bg3.wiki/wiki/Gaping_Wounds) from [Piercing Strike](https://bg3.wiki/wiki/Piercing_Strike) are still applied, even if the damage is reduced to 0.
- This reaction works against any attack that uses a ranged weapon attack roll.

## Bugs

- Damage does *not* need to be reduced to 0 in order to redirect the attack.
- Against ranged attacks that fire multiple projectiles, such as [Multiattack (Ranged)](https://bg3.wiki/wiki/Multiattack_(Ranged)) or dual wielded [Hand Crossbows](https://bg3.wiki/wiki/Hand_Crossbows), only the last attack can be deflected to reduce its damage. None of the projectiles can be thrown back with [Deflect Missiles: Redirect](https://bg3.wiki/wiki/Deflect_Missiles:_Redirect).

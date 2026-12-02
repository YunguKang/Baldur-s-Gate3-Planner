---
id: savage-attacks
title_en: Savage Attacks
section: features/passive
source_url: https://bg3.wiki/wiki/Savage_Attacks
source_revision: 445744
source_lastmod: '2026-11-28T13:22:07Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Bugs
- Racial features
- Passive features
uids:
- SavageAttacks
---

# Savage Attacks

> Not to be confused with [Savage Attacker](savage-attacker.md)

> See also: [Brutal Critical](brutal-critical.md)

**Savage Attacks** is a passive feature available to [half-orcs](../../races/half-orc.md). When they score a [critical hit](../../core-rules/critical-hit.md) with a melee weapon attack, they can roll one of the weapon’s damage dice one additional time and add it to the extra damage of the critical hit.

## Description

When you land a [Critical Hit](../../core-rules/critical-hit.md) with a melee weapon attack, you deal an extra dice of weapon damage.

## Technical details

UID

`SavageAttacks`

Property flags: Highlighted

## How to learn

Races:

- Character level 1: [Half-orc](../../races/half-orc.md)

([Character level](../../core-rules/character-level.md) is the sum of all class levels for a multi-classed character.)

Used by creatures:

- [Kerz](../../creatures/kerz.md), [Skoona](https://bg3.wiki/wiki/Skoona)

## Notes

- This passive applies to both main hand and off-hand weapon attacks. It does not apply to unarmed attacks.
- Weapons with multiple damage dice only gain one die of extra damage, not double the amount of dice. For example, a critical hit from a [greatsword](../../equipment/other/greatswords.md) normally does 4d6 damage, and this passive adds 1d6, for a total of 5d6. A [greataxe's](../../equipment/other/greataxes.md) normal critical hit damage is 2d12, and this passive adds 1d12, for a total of 3d12. This passive is therefore most beneficial for a character wielding a greataxe.
- In addition to the one extra weapon damage die provided by this feature, it also adds an additional extra damage die to a [Divine Smite](../actions/divine-smite-reaction.md) or [Sneak Attack](../actions/sneak-attack-reaction.md) critical hit (although for Sneak Attacks, this is only true when triggered as a reaction). However, in either case, the additional extra damage die is not applied in [Honour mode](../../core-rules/difficulty.md).
- This passive only works in [Wild Shape](../actions/wild-shape.md) with the [Myrmidon](../../creatures/myrmidon.md) forms that wield weapons.
- Both Savage Attacks and [Brutal Critical](brutal-critical.md) can activate on a critical hit.

## Bugs

- The combat log displays the extra damage from Savage Attacks as "Brutal Critical" instead.[*verify*]
- If the creature with this passive has a passive that deals damage back to attackers, such as [Caustic Reprisal](caustic-reprisal.md) or [Exoskeletal Endurance](exoskeletal-endurance.md), then being *hit* by a critical hit adds another die to the damage dealt back to the attacker.[*verify*]

## Brief preview

Upon landing a melee [critical](https://bg3.wiki/wiki/Critical), rolls an extra damage die.

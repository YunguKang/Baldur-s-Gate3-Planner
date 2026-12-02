---
id: greater-kushigo-counter
title_en: Greater Kushigo Counter
section: features/passive
source_url: https://bg3.wiki/wiki/Greater_Kushigo_Counter
source_revision: 432000
source_lastmod: '2026-11-28T13:24:24Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Reactions defined in other pages
- Passive item features
- Bugs
- Passive features
uids:
- MAG_Monk_Magic_ArmorEx_Passive
- Interrupt_MAG_Monk_KushigoCounterEx
---

# Greater Kushigo Counter

> See also: [Kushigo Counter](kushigo-counter.md)

**Greater Kushigo Counter** is a passive feature/reaction that lets users retaliate against melee attacks that miss.

## Description

The wearer can use a [Reaction](../../core-rules/resources.md) to make an [Unarmed Strike](../actions/unarmed-strike.md) against any attacker that misses.

## Technical details

UID

`MAG_Monk_Magic_ArmorEx_Passive`

## Reaction: Greater Kushigo Counter

Greater Kushigo Counter (Reaction)

The wearer can use their reaction to make an unarmed strike against any attacker that misses.

- Targets: Attacking enemy
- Ask
- UID `Interrupt_MAG_Monk_KushigoCounterEx`

## How to learn

Granted by the equipment:

- [Vest of Soul Rejuvenation](../../equipment/armour/vest-of-soul-rejuvenation.md)

## Notes

- **Greater Kushigo Counter** triggers [Extra Attack](extra-attack.md), if used during a player character's turn.
  - If this attack is done while Extra Attack (from a normal attack) is activated, both Extra Attacks (from normal attack and Greater Kushigo Counter) are lost.
    - Sentinel: Vengeance attack from an enemy can trigger Greater Kushigo Counter at the wrong moment and cause the loss of both Extra Attacks.
  - On Honour mode, monks with an extra [Action](../../core-rules/resources.md) (at least from [Haste](../../spells/level-3/haste.md) and [Elixir of Bloodlust](../../items/consumables/elixir-of-bloodlust.md)) can get Extra Attack only once per turn, while characters without extra actions get Extra Attack for both the normal attack and the Greater Kushigo Counter. Thus, both a hasted and a non-hasted monk can get 4 attacks per turn using Greater Kushigo Counter.

## Bugs

- Unlike [Riposte](https://bg3.wiki/wiki/Riposte) or [Wrath of the Storm](wrath-of-the-storm.md), this does not trigger on any missed attack but rather only on missed melee attacks. This also does not check the range of the missed melee attack, and will trigger on attacks that have ranges well beyond normal Unarmed Strike range.

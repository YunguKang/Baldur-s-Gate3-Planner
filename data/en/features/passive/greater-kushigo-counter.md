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

> See also: [Kushigo Counter](https://bg3.wiki/wiki/Kushigo_Counter)

**Greater Kushigo Counter** is a passive feature/reaction that lets users retaliate against melee attacks that miss.

## Description

The wearer can use a [Reaction](https://bg3.wiki/wiki/Resources#Reaction) to make an [Unarmed Strike](https://bg3.wiki/wiki/Unarmed_Strike) against any attacker that misses.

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

- [Vest of Soul Rejuvenation](https://bg3.wiki/wiki/Vest_of_Soul_Rejuvenation)

## Notes

- **Greater Kushigo Counter** triggers [Extra Attack](https://bg3.wiki/wiki/Extra_Attack), if used during a player character's turn.
  - If this attack is done while Extra Attack (from a normal attack) is activated, both Extra Attacks (from normal attack and Greater Kushigo Counter) are lost.
    - Sentinel: Vengeance attack from an enemy can trigger Greater Kushigo Counter at the wrong moment and cause the loss of both Extra Attacks.
  - On Honour mode, monks with an extra [Action](https://bg3.wiki/wiki/Resources#Action) (at least from [Haste](https://bg3.wiki/wiki/Haste) and [Elixir of Bloodlust](https://bg3.wiki/wiki/Elixir_of_Bloodlust)) can get Extra Attack only once per turn, while characters without extra actions get Extra Attack for both the normal attack and the Greater Kushigo Counter. Thus, both a hasted and a non-hasted monk can get 4 attacks per turn using Greater Kushigo Counter.

## Bugs

- Unlike [Riposte](https://bg3.wiki/wiki/Riposte) or [Wrath of the Storm](https://bg3.wiki/wiki/Wrath_of_the_Storm), this does not trigger on any missed attack but rather only on missed melee attacks. This also does not check the range of the missed melee attack, and will trigger on attacks that have ranges well beyond normal Unarmed Strike range.

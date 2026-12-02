---
id: kushigo-counter
title_en: Kushigo Counter
section: features/passive
source_url: https://bg3.wiki/wiki/Kushigo_Counter
source_revision: 432726
source_lastmod: '2026-11-28T13:26:15Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Reactions defined in other pages
- Passive item features
- Bugs
- Passive features
uids:
- MAG_Monk_Magic_Armor_Passive
- Interrupt_MAG_Monk_KushigoCounter
properties:
  Details: 'Cost: Reaction'
---

# Kushigo Counter

> See also: [Greater Kushigo Counter](https://bg3.wiki/wiki/Greater_Kushigo_Counter)

**Kushigo Counter** is a passive feature/reaction that grants the wearer of the [Armour of Uninhibited Kushigo](https://bg3.wiki/wiki/Armour_of_Uninhibited_Kushigo) the ability to make counterattack while patiently defending.

## Description

While [Patient Defence](https://bg3.wiki/wiki/Patient_Defence_(condition)) is active: the wearer can use their reaction to make an unarmed strike against any attacker that misses.

## Properties

- **Details**: Cost: [Reaction](https://bg3.wiki/wiki/Resources#Reaction)

## Technical details

UID

`MAG_Monk_Magic_Armor_Passive`

Property flags: Highlighted

## Reaction: Kushigo Counter

Kushigo Counter (Reaction)

While [Patient Defence](https://bg3.wiki/wiki/Patient_Defence_(condition)) is active: the wearer can use their reaction to make an unarmed strike against any attacker that misses.

- Targets: Nearby enemy
- Ask
- UID `Interrupt_MAG_Monk_KushigoCounter`

## How to learn

Granted by the equipment:

- [Armour of Uninhibited Kushigo](https://bg3.wiki/wiki/Armour_of_Uninhibited_Kushigo)

## Notes

- The attack performed by this reaction is a normal [Unarmed Strike](https://bg3.wiki/wiki/Unarmed_Strike). If this reaction is triggered on the monk's turn (i.e. by counterattacking an [Opportunity Attack](https://bg3.wiki/wiki/Opportunity_Attack)), it will trigger [Extra Attack](https://bg3.wiki/wiki/Extra_Attack).

## Bugs

- Unlike [Riposte](https://bg3.wiki/wiki/Riposte) or [Wrath of the Storm](https://bg3.wiki/wiki/Wrath_of_the_Storm), this does not trigger on any missed attack but rather only on missed melee attacks. This also does not check the range of the missed melee attack, and will trigger on attacks that have ranges well beyond normal Unarmed Strike range.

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

> See also: [Greater Kushigo Counter](greater-kushigo-counter.md)

**Kushigo Counter** is a passive feature/reaction that grants the wearer of the [Armour of Uninhibited Kushigo](../../equipment/armour/armour-of-uninhibited-kushigo.md) the ability to make counterattack while patiently defending.

## Description

While [Patient Defence](../../conditions/patient-defence-condition.md) is active: the wearer can use their reaction to make an unarmed strike against any attacker that misses.

## Properties

- **Details**: Cost: [Reaction](../../core-rules/resources.md)

## Technical details

UID

`MAG_Monk_Magic_Armor_Passive`

Property flags: Highlighted

## Reaction: Kushigo Counter

Kushigo Counter (Reaction)

While [Patient Defence](../../conditions/patient-defence-condition.md) is active: the wearer can use their reaction to make an unarmed strike against any attacker that misses.

- Targets: Nearby enemy
- Ask
- UID `Interrupt_MAG_Monk_KushigoCounter`

## How to learn

Granted by the equipment:

- [Armour of Uninhibited Kushigo](../../equipment/armour/armour-of-uninhibited-kushigo.md)

## Notes

- The attack performed by this reaction is a normal [Unarmed Strike](../actions/unarmed-strike.md). If this reaction is triggered on the monk's turn (i.e. by counterattacking an [Opportunity Attack](opportunity-attack.md)), it will trigger [Extra Attack](extra-attack.md).

## Bugs

- Unlike [Riposte](https://bg3.wiki/wiki/Riposte) or [Wrath of the Storm](wrath-of-the-storm.md), this does not trigger on any missed attack but rather only on missed melee attacks. This also does not check the range of the missed melee attack, and will trigger on attacks that have ranges well beyond normal Unarmed Strike range.

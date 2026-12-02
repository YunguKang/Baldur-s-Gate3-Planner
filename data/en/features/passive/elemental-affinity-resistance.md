---
id: elemental-affinity-resistance
title_en: 'Elemental Affinity: Resistance'
section: features/passive
source_url: https://bg3.wiki/wiki/Elemental_Affinity:_Resistance
source_revision: 432495
source_lastmod: '2026-11-28T13:22:46Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Reactions defined in other pages
- Bugs
- Class features
- Passive features
uids:
- ElementalAffinity_Resistance_Check
- Interrupt_ElementalAffinity
---

# Elemental Affinity: Resistance

**Elemental Affinity: Resistance** is a [Draconic Bloodline](https://bg3.wiki/wiki/Draconic_Bloodline) Sorcerer passive feature/reaction that grants you [Resistance](https://bg3.wiki/wiki/Damage_Types#Resistance) to the element matching your Draconic Bloodline

## Description

When you cast a spell that deals damage matching your draconic ancestry, you can spend a [Sorcery Point](https://bg3.wiki/wiki/Sorcery_Point) to gain [Resistance](https://bg3.wiki/wiki/Damage_Types#Resistance) to that damage type.

## Technical details

UID

`ElementalAffinity_Resistance_Check`

Property flags: Highlighted

## Reaction: Elemental Affinity: Resistance

Elemental Affinity: Resistance (Sorcery Point)

When you cast a spell that deals damage matching your draconic ancestry, you can spend 1 [Sorcery Point](https://bg3.wiki/wiki/Sorcery_Point) to gain [Resistance](https://bg3.wiki/wiki/Resistance) to that damage type.

- Targets: Self
- Ask
- UID `Interrupt_ElementalAffinity`

## Condition: Elemental Affinity: Acid Resistance

**[Elemental Affinity: Acid Resistance](https://bg3.wiki/wiki/Elemental_Affinity:_Acid_Resistance)**

Duration: Until [long rest](https://bg3.wiki/wiki/Long_rest)

- You are [Resistant](https://bg3.wiki/wiki/Damage_Types#Resistant) to [Acid](https://bg3.wiki/wiki/Acid) damage.

## Condition: Elemental Affinity: Cold Resistance

**[Elemental Affinity: Cold Resistance](https://bg3.wiki/wiki/Elemental_Affinity:_Cold_Resistance)**

Duration: Until [long rest](https://bg3.wiki/wiki/Long_rest)

- You are [Resistant](https://bg3.wiki/wiki/Damage_Types#Resistant) to [Cold](https://bg3.wiki/wiki/Cold) damage.

## Condition: Elemental Affinity: Fire Resistance

**[Elemental Affinity: Fire Resistance](https://bg3.wiki/wiki/Elemental_Affinity:_Fire_Resistance)**

Duration: Until [long rest](https://bg3.wiki/wiki/Long_rest)

- You are [Resistant](https://bg3.wiki/wiki/Damage_Types#Resistant) to [Fire](https://bg3.wiki/wiki/Fire) damage.

## Condition: Elemental Affinity: Lightning Resistance

**[Elemental Affinity: Lightning Resistance](https://bg3.wiki/wiki/Elemental_Affinity:_Lightning_Resistance)**

Duration: Until [long rest](https://bg3.wiki/wiki/Long_rest)

- You are [Resistant](https://bg3.wiki/wiki/Damage_Types#Resistant) to [Lightning](https://bg3.wiki/wiki/Lightning) damage.

## Condition: Elemental Affinity: Poison Resistance

**[Elemental Affinity: Poison Resistance](https://bg3.wiki/wiki/Elemental_Affinity:_Poison_Resistance)**

Duration: Until [long rest](https://bg3.wiki/wiki/Long_rest)

- You are [Resistant](https://bg3.wiki/wiki/Damage_Types#Resistant) to [Poison](https://bg3.wiki/wiki/Poison) damage.

## How to learn

Classes:

- Class level 6: [Draconic Bloodline](https://bg3.wiki/wiki/Draconic_Bloodline)

Used by creatures:

- [Klaus](https://bg3.wiki/wiki/Klaus)

## Bugs

- The code does not specifically check that a damaging spell is cast, only that an action flagged with the appropriate elemental type is used. This causes the reaction to trigger on many more actions than would otherwise be expected. Additionally, the code does not check that the caster is lacking the resistance before prompting the reaction, potentially wasting a [Sorcery Point](https://bg3.wiki/wiki/Sorcery_Point).

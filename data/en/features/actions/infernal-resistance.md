---
id: infernal-resistance
title_en: Infernal Resistance
section: features/actions
source_url: https://bg3.wiki/wiki/Infernal_Resistance
source_revision: 415444
source_lastmod: '2026-11-24T05:42:48Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Reactions
uids:
- Interrupt_Legendary_InfernalResistance
properties:
  Cost: Reaction
---

# Infernal Resistance

This reaction allows the user to automatically succeed a Saving Throw once per Long Rest.

## Description

Once per [Long Rest](https://bg3.wiki/wiki/Long_Rest), when you fail a [Saving Throw](https://bg3.wiki/wiki/Saving_Throw), you may succeed instead.

## Properties

- **Cost**: [Reaction](https://bg3.wiki/wiki/Resources#Reaction)

## Technical details

UID

`Interrupt_Legendary_InfernalResistance`

Interrupt Contexts

`OnPostRoll`

Enable Contexts

`OnActionResourcesChanged`

## How to learn

Granted by features:

- [Infernal Evasion](https://bg3.wiki/wiki/Infernal_Evasion)

## Notes

- This reaction works internally by adjusting the roll to add +99 to the result.

## Bugs

- On spells that have both an attack roll and a saving throw roll, such as [Ensnaring Strike](https://bg3.wiki/wiki/Ensnaring_Strike), the +99 is added to the attacker's attack roll instead of the defender's saving throw.
- This reaction still triggers on saving throws that are already successful, wasting the effect.

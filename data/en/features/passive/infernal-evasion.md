---
id: infernal-evasion
title_en: Infernal Evasion
section: features/passive
source_url: https://bg3.wiki/wiki/Infernal_Evasion
source_revision: 407080
source_lastmod: '2026-11-28T13:25:02Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Passive item features
- Bugs
- Passive features
uids:
- MAG_Infernal_Metal_Legendary_Resistance_Passive
- Interrupt_Legendary_InfernalResistance
---

# Infernal Evasion

**Infernal Evasion** is a passive feature/reaction that lets the user use a reaction to make a saving throw.

## Description

When you fail a [Saving Throw](https://bg3.wiki/wiki/Saving_Throw), you may use your [Reaction](https://bg3.wiki/wiki/Resources#Reaction) to succeed instead.

## Technical details

UID

`MAG_Infernal_Metal_Legendary_Resistance_Passive`

## Reaction: Infernal Resistance

[Infernal Resistance](https://bg3.wiki/wiki/Infernal_Resistance) (Reaction)

Once per [Long Rest](https://bg3.wiki/wiki/Long_Rest), when you fail a [Saving Throw](https://bg3.wiki/wiki/Saving_Throw), you may succeed instead.

- Recharge: [Long rest](https://bg3.wiki/wiki/Long_rest)
- Ask
- UID `Interrupt_Legendary_InfernalResistance`

## How to learn

Granted by the equipment:

- [Helldusk Boots](https://bg3.wiki/wiki/Helldusk_Boots)

## Notes

- This reaction works internally by adjusting the roll to add +99 to the result.

## Bugs

- The description in-game states the reaction can only be used once per Long Rest, when it is set to once per any rest.
- On spells that have both an attack roll and a saving throw roll, such as [Ensnaring Strike](https://bg3.wiki/wiki/Ensnaring_Strike), the +99 is added to the attacker's attack roll instead of the defender's saving throw.
- This reaction still triggers on saving throws that are already successful, wasting the effect.

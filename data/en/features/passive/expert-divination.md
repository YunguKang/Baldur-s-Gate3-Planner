---
id: expert-divination
title_en: Expert Divination
section: features/passive
source_url: https://bg3.wiki/wiki/Expert_Divination
source_revision: 432532
source_lastmod: '2026-11-28T13:22:46Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Bugs
- Class features
- Passive features
uids:
- ExpertDivination
---

# Expert Divination

**Expert Divination** is a [Divination School](https://bg3.wiki/wiki/Divination_School) Wizard passive feature which grants an additional Portent Die and allows its user to fulfill prophecies to restore any spent Portent Dice each short rest. These prophecies typically entail casting a spell from a specific school or dealing a specific type of damage.

## Description

You gain an additional [Portent Die](https://bg3.wiki/wiki/Portent). When taking a [Short Rest](https://bg3.wiki/wiki/Short_Rest) you receive a set of [Prophecies](https://bg3.wiki/wiki/Prophecy). Complete them to regain missing Portent Dice.

## Technical details

UID

`ExpertDivination`

Property flags: Highlighted

## How to learn

Classes:

- Class level 6: [Divination School](https://bg3.wiki/wiki/Divination_School)

## Notes

- This feature increases a wizard's maximum number of Portent Dice to 3.*[See: Bugs]*
- After short resting, the user receives a random prophecy for each spent Portent Die. Fulfilling this prophecy restores a die with a new, random value.*[See: Bugs]*
- Altogether, Expert Divination increases the number of Portent Dice a wizard can use from 2 per long rest up to 3 per short rest.
- The different possible prophecies are:
  - Deal a specific damage type:
    - [Prophecy: Burn After Reading](https://bg3.wiki/wiki/Prophecy:_Burn_After_Reading)
    - [Prophecy: Frosty Reception](https://bg3.wiki/wiki/Prophecy:_Frosty_Reception)
    - [Prophecy: Shocking Revelation](https://bg3.wiki/wiki/Prophecy:_Shocking_Revelation)
    - [Prophecy: Thunderous Applause](https://bg3.wiki/wiki/Prophecy:_Thunderous_Applause)
    - [Prophecy: Forceful Insistence](https://bg3.wiki/wiki/Prophecy:_Forceful_Insistence)
    - [Prophecy: Grave Fate](https://bg3.wiki/wiki/Prophecy:_Grave_Fate)
    - [Prophecy: Venomous Words](https://bg3.wiki/wiki/Prophecy:_Venomous_Words)
    - [Prophecy: Headache](https://bg3.wiki/wiki/Prophecy:_Headache)
    - [Prophecy: Holy Epiphany](https://bg3.wiki/wiki/Prophecy:_Holy_Epiphany)
    - [Prophecy: Melting Pot](https://bg3.wiki/wiki/Prophecy:_Melting_Pot)
    - [Prophecy: A Blunt Tool](https://bg3.wiki/wiki/Prophecy:_A_Blunt_Tool)
    - [Prophecy: A Little Prick](https://bg3.wiki/wiki/Prophecy:_A_Little_Prick)
    - [Prophecy: Cutting Edge](https://bg3.wiki/wiki/Prophecy:_Cutting_Edge)
  - Cast a spell from a specific [school](https://bg3.wiki/wiki/School):
    - [Prophecy: Guarded](https://bg3.wiki/wiki/Prophecy:_Guarded)
    - [Prophecy: A Little Help](https://bg3.wiki/wiki/Prophecy:_A_Little_Help)
    - [Prophecy: Predictable](https://bg3.wiki/wiki/Prophecy:_Predictable)
    - [Prophecy: Spellbinding](https://bg3.wiki/wiki/Prophecy:_Spellbinding)
    - [Prophecy: Evocative](https://bg3.wiki/wiki/Prophecy:_Evocative)
    - [Prophecy: Feign Surprise](https://bg3.wiki/wiki/Prophecy:_Feign_Surprise)
    - [Prophecy: Dead Right](https://bg3.wiki/wiki/Prophecy:_Dead_Right)
    - [Prophecy: Changes](https://bg3.wiki/wiki/Prophecy:_Changes)
  - [Prophecy: Well-Read](https://bg3.wiki/wiki/Prophecy:_Well-Read): Learn or cast a spell using a [scroll](https://bg3.wiki/wiki/Scroll).
  - [Prophecy: Delivering Alms](https://bg3.wiki/wiki/Prophecy:_Delivering_Alms): [Help](https://bg3.wiki/wiki/Help) an ally.*[See: Bugs]*
  - [Prophecy: Reap Rewards](https://bg3.wiki/wiki/Prophecy:_Reap_Rewards): Kill an enemy.

## Bugs

- [Prophecy: Delivering Alms](https://bg3.wiki/wiki/Prophecy:_Delivering_Alms) can never be completed because it references a passive which does not exist in the game code.
- Divination Wizards can only have one die per value, yet the game only ensures unique values for Portent Dice granted after long rests. This means a fulfilled Prophecy might result in no extra die if a wizard already has a die with the same value. For example, a wizard with 2 remaining Portent Dice has a 10% chance of not getting a new die, while a wizard with a single remaining die has a 5% chance.
- Casting area of effect spells while not in turn-based mode can make prophecies activated by dealing a certain damage type trigger multiple times, resulting in multiple new Portent Dice, often overcoming the limit of 3. For example, casting a [Fireball](https://bg3.wiki/wiki/Fireball) with [Lightning Charges](https://bg3.wiki/wiki/Lightning_Charges) against a group of five enemies while outside of combat and having both [Prophecy: Burn After Reading](https://bg3.wiki/wiki/Prophecy:_Burn_After_Reading) and [Prophecy: Shocking Revelation](https://bg3.wiki/wiki/Prophecy:_Shocking_Revelation) results in up to 10 new Portent Dice for a Divination Wizard, as both prophecies are triggered once per enemy.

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

**Expert Divination** is a [Divination School](../../classes/subclasses/divination-school.md) Wizard passive feature which grants an additional Portent Die and allows its user to fulfill prophecies to restore any spent Portent Dice each short rest. These prophecies typically entail casting a spell from a specific school or dealing a specific type of damage.

## Description

You gain an additional [Portent Die](portent.md). When taking a [Short Rest](../../core-rules/resting.md) you receive a set of [Prophecies](../other/prophecy.md). Complete them to regain missing Portent Dice.

## Technical details

UID

`ExpertDivination`

Property flags: Highlighted

## How to learn

Classes:

- Class level 6: [Divination School](../../classes/subclasses/divination-school.md)

## Notes

- This feature increases a wizard's maximum number of Portent Dice to 3.*[See: Bugs]*
- After short resting, the user receives a random prophecy for each spent Portent Die. Fulfilling this prophecy restores a die with a new, random value.*[See: Bugs]*
- Altogether, Expert Divination increases the number of Portent Dice a wizard can use from 2 per long rest up to 3 per short rest.
- The different possible prophecies are:
  - Deal a specific damage type:
    - [Prophecy: Burn After Reading](../../conditions/prophecy-burn-after-reading.md)
    - [Prophecy: Frosty Reception](../../conditions/prophecy-frosty-reception.md)
    - [Prophecy: Shocking Revelation](../../conditions/prophecy-shocking-revelation.md)
    - [Prophecy: Thunderous Applause](../../conditions/prophecy-thunderous-applause.md)
    - [Prophecy: Forceful Insistence](../../conditions/prophecy-forceful-insistence.md)
    - [Prophecy: Grave Fate](../../conditions/prophecy-grave-fate.md)
    - [Prophecy: Venomous Words](../../conditions/prophecy-venomous-words.md)
    - [Prophecy: Headache](../../conditions/prophecy-headache.md)
    - [Prophecy: Holy Epiphany](../../conditions/prophecy-holy-epiphany.md)
    - [Prophecy: Melting Pot](../../conditions/prophecy-melting-pot.md)
    - [Prophecy: A Blunt Tool](../../conditions/prophecy-a-blunt-tool.md)
    - [Prophecy: A Little Prick](../../conditions/prophecy-a-little-prick.md)
    - [Prophecy: Cutting Edge](../../conditions/prophecy-cutting-edge.md)
  - Cast a spell from a specific [school](https://bg3.wiki/wiki/School):
    - [Prophecy: Guarded](../../conditions/prophecy-guarded.md)
    - [Prophecy: A Little Help](../../conditions/prophecy-a-little-help.md)
    - [Prophecy: Predictable](../../conditions/prophecy-predictable.md)
    - [Prophecy: Spellbinding](../../conditions/prophecy-spellbinding.md)
    - [Prophecy: Evocative](../../conditions/prophecy-evocative.md)
    - [Prophecy: Feign Surprise](../../conditions/prophecy-feign-surprise.md)
    - [Prophecy: Dead Right](../../conditions/prophecy-dead-right.md)
    - [Prophecy: Changes](../../conditions/prophecy-changes.md)
  - [Prophecy: Well-Read](../../conditions/prophecy-well-read.md): Learn or cast a spell using a [scroll](../../disambiguation/scroll.md).
  - [Prophecy: Delivering Alms](../../conditions/prophecy-delivering-alms.md): [Help](../actions/help.md) an ally.*[See: Bugs]*
  - [Prophecy: Reap Rewards](../../conditions/prophecy-reap-rewards.md): Kill an enemy.

## Bugs

- [Prophecy: Delivering Alms](../../conditions/prophecy-delivering-alms.md) can never be completed because it references a passive which does not exist in the game code.
- Divination Wizards can only have one die per value, yet the game only ensures unique values for Portent Dice granted after long rests. This means a fulfilled Prophecy might result in no extra die if a wizard already has a die with the same value. For example, a wizard with 2 remaining Portent Dice has a 10% chance of not getting a new die, while a wizard with a single remaining die has a 5% chance.
- Casting area of effect spells while not in turn-based mode can make prophecies activated by dealing a certain damage type trigger multiple times, resulting in multiple new Portent Dice, often overcoming the limit of 3. For example, casting a [Fireball](../../spells/level-3/fireball.md) with [Lightning Charges](../../conditions/lightning-charges.md) against a group of five enemies while outside of combat and having both [Prophecy: Burn After Reading](../../conditions/prophecy-burn-after-reading.md) and [Prophecy: Shocking Revelation](../../conditions/prophecy-shocking-revelation.md) results in up to 10 new Portent Dice for a Divination Wizard, as both prophecies are triggered once per enemy.

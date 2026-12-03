---
id: turn-the-faithless
title_en: Turn the Faithless
section: features/actions
source_url: https://bg3.wiki/wiki/Turn_the_Faithless
source_revision: 424423
source_lastmod: '2026-11-28T13:23:36Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Class actions
- Wisdom saving throws
- Actions
- Channel Oath actions
uids:
- Shout_TurnTheFaithless
properties:
  Cost: Action + Channel Oath Charge
  Details:
  - WIS Save (Spell save DC)
  - 'Range: Self'
  - 'AoE: 9 m (30 ft) Radius'
  - 'Targets: All fey or fiend creatures in the radius'
  - 'Duration: 3 turns'
---

# Turn the Faithless

> See also: [Turn the Unholy](turn-the-unholy.md) and [Turn Undead](turn-undead.md)

**Turn the Faithless** is a [Channel Oath](https://bg3.wiki/wiki/Channel_Oath) action available to [Oath of the Ancients](../../classes/subclasses/oath-of-the-ancients.md) paladins. It allows these paladins to make [fey](../../creatures/fey.md) and [fiends](../../races/fiend.md) flee from them.

## Description

Channel your Oath using ancient words to [Turn](../../conditions/turned.md) nearby [fey](../../creatures/fey.md) and [fiends](../../races/fiend.md).

The condition ends upon taking damage.

## Properties

- **Cost**: [Action](../../core-rules/resources.md) + [Channel Oath Charge](../other/channel-oath-charge.md)
- **Details**
  - [WIS](../../core-rules/abilities/wisdom.md) [Save](../../core-rules/saving-throws.md) ([Spell save DC](../../core-rules/dice-rolls.md))
  - Range: Self
  - AoE: 9 m (30 ft) Radius
  - Targets: All fey or fiend creatures in the radius
  - Duration: 3 turns

## Technical details

UID

`Shout_TurnTheFaithless`

Spell flags

[IsHarmful](../../spells/technical/isharmful-spell-flag.md)

## Condition: Turned

**[Turned](../../conditions/turned.md)**

Duration: 3 turns

[WIS](../../core-rules/abilities/wisdom.md) [Save](../../core-rules/saving-throws.md) ([Spell save DC](../../core-rules/dice-rolls.md))

- A turned creature must spend its turns trying to move as far away from the creature which turned it as possible.
- It cannot willingly move to a space within 9 m (30 ft) of that creature.
- It also cannot take [Reactions](../../core-rules/resources.md).
- For its [Actions](../../core-rules/resources.md), it can use only the [Dash](dash.md) action or try to escape from an effect that prevents it from moving.
- **The condition ends upon taking damage.**

## How to learn

Classes:

- Class level 3: [Oath of the Ancients](../../classes/subclasses/oath-of-the-ancients.md)

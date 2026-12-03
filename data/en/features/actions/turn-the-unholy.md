---
id: turn-the-unholy
title_en: Turn the Unholy
section: features/actions
source_url: https://bg3.wiki/wiki/Turn_the_Unholy
source_revision: 424425
source_lastmod: '2026-11-28T13:23:27Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Class actions
- Wisdom saving throws
- Actions
- Channel Oath actions
uids:
- Shout_TurnTheUnholy
properties:
  Cost: Action + Channel Oath Charge
  Details:
  - WIS Save (Spell save DC)
  - 'Range: Self'
  - 'AoE: 9 m (30 ft) Radius'
  - 'Targets: Any undead or fiend in the radius'
---

# Turn the Unholy

> See also: [Turn the Faithless](turn-the-faithless.md) and [Turn Undead](turn-undead.md)

**Turn the Unholy** is a [Channel Oath](https://bg3.wiki/wiki/Channel_Oath) action available to [Oath of Devotion](../../classes/subclasses/oath-of-devotion.md) paladins. This ability allows these paladins to make undead and fiends flee from them.

## Description

[Turn](../../conditions/turned.md) nearby [undead](../../races/undead.md) and [fiends](../../races/fiend.md). They are forced to flee and cannot come close to you.

The condition ends upon taking damage.

## Properties

- **Cost**: [Action](../../core-rules/resources.md) + [Channel Oath Charge](../other/channel-oath-charge.md)
- **Details**
  - [WIS](../../core-rules/abilities/wisdom.md) [Save](../../core-rules/saving-throws.md) ([Spell save DC](../../core-rules/dice-rolls.md))
  - Range: Self
  - AoE: 9 m (30 ft) Radius
  - Targets: Any undead or fiend in the radius

## Technical details

UID

`Shout_TurnTheUnholy`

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

- Class level 3: [Oath of Devotion](../../classes/subclasses/oath-of-devotion.md)

## Notes

- This also affects creatures affected by [Malefic Possession](../../conditions/malefic-possession.md).

---
id: turn-undead
title_en: Turn Undead
section: features/actions
source_url: https://bg3.wiki/wiki/Turn_Undead
source_revision: 424422
source_lastmod: '2026-11-28T13:21:31Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Class actions
- Wisdom saving throws
- Actions
- Channel Divinity actions
uids:
- Shout_TurnUndead
- Shout_MAG_TurnUndead
properties:
  Cost: Action + Channel Divinity Charge
  Details:
  - WIS Save (Spell save DC)
  - 'Range: Self'
  - 'AoE: 9 m (30 ft) Radius'
  - 'Targets: All undead in the radius'
---

# Turn Undead

> See also: [Turn the Unholy](turn-the-unholy.md) and [Turn the Faithless](turn-the-faithless.md)

**Turn Undead** is a [Channel Divinity](https://bg3.wiki/wiki/Channel_Divinity) action available to [clerics](../../classes/cleric.md) of any domain. As an action, they can present their holy symbols and cause [undead](../../races/undead.md) creatures to flee.

## Description

Pray to [Turn](../../conditions/turned.md) all undead that can see you.

The condition ends upon taking damage.

## Properties

- **Cost**: [Action](../../core-rules/resources.md) + [Channel Divinity Charge](../other/channel-divinity-charge.md)
- **Details**
  - [WIS](../../core-rules/abilities/wisdom.md) [Save](../../core-rules/saving-throws.md) ([Spell save DC](../../core-rules/dice-rolls.md))
  - Range: Self
  - AoE: 9 m (30 ft) Radius
  - Targets: All undead in the radius

## At higher levels

- At level 5, [clerics](../../classes/cleric.md) gain [Destroy Undead](../passive/destroy-undead.md), which causes Turn Undead to deal 4d6 [Radiant](../../core-rules/damage-types/radiant.md) damage to successfully [Turned](../../conditions/turned.md) creatures.

## Technical details

UIDs

`Shout_TurnUndead`

Normal cleric action

`Shout_MAG_TurnUndead`

Once-per-rest version granted by Veil of the Morning

Spell flags

[HasVerbalComponent](../../spells/technical/hasverbalcomponent-spell-flag.md), [IsHarmful](../../spells/technical/isharmful-spell-flag.md)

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

- Class level 2: [Cleric](../../classes/cleric.md)

Granted by items:

- [Veil of the Morning](../../equipment/armour/veil-of-the-morning.md) (Recharge: [Long rest](../../core-rules/resting.md))

## Notes

- This also affects creatures affected by [Malefic Possession](../../conditions/malefic-possession.md).

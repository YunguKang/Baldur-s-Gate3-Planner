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

> See also: [Turn the Unholy](https://bg3.wiki/wiki/Turn_the_Unholy) and [Turn the Faithless](https://bg3.wiki/wiki/Turn_the_Faithless)

**Turn Undead** is a [Channel Divinity](https://bg3.wiki/wiki/Channel_Divinity) action available to [clerics](https://bg3.wiki/wiki/Cleric) of any domain. As an action, they can present their holy symbols and cause [undead](https://bg3.wiki/wiki/Undead) creatures to flee.

## Description

Pray to [Turn](https://bg3.wiki/wiki/Turned) all undead that can see you.

The condition ends upon taking damage.

## Properties

- **Cost**: [Action](https://bg3.wiki/wiki/Resources#Action) + [Channel Divinity Charge](https://bg3.wiki/wiki/Channel_Divinity_Charge)
- **Details**
  - [WIS](https://bg3.wiki/wiki/Wisdom) [Save](https://bg3.wiki/wiki/Saving_throws) ([Spell save DC](https://bg3.wiki/wiki/Dice_rolls#Spell_save_DC))
  - Range: Self
  - AoE: 9 m (30 ft) Radius
  - Targets: All undead in the radius

## At higher levels

- At level 5, [clerics](https://bg3.wiki/wiki/Cleric) gain [Destroy Undead](https://bg3.wiki/wiki/Destroy_Undead), which causes Turn Undead to deal 4d6 [Radiant](https://bg3.wiki/wiki/Radiant) damage to successfully [Turned](https://bg3.wiki/wiki/Turned) creatures.

## Technical details

UIDs

`Shout_TurnUndead`

Normal cleric action

`Shout_MAG_TurnUndead`

Once-per-rest version granted by Veil of the Morning

Spell flags

[HasVerbalComponent](https://bg3.wiki/wiki/HasVerbalComponent_(spell_flag)), [IsHarmful](https://bg3.wiki/wiki/IsHarmful_(spell_flag))

## Condition: Turned

**[Turned](https://bg3.wiki/wiki/Turned)**

Duration: 3 turns

[WIS](https://bg3.wiki/wiki/Wisdom) [Save](https://bg3.wiki/wiki/Saving_throws) ([Spell save DC](https://bg3.wiki/wiki/Dice_rolls#Spell_save_DC))

- A turned creature must spend its turns trying to move as far away from the creature which turned it as possible.
- It cannot willingly move to a space within 9 m (30 ft) of that creature.
- It also cannot take [Reactions](https://bg3.wiki/wiki/Resources#Reaction).
- For its [Actions](https://bg3.wiki/wiki/Action), it can use only the [Dash](https://bg3.wiki/wiki/Dash) action or try to escape from an effect that prevents it from moving.
- **The condition ends upon taking damage.**

## How to learn

Classes:

- Class level 2: [Cleric](https://bg3.wiki/wiki/Cleric)

Granted by items:

- [Veil of the Morning](https://bg3.wiki/wiki/Veil_of_the_Morning) (Recharge: [Long rest](https://bg3.wiki/wiki/Long_rest))

## Notes

- This also affects creatures affected by [Malefic Possession](https://bg3.wiki/wiki/Malefic_Possession).

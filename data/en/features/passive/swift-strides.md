---
id: swift-strides
title_en: Swift Strides
section: features/passive
source_url: https://bg3.wiki/wiki/Swift_Strides
source_revision: 433324
source_lastmod: '2026-11-28T13:25:02Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Passive item features
- Passive features
uids:
- MAG_Mobility_MomentumOnDash_Passive
properties:
  _: 'Recharge: Per turn'
---

# Swift Strides

**Swift Strides** is a passive feature that increases the user's movement speed whenever they dash.

## Description

When the wearer [Dashes](../actions/dash.md) or takes a similar action during combat, they gain [Momentum](../../conditions/momentum.md) for 3 turns.

## Properties

- **Details**

- Recharge: Per turn

## Technical details

UID

`MAG_Mobility_MomentumOnDash_Passive`

Property flags: OncePerTurn

Stats functor context: `OnCast`

## Condition: Momentum

**[Momentum](../../conditions/momentum.md)**

Duration: 3 turns

- Spurred on by a sense of urgency. [Movement Speed](../../core-rules/resources.md) increased by 1.5 m (5 ft) per remaining duration of this effect.
- Removed when [Restrained](../../conditions/restrained.md), [Incapacitated](../../conditions/technical/incapacitated-status-group.md), [Prone](../../conditions/technical/prone-status-group.md), or slowed down.
- **Momentum** has a maximum Duration: 5 turns.

## How to learn

Granted by the equipment:

- [Springstep Boots](../../equipment/footwear/springstep-boots.md)

## Notes

- [Cunning Action: Dash](../actions/cunning-action-dash.md) and [Step of the Wind: Dash](../actions/step-of-the-wind-dash.md) both work to trigger **Swift Strides**.

---
id: speedy-sparks
title_en: Speedy Sparks
section: features/passive
source_url: https://bg3.wiki/wiki/Speedy_Sparks
source_revision: 440120
source_lastmod: '2026-11-28T13:25:02Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Damage Rider As Source
- Passive item features
- Passive features
uids:
- MAG_ChargedLightning_Dash_Boots_Passive
properties:
  _: 'Recharge: Per turn'
---

# Speedy Sparks

**Speedy Sparks** is a passive feature that grants lightning charges to the wearer when they dash.

## Description

When the wearer [Dashes](../actions/dash.md) or takes a similar action in combat, they gain 3 [Lightning Charges](../../conditions/lightning-charges.md)

## Properties

- **Details**

- Recharge: Per turn

## Technical details

UID

`MAG_ChargedLightning_Dash_Boots_Passive`

Property flags: OncePerTurn

Stats functor context: `OnCast`

## Condition: Lightning Charges

**[Lightning Charges](../../conditions/lightning-charges.md)**

Duration: 3 turns

- Lightning courses through you. You have +1 to [Attack Rolls](../../core-rules/attacks.md) and deal an additional 1 [Lightning](../../core-rules/damage-types/lightning.md) damage.
- If you gain 5 charges, they are consumed the next time you deal damage, and you deal an additional 1d8 [Lightning](../../core-rules/damage-types/lightning.md)[DRS](../../core-rules/damage-mechanics.md) damage.
- You lose 1 charge per turn.

## How to learn

Granted by the equipment:

- [The Speedy Lightfeet](../../equipment/footwear/the-speedy-lightfeet.md)

## Notes

- Can only activate once per turn, even if the wearer dashes multiple times in one turn.

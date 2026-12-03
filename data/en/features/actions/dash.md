---
id: dash
title_en: Dash
section: features/actions
source_url: https://bg3.wiki/wiki/Dash
source_revision: 417553
source_lastmod: '2026-11-28T13:22:03Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Class actions
- Actions
- Common actions
uids:
- Shout_Dash
- Shout_Dash_NPC
- Shout_Dash_HookHorror
properties:
  Cost: Action
  Details:
  - 'Range: Self'
  - 'Duration: 1 turn'
---

# Dash

**Dash** is a basic, common action available to almost every creature. It doubles the movement speed of a creature for one turn.

## Description

Cover more distance this turn: double your [Movement Speed](../../core-rules/resources.md).

## Properties

- **Cost**: [Action](../../core-rules/resources.md)
- **Details**
  - Range: Self
  - Duration: 1 turn

## Technical details

UIDs

`Shout_Dash`

`Shout_Dash_NPC`

`Shout_Dash_HookHorror`

Spell flags

[IgnoreSilence](../../spells/technical/ignoresilence-spell-flag.md), [Invisible](../../spells/technical/invisible-spell-flag.md), NoCameraMove, [Stealth](../../spells/technical/stealth-spell-flag.md)

## Condition: Dash

**[Dash](../../conditions/dash-condition.md)**

Duration: 1 turn

- [Movement Speed](../../core-rules/resources.md) is doubled.

## Details

### Stacking dashes

Dashing multiple times in a turn is possible with additional actions from features like [Action Surge](action-surge.md) or [Haste](../../spells/level-3/haste.md) or by using bonus action dashes like [Cunning Action: Dash](cunning-action-dash.md). When dashing multiple times, the movement bonus from [Dash](../../conditions/dash-condition.md) stacks by *addition* rather than multiplication. For example, a character with 9 m (30 ft) movement speed who dashes twice gets 9 m (30 ft) bonus movement speed added twice for a total of 27 m (90 ft) (a 3x multiplier) rather than doubling the movement speed twice (which would be a 4x multiplier). Similarly, dashing three times applies a movement speed multiplier of 4x, not 8x.

Dashing more than three times in a turn has no effect; subsequent dashes simply do not add any additional movement speed.[1]

The special dash-like action [Click Heels](click-heels.md) *does* stack multiplicatively with normal dashes. That is, dashing and using Click Heels doubles movement speed, and then doubles it again for a 4x multiplier. Dashing three times and using Click heels increases movement speed by 8x. The order of the dashes and Click Heels does not matter and the total movement speed increase is the same.

## Dash variants

Aside from the base Dash action available to every creature, there are a number of special, cheaper dash actions available to certain classes or under certain conditions.

- [Click Heels](click-heels.md) – Dash-like bonus action granted by the [Boots of Speed](../../equipment/footwear/boots-of-speed.md).
- [Cunning Action: Dash](cunning-action-dash.md) – Bonus action dash available to [rogues](../../classes/rogue.md) at level 2.
- [Dash (bonus action)](dash-bonus-action.md) – Bonus action dash from [Expeditious Retreat](../../spells/level-1/expeditious-retreat.md) or [Rage: Eagle Heart](rage-eagle-heart.md). Note that even though the initial cast of Expeditious Retreat grants [Dash](../../conditions/dash-condition.md), it does not count as a dash action for certain interactions.
- [Step of the Wind: Dash](step-of-the-wind-dash.md) – Bonus action dash available to [monks](../../classes/monk.md) at level 2. This action also requires a [Ki Point](../other/ki-point.md).

## Related items

The following items trigger an effect when using Dash:

- [Boots of Arcane Bolstering](../../equipment/footwear/boots-of-arcane-bolstering.md) – Grants two turns of [Arcane Charge](../../conditions/arcane-charge.md)
- [Fleetfingers](../../equipment/handwear/fleetfingers.md) – Grants a free, special [Jump](jump-running.md) action
- [Linebreaker Boots](../../equipment/footwear/linebreaker-boots.md) – Grants three stacks of [Wrath](../../conditions/wrath.md)
- [Springstep Boots](../../equipment/footwear/springstep-boots.md) – Grants three stacks of [Momentum](../../conditions/momentum.md)
- [The Speedy Lightfeet](../../equipment/footwear/the-speedy-lightfeet.md) – Grants three [Lightning Charges](../../conditions/lightning-charges.md)

These items also trigger when using any of the dash variants. Other movement actions such as [Charger](../passive/charger.md) or [Primal Stampede](primal-stampede.md) do not count as dashes for these items.

## Related features

- [Aspect of the Beast: Stallion](../passive/aspect-of-the-beast-stallion.md) – Receive temporary hit points with the [Dash](../../conditions/dash-condition.md) condition. Note that Aspect of the Beast (Stallion) does not work with Click Heels, which grants a distinct condition ([Click Heels](../../conditions/click-heels-condition.md)), nor does it work with stacked dashes since they are separate, but identically named, conditions.[1]
- [Mobile Shot](mobile-shot.md) – Requires the Dash condition (or the [Disengage](../../conditions/disengage-condition.md) condition) in order to use the attack. It also only works with a single dash and not stacked dashes.

## See also

- [List of sources of movement speed](../../lists/list-of-sources-of-movement-speed.md)

## References

1. ↑ 1.0 1.1 The way Dash is coded, subsequent dashes replace the normal `DASH` condition with `DASH_STACKED` after the second dash and `DASH_STACKED_2` after the third dash. This does not support stacking dash beyond the third time so any additional dashes have no effect.

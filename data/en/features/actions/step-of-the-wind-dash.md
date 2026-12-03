---
id: step-of-the-wind-dash
title_en: 'Step of the Wind: Dash'
section: features/actions
source_url: https://bg3.wiki/wiki/Step_of_the_Wind:_Dash
source_revision: 423596
source_lastmod: '2026-11-28T13:24:21Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Class actions
- Bonus actions
- Ki actions
- Bugs
uids:
- Shout_Dash_StepOfTheWind
properties:
  Cost: Bonus Action + Ki Point
  Details:
  - 'Range: Self'
  - 'Duration: 1 turn'
---

# Step of the Wind: Dash

**Step of the Wind: Dash** is a [Monk](../../classes/monk.md) bonus action gained at level 2. It allows the monk to spend a bonus action and a [Ki Point](../other/ki-point.md) to [Dash](dash.md) and remove the [Bonus Action](../../core-rules/resources.md) cost of [Jump](jump.md) for the rest of the turn.

## Description

Double your movement speed. Jump no longer requires a [Bonus Action](../../core-rules/resources.md).

## Properties

- **Cost**: [Bonus Action](../../core-rules/resources.md) + [Ki Point](../other/ki-point.md)
- **Details**
  - Range: Self
  - Duration: 1 turn

## Technical details

UID

`Shout_Dash_StepOfTheWind`

Spell flags

[IgnoreSilence](../../spells/technical/ignoresilence-spell-flag.md), [Invisible](../../spells/technical/invisible-spell-flag.md), NoCameraMove, [Stealth](../../spells/technical/stealth-spell-flag.md)

## Condition: Dash

**[Dash](../../conditions/dash-condition.md)**

Duration: 1 turn

- [Movement Speed](../../core-rules/resources.md) is doubled.

## Condition: Step of the Wind

**[Step of the Wind](../../conditions/step-of-the-wind.md)**

Duration: 1 turn

- [Jumping](jump.md) no longer requires a [Bonus Action](../../core-rules/resources.md).

## How to learn

Classes:

- Class level 2: [Monk](../../classes/monk.md)

## Notes

- Because Jump no longer requires a bonus action, Step of the Wind has great synergy with [Hamarhraft](../../equipment/weapons/hamarhraft.md).
- See [Dash](dash.md) for general information about dashes that applies to this action as well.

## Bugs

- Step of the Wind: Dash lacks all of the Dash-stacking functionality found on other Dash abilities.

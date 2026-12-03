---
id: click-heels
title_en: Click Heels
section: features/actions
source_url: https://bg3.wiki/wiki/Click_Heels
source_revision: 368838
source_lastmod: '2026-11-28T13:27:45Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Class actions
- Bonus actions
- Bugs
uids:
- Shout_BootsOfSpeed
properties:
  Cost: Bonus Action
  Details: 'Range: Self'
---

# Click Heels

**Click Heels** is a class action granted by the [Boots of Speed](../../equipment/footwear/boots-of-speed.md) that allows you to dash using a bonus action instead of an action.

## Description

Click the heels of your boots to gain speed and freedom of movement.

Your [movement speed](../../core-rules/resources.md) doubles, and enemies have [Disadvantage](../../core-rules/advantage.md) on [Opportunity Attacks](../passive/opportunity-attack.md) against you.

## Properties

- **Cost**: [Bonus Action](../../core-rules/resources.md)
- **Details**: Range: Self

## Technical details

UID

`Shout_BootsOfSpeed`

Spell flags

[IgnoreSilence](../../spells/technical/ignoresilence-spell-flag.md), [Invisible](../../spells/technical/invisible-spell-flag.md), NoCameraMove, [Stealth](../../spells/technical/stealth-spell-flag.md)

## Condition: Click Heels

**[Click Heels](../../conditions/click-heels-condition.md)**

- [Movement Speed](../../core-rules/resources.md) is doubled.
- Enemies have [Disadvantage](../../core-rules/advantage.md) on [Opportunity Attacks](../passive/opportunity-attack.md) against them.*[[See: Bugs](../../conditions/click-heels-condition.md)]*

## How to learn

Granted by items:

- [Boots of Speed](../../equipment/footwear/boots-of-speed.md)

## Notes

- Unlike [Dash](dash.md), using Click Heels more than once per round does not increase your movement further.

## Bugs

- Due to a scripting error, the [Disadvantage](../../core-rules/advantage.md) component of this effect actually applies to the [Reaction](../../core-rules/resources.md) attacks performed by the caster, rather than reaction attacks targeting the caster.

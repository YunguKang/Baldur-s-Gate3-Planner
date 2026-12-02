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

[IgnoreSilence](https://bg3.wiki/wiki/IgnoreSilence_(spell_flag)), [Invisible](https://bg3.wiki/wiki/Invisible_(spell_flag)), NoCameraMove, [Stealth](https://bg3.wiki/wiki/Stealth_(spell_flag))

## Condition: Click Heels

**[Click Heels](https://bg3.wiki/wiki/Click_Heels_(condition))**

- [Movement Speed](../../core-rules/resources.md) is doubled.
- Enemies have [Disadvantage](../../core-rules/advantage.md) on [Opportunity Attacks](../passive/opportunity-attack.md) against them.*[[See: Bugs](https://bg3.wiki/wiki/Click_Heels_(condition)#Bugs)]*

## How to learn

Granted by items:

- [Boots of Speed](../../equipment/footwear/boots-of-speed.md)

## Notes

- Unlike [Dash](dash.md), using Click Heels more than once per round does not increase your movement further.

## Bugs

- Due to a scripting error, the [Disadvantage](../../core-rules/advantage.md) component of this effect actually applies to the [Reaction](../../core-rules/resources.md) attacks performed by the caster, rather than reaction attacks targeting the caster.

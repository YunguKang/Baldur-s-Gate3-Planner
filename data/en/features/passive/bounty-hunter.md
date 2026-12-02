---
id: bounty-hunter
title_en: Bounty Hunter
section: features/passive
source_url: https://bg3.wiki/wiki/Bounty_Hunter
source_revision: 432136
source_lastmod: '2026-11-28T13:22:51Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Bugs
- Class features
- Passive features
uids:
- FavoredEnemy_BountyHunter
---

# Bounty Hunter

**Bounty Hunter** is a [Ranger](../../classes/ranger.md) passive effect of [Favoured Enemy](../other/favoured-enemy.md). Your mastery at hunting bounties shines through. You gain proficiency in Investigation and enemies have Disadvantage on their saving throw vs Ensnaring Strike.

## Description

Gain [Proficiency](../../core-rules/proficiency.md) in [Investigation](../../core-rules/skills/investigation.md). Creatures you hit with [Ensnaring Strike](../../spells/level-1/ensnaring-strike.md) (either ranged or melee) have [Disadvantage](../../core-rules/advantage.md) on their [Saving Throw](../../core-rules/saving-throws.md).

## Technical details

UID

`FavoredEnemy_BountyHunter`

Property flags: Highlighted

## How to learn

Classes:

- Class level 1: [Ranger](../../classes/ranger.md)

## Bugs

- Due to the `DisadvantageOnRestrained()` function, Bounty Hunter affects the same spells/effects that [Sharpened Snare](sharpened-snare.md) does.

---
id: distracting-strike-ranged
title_en: Distracting Strike (Ranged)
section: features/actions
source_url: https://bg3.wiki/wiki/Distracting_Strike_(Ranged)
source_revision: 448885
source_lastmod: '2026-11-28T13:25:06Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Weapon actions
- Ranged weapon attacks
- Actions
uids:
- Projectile_DistractingStrike
properties:
  Cost: Action
  Damage: Normal weapon damage + Superiority Die
  Details:
  - 'Ranged Weapon Attack Roll (On Miss: Does not spend Superiority Dice.)'
  - 'Range: Normal weapon range'
---

# Distracting Strike (Ranged)

> This article is about the ranged weapon action. For the melee version, see [Distracting Strike (Melee)](distracting-strike-melee.md). For the passive feature that grants both weapon actions, see [Distracting Strike](../passive/distracting-strike.md).

**Distracting Strike (Ranged)** is a [Battle Master](../../classes/subclasses/battle-master.md) weapon action. This combat manoeuvre allows the Battle Master to give allies advantage on their attack rolls against a target.

## Description

Distract the target, giving your allies [Advantage](../../core-rules/advantage.md) on their next attack roll against it.

## Properties

- **Cost**: [Action](../../core-rules/resources.md)
- **Damage**: Normal weapon damage+ [Superiority Die](https://bg3.wiki/wiki/Battlemaster#Superiority_dice)
- **Details**
  - Ranged Weapon [Attack Roll](../../core-rules/attacks.md) (On Miss: Does not spend [Superiority Dice](../other/superiority-die.md).)
  - Range: Normal weapon range

## At higher levels

At level 10 with [Improved Combat Superiority](../passive/improved-combat-superiority.md) the damage bonus increases from 1d8 to 1d10.

## Technical details

UID

`Projectile_DistractingStrike`

Spell flags

[HasHighGroundRangeExtension](../../spells/technical/hashighgroundrangeextension-spell-flag.md), [IsHarmful](../../spells/technical/isharmful-spell-flag.md), [RangeIgnoreVerticalThreshold](../../spells/technical/rangeignoreverticalthreshold-spell-flag.md)

## Condition: Distracted

**[Distracted](../../conditions/distracted.md)**

Duration: 1 turn

Not paying any attention to their surroundings.

The distractor's allies have [Advantage](../../core-rules/advantage.md) on their next Attack Roll against the creature.

## How to learn

Classes:

- Class level 3: [Battle Master](../../classes/subclasses/battle-master.md)

Granted by features:

- [Distracting Strike](../passive/distracting-strike.md)

## Notes

- If the next attack against the target involves multiple attack rolls at the same time (e.g. firing multiple beams from a single casting of [Scorching Ray](../../spells/level-2/scorching-ray.md) at the distracted target) advantage will be applied to *all* of them.

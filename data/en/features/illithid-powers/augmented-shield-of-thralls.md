---
id: augmented-shield-of-thralls
title_en: Augmented Shield of Thralls
section: features/illithid-powers
source_url: https://bg3.wiki/wiki/Augmented_Shield_of_Thralls
source_revision: 416185
source_lastmod: '2026-11-28T13:27:37Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Class actions
- Actions
- Illithid Powers
uids:
- Target_MF_ShieldOfThralls
properties:
  Cost: Action
  Details:
  - 'Range: 9 m (30 ft)'
  - 'Targets: 2 allies'
---

# Augmented Shield of Thralls

> This article is about the upgraded full-illithid power. For the base illitihid power, see [Shield of Thralls](shield-of-thralls.md).

**Augmented Shield of Thralls** is an action and [illithid power](illithid-powers.md) used by [Full-Illithids](https://bg3.wiki/wiki/Full-Illithid). When used, this ability applies the [Volatile Shield](https://bg3.wiki/wiki/Volatile_Shield) condition to the character or an ally, granting 25 [temporary hit points](https://bg3.wiki/wiki/Temporary_hit_points). If the hit points are removed by incoming damage, all nearby enemies must make an [Intelligence](../../core-rules/abilities/intelligence.md) [Saving Throw](../../core-rules/saving-throws.md) or be [Stunned](../../conditions/stunned.md) for 1 turn.

## Description

Conjure a volatile shield around yourself or an ally, granting the target 25 [temporary hit points](https://bg3.wiki/wiki/Temporary_hit_points).

If these temporary hit points are lost due to incoming damage, the shield bursts and [Stuns](../../conditions/stunned.md) nearby foes.

Can only have [temporary hit points](https://bg3.wiki/wiki/Temporary_hit_points) from one source.

## Properties

- **Cost**: [Action](../../core-rules/resources.md)
- **Details**
  - Range: 9 m (30 ft)
  - Targets: 2 allies

## Technical details

UID

`Target_MF_ShieldOfThralls`

Spell flags

DisableBlood, Wildshape

## Condition: Volatile Shield

**[Volatile Shield](https://bg3.wiki/wiki/Volatile_Shield)**

Duration: Until [long rest](../../core-rules/resting.md)

- Affected entity has been granted temporary hit points by an illithid. If these are removed by incoming damage, the shield bursts, possibly [Stunning](../../conditions/stunned.md) nearby foes.
- The shield only bursts after all temporary hit points have been removed. This also removes the condition.
- When the shield bursts, enemies within 9 m (30 ft) are [Stunned](../../conditions/stunned.md) for 1 turn, unless they succeed a [DC](../../core-rules/dice-rolls.md) 15 [Intelligence](../../core-rules/abilities/intelligence.md) [Saving Throw](../../core-rules/saving-throws.md).

## Condition: Stunned

**[Stunned](../../conditions/stunned.md)**

Duration: 1 turn

[INT](../../core-rules/abilities/intelligence.md) [Save](../../core-rules/saving-throws.md) ([DC](../../core-rules/dice-rolls.md) 15)

- Affected creatures cannot move or take [Actions](../../core-rules/resources.md), [Bonus Actions](../../core-rules/resources.md), or [Reactions](../../core-rules/resources.md).
- Affected creatures automatically fail [Strength](../../core-rules/abilities/strength.md) and [Dexterity](../../core-rules/abilities/dexterity.md) [Saving Throws](../../core-rules/saving-throws.md).
- Removed by [Freedom of Movement](../../spells/level-4/freedom-of-movement.md), [Greater Restoration](../../spells/level-5/greater-restoration.md), [Unshackling Strike](../actions/unshackling-strike.md).
- Attack Rolls against affected creatures have [Advantage](../../core-rules/advantage.md).
- Breaks [Concentration](../../core-rules/concentration.md) of target when applied

## How to learn

Used by creatures: [Full-Illithid](https://bg3.wiki/wiki/Full-Illithid)

## Notes

- Compared with the base [Shield of Thralls](shield-of-thralls.md), the upgraded version can target 2 allies at once, has no cooldown, and grants 25 instead of 10 temporary hit points.

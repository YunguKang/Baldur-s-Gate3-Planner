---
id: shield-of-thralls
title_en: Shield of Thralls
section: features/illithid-powers
source_url: https://bg3.wiki/wiki/Shield_of_Thralls
source_revision: 423148
source_lastmod: '2026-11-28T13:25:08Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Class actions
- Actions
- Bugs
- Illithid Powers
uids:
- Target_TAD_ShieldOfThralls
- Projectile_TAD_ShieldOfThralls_Explosion
properties:
  Cost: Action
  Details:
  - 'Range: 9 m (30 ft)'
  - 'Recharge: Short rest'
  - 'Duration: Until long rest'
---

# Shield of Thralls

> This article is about the base illithid power. For the upgraded full-illitihid power, see [Augmented Shield of Thralls](augmented-shield-of-thralls.md).

**Shield of Thralls** is an Action and [Illithid Power](https://bg3.wiki/wiki/Illithid_Power). When used, this ability grants a character 10 [temporary hit points](../../core-rules/hit-points.md). If the temporary hit points are lost, all nearby enemies may be [Stunned](../../conditions/stunned.md) for 1 turn.

## Description

Conjure a volatile shield around yourself or an ally, granting the target 10 [temporary hit points](../../core-rules/hit-points.md).

If these temporary hit points are lost due to incoming damage, the shield bursts, possibly [Stunning](../../conditions/stunned.md) nearby foes.

Can only have [temporary hit points](../../core-rules/hit-points.md) from one source.

## Properties

- **Cost**: [Action](../../core-rules/resources.md)
- **Details**
  - Range: 9 m (30 ft)
  - Recharge: [Short rest](../../core-rules/resting.md)
  - Duration: Until [long rest](../../core-rules/resting.md)

AoE: 3 m (10 ft) (Explosion radius)

## Technical details

UIDs

`Target_TAD_ShieldOfThralls`

Shield action

`Projectile_TAD_ShieldOfThralls_Explosion`

Explosion triggered when the shield is broken

Spell flags

DisableBlood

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

Other ways to learn:

- Unlock from the [illithid power](illithid-powers.md) skill tree with a [Mind Flayer Parasite Specimen](../../items/consumables/mind-flayer-parasite-specimen.md) after obtaining the following:
  - [Transfuse Health](transfuse-health.md)

## Bugs

- The short rest required between casts of Shield of Thralls can be circumvented by traveling in between [Act One](../../quests/acts/act-one.md) and [Act Two](../../quests/acts/act-two.md). This can allow multiple party members to start the day with Shield of Thralls active even if only one party member has access to the ability.
  - This can also be done in [Act Three](../../quests/acts/act-three.md), by traveling between locations that have loading zones. For example, traveling from [Rivington](../../locations/rivington.md), to a location in the [Lower City](../../locations/lower-city.md), and vice versa.

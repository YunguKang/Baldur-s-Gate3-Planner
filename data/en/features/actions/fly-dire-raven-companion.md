---
id: fly-dire-raven-companion
title_en: Fly (Dire Raven Companion)
section: features/actions
source_url: https://bg3.wiki/wiki/Fly_(Dire_Raven_Companion)
source_revision: 448613
source_lastmod: '2026-11-28T13:24:21Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Class actions
- Movement-expending actions
uids:
- Projectile_Fly_Darkness_Raven
properties:
  Cost: Movement Speed
  Details:
  - 'Range: 18 m (60 ft)'
  - 'AoE: 3 m (10 ft) Radius'
  - 'Creates Area: Darkness'
---

# Fly (Dire Raven Companion)

> See also: [Fly (disambiguation)](https://bg3.wiki/wiki/Fly_(disambiguation))

**Fly** is a unique movement action available to [Dire Raven Companions](dire-raven-companion.md). It is equivalent to the common [Fly](fly-class-action.md) action except it creates a lingering cloud of inky [darkness](../../core-rules/surfaces/darkness-cloud.md) when landing.

## Description

Fly to a target position and create a small cloud of [Darkness](../../core-rules/surfaces/darkness-cloud.md).

## Properties

- **Cost**: [Movement Speed](../../core-rules/resources.md)
- **Details**
  - Range: 18 m (60 ft)
  - AoE: 3 m (10 ft) Radius
  - Creates Area: Darkness

## Technical details

UID

`Projectile_Fly_Darkness_Raven`

Spell flags

CannotTargetCharacter, CannotTargetItems, [HasHighGroundRangeExtension](../../spells/technical/hashighgroundrangeextension-spell-flag.md), [IgnoreVisionBlock](../../spells/technical/ignorevisionblock-spell-flag.md), [Invisible](../../spells/technical/invisible-spell-flag.md), [IsJump](../../spells/technical/isjump-spell-flag.md), NoAOEDamageOnLand, [RangeIgnoreVerticalThreshold](../../spells/technical/rangeignoreverticalthreshold-spell-flag.md), [Stealth](../../spells/technical/stealth-spell-flag.md)

## Area: Darkness

**[Darkness](../../core-rules/surfaces/darkness-cloud.md)**Duration: 2 turnsAoE: 3 m (10 ft) Radius A shroud of magical darkness that Heavily Obscures and Blinds creatures within. Creatures cannot make ranged attacks into or out of the darkness. Type: [Cloud](../../core-rules/areas.md) Condition: Blinded **[Blinded](../../conditions/blinded.md)**Duration: Whilst on surface • Has [Disadvantage](../../core-rules/advantage.md) on [Attack Rolls](../../core-rules/attacks.md). Range of attacks and spells reduced to 3 m (10 ft).<br>• Attack Rolls against Blinded creatures have [Advantage](../../core-rules/advantage.md).

## How to learn

Classes:

- Class level 11: [Beast Master](../../classes/subclasses/beast-master.md)

Used by creatures: [Corvus Celer](../../creatures/corvus-celer.md)

## Notes

- As a free action, this can be repeatedly performed in a single turn as long as the raven still has movement left.
- Corvus Celer has [Raven Sight](../passive/raven-sight.md) which renders it immune to the blinding effects of the darkness cloud.

---
id: writhing-tide
title_en: Writhing Tide
section: features/actions
source_url: https://bg3.wiki/wiki/Writhing_Tide
source_revision: 425013
source_lastmod: '2026-11-28T13:28:46Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Class actions
- Bonus actions
- Patch 8 content
uids:
- Projectile_Fly_WrithingTide_Bee
- Projectile_Fly_WrithingTide_Jellyfish
- Projectile_Fly_WrithingTide_Moth
properties:
  Cost: Bonus Action + Writhing Current
  Details: 'Range: 9 m (30 ft)'
---

# Writhing Tide

**Writhing Tide** is a class action available to [Swarmkeepers](../../classes/subclasses/swarmkeeper.md) which lets them use their swarm to fly a short distance and hover to avoid ground-based hazards. This state lasts for 10 turns during which the Swarmkeeper can reuse this ability each turn without consuming additional resources.

## Description

Condense part of your swarm into a mass that lifts you up. Gain a flying speed of 9 m (30 ft) and become unaffected by surface effects.

## Properties

- **Cost**: [Bonus Action](../../core-rules/resources.md) + [Writhing Current](../other/writhing-current.md)
- **Details**: Range: 9 m (30 ft)

## At higher levels

At Level 7 you are granted 3 [Writhing Currents](../other/writhing-current.md).

At Level 9 this is increased to 4 [Writhing Currents](../other/writhing-current.md).

## Technical details

UIDs

`Projectile_Fly_WrithingTide_Bee`

`Projectile_Fly_WrithingTide_Jellyfish`

`Projectile_Fly_WrithingTide_Moth`

Spell flags

CannotTargetCharacter, CannotTargetItems, [HasHighGroundRangeExtension](../../spells/technical/hashighgroundrangeextension-spell-flag.md), [IgnoreVisionBlock](../../spells/technical/ignorevisionblock-spell-flag.md), [Invisible](../../spells/technical/invisible-spell-flag.md), [IsJump](../../spells/technical/isjump-spell-flag.md), NoAOEDamageOnLand, [RangeIgnoreVerticalThreshold](../../spells/technical/rangeignoreverticalthreshold-spell-flag.md), [Stealth](../../spells/technical/stealth-spell-flag.md)

## Condition: Writhing Tide

**[Writhing Tide](../../conditions/writhing-tide-condition.md)**

Duration: 10 turns

- Your swarm is protecting you from surface effects.

## How to learn

Classes:

- Class level 7: [Swarmkeeper](../../classes/subclasses/swarmkeeper.md)

## Notes

- This the only use for [Writhing Currents](../other/writhing-current.md) charges.

- The immunity to surface effects is not applied until *after* landing, so users are not protected from surface effects when they initially fly into them. However, once the [Writhing Tide](../../conditions/writhing-tide-condition.md) condition is active, it is safe to walk over or fly into such surfaces.

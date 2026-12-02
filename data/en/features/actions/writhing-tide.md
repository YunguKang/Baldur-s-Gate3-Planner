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

**Writhing Tide** is a class action available to [Swarmkeepers](https://bg3.wiki/wiki/Swarmkeeper) which lets them use their swarm to fly a short distance and hover to avoid ground-based hazards. This state lasts for 10 turns during which the Swarmkeeper can reuse this ability each turn without consuming additional resources.

## Description

Condense part of your swarm into a mass that lifts you up. Gain a flying speed of 9 m (30 ft) and become unaffected by surface effects.

## Properties

- **Cost**: [Bonus Action](https://bg3.wiki/wiki/Resources#Bonus_Action) + [Writhing Current](https://bg3.wiki/wiki/Writhing_Current)
- **Details**: Range: 9 m (30 ft)

## At higher levels

At Level 7 you are granted 3 [Writhing Currents](https://bg3.wiki/wiki/Writhing_Current).

At Level 9 this is increased to 4 [Writhing Currents](https://bg3.wiki/wiki/Writhing_Current).

## Technical details

UIDs

`Projectile_Fly_WrithingTide_Bee`

`Projectile_Fly_WrithingTide_Jellyfish`

`Projectile_Fly_WrithingTide_Moth`

Spell flags

CannotTargetCharacter, CannotTargetItems, [HasHighGroundRangeExtension](https://bg3.wiki/wiki/HasHighGroundRangeExtension_(spell_flag)), [IgnoreVisionBlock](https://bg3.wiki/wiki/IgnoreVisionBlock_(spell_flag)), [Invisible](https://bg3.wiki/wiki/Invisible_(spell_flag)), [IsJump](https://bg3.wiki/wiki/IsJump_(spell_flag)), NoAOEDamageOnLand, [RangeIgnoreVerticalThreshold](https://bg3.wiki/wiki/RangeIgnoreVerticalThreshold_(spell_flag)), [Stealth](https://bg3.wiki/wiki/Stealth_(spell_flag))

## Condition: Writhing Tide

**[Writhing Tide](https://bg3.wiki/wiki/Writhing_Tide_(condition))**

Duration: 10 turns

- Your swarm is protecting you from surface effects.

## How to learn

Classes:

- Class level 7: [Swarmkeeper](https://bg3.wiki/wiki/Swarmkeeper)

## Notes

- This the only use for [Writhing Currents](https://bg3.wiki/wiki/Writhing_Current) charges.

- The immunity to surface effects is not applied until *after* landing, so users are not protected from surface effects when they initially fly into them. However, once the [Writhing Tide](https://bg3.wiki/wiki/Writhing_Tide_(condition)) condition is active, it is safe to walk over or fly into such surfaces.

---
id: fog
title_en: Fog
section: core-rules/surfaces
source_url: https://bg3.wiki/wiki/Fog
source_revision: 448581
source_lastmod: '2026-11-26T20:58:19Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Clouds
- Areas
---

# Fog

> See also: [Fog Cloud](../../spells/level-1/fog-cloud.md)

**Fog** is a [cloud](https://bg3.wiki/wiki/Cloud) that blinds and obscures creatures within, and blocks sight, blocking NPC sight cones and preventing attacks and spells which require sight.

## Description

Heavily Obscures and Blinds creatures within.

## Properties

- Type: [Cloud](../areas.md)

## Condition: Blinded

**[Blinded](../../conditions/blinded.md)**

Duration: Whilst on surface

- Has [Disadvantage](../advantage.md) on [Attack Rolls](../attacks.md). Range of attacks and spells reduced to 3 m (10 ft).
- Attack Rolls against Blinded creatures have [Advantage](../advantage.md).

## Creation

This area can be created by the following:

### Items

- [Cloak of Cunning Brume](../../equipment/cloaks/cloak-of-cunning-brume.md)
- [Hammergrim Mist Amulet](../../equipment/amulets/hammergrim-mist-amulet.md)

### Spells and actions

- [Fog Cloud](../../spells/level-1/fog-cloud.md)
- [Wild Magic: Fog](../../features/actions/wild-magic-fog.md)

## Notes

- There is a known bug regarding the `IgnoreSurfaceCover` internal boost which manifests with **Fog**. Specifically, if a surface has the property `CanSeeThrough = false` but `CanShootThrough = true` (like [Fog Cloud](../../spells/level-1/fog-cloud.md)), *any* active `IgnoreSurfaceCover` boost allows a creature to see through it. Conversely, if `CanShootThrough = false` (like [Darkness](../../spells/level-2/darkness.md)), the creature must have the specific `IgnoreSurfaceCover(SurfaceDarknessCloud)` boost to see through it. The result is that features which grant sight through Magical Darkness (e.g., [Devil's Sight](../../features/passive/devils-sight.md)) implicitly grant sight through Fog, but Fog-specific protections do not work against Darkness.

- The [Sight mechanics](../sight-mechanics.md) page explains this bug in further detail.

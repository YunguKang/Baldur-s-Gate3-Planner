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

> See also: [Fog Cloud](https://bg3.wiki/wiki/Fog_Cloud)

**Fog** is a [cloud](https://bg3.wiki/wiki/Cloud) that blinds and obscures creatures within, and blocks sight, blocking NPC sight cones and preventing attacks and spells which require sight.

## Description

Heavily Obscures and Blinds creatures within.

## Properties

- Type: [Cloud](https://bg3.wiki/wiki/Area#Cloud)

## Condition: Blinded

**[Blinded](https://bg3.wiki/wiki/Blinded)**

Duration: Whilst on surface

- Has [Disadvantage](https://bg3.wiki/wiki/Disadvantage) on [Attack Rolls](https://bg3.wiki/wiki/Attack_Roll). Range of attacks and spells reduced to 3 m (10 ft).
- Attack Rolls against Blinded creatures have [Advantage](https://bg3.wiki/wiki/Advantage).

## Creation

This area can be created by the following:

### Items

- [Cloak of Cunning Brume](https://bg3.wiki/wiki/Cloak_of_Cunning_Brume)
- [Hammergrim Mist Amulet](https://bg3.wiki/wiki/Hammergrim_Mist_Amulet)

### Spells and actions

- [Fog Cloud](https://bg3.wiki/wiki/Fog_Cloud)
- [Wild Magic: Fog](https://bg3.wiki/wiki/Wild_Magic:_Fog)

## Notes

- There is a known bug regarding the `IgnoreSurfaceCover` internal boost which manifests with **Fog**. Specifically, if a surface has the property `CanSeeThrough = false` but `CanShootThrough = true` (like [Fog Cloud](https://bg3.wiki/wiki/Fog_Cloud)), *any* active `IgnoreSurfaceCover` boost allows a creature to see through it. Conversely, if `CanShootThrough = false` (like [Darkness](https://bg3.wiki/wiki/Darkness)), the creature must have the specific `IgnoreSurfaceCover(SurfaceDarknessCloud)` boost to see through it. The result is that features which grant sight through Magical Darkness (e.g., [Devil's Sight](https://bg3.wiki/wiki/Devil%27s_Sight)) implicitly grant sight through Fog, but Fog-specific protections do not work against Darkness.

- The [Sight mechanics](https://bg3.wiki/wiki/Sight_mechanics) page explains this bug in further detail.

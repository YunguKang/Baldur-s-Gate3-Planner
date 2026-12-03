---
id: lava
title_en: Lava
section: core-rules/surfaces
source_url: https://bg3.wiki/wiki/Lava
source_revision: 371593
source_lastmod: '2026-11-22T06:48:02Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Surfaces
- Areas
---

# Lava

**Lava** is an [area](../areas.md). Characters passing through lava are slowed and receive massive fire damage per turn.

## Description

Deals 10d6 [Fire](../damage-types/fire.md) damage per turn.

## Properties

- Type: [Surface](../areas.md)

## Condition: Melting

**[Melting](../../conditions/melting.md)**

Duration: Whilst on surface

- Takes 10d6 [Fire](../damage-types/fire.md) damage per turn.

## Condition: Difficult Terrain: Lava

**[Difficult Terrain: Lava](../../conditions/difficult-terrain-lava.md)**

Duration: Whilst on surface

- [Movement speed](../resources.md) halved.

## Creation

This area can be created by the following:

### Spells and actions

- [Create Lava](../../features/actions/create-lava.md)

## Notes

- NPCs that die from [Melting](../../conditions/melting.md) *burn to ash* and:
  - can no longer be targeted by [Speak with Dead](../../spells/level-3/speak-with-dead.md)
  - gain a charred appearance offset with patches of glowing orange when inspected
  - may lose certain items
    - Most notably [Nere's Head](../../items/other/neres-head.md) becomes unavailable if he burns to ash by melting, failing [Deliver Nere's Head](../../quests/deliver-neres-head.md)
- Characters do not burn to ash if they:
  - are a party member
  - die from damage other than [fire](../damage-types/fire.md) while standing in lava
  - are displaced into lava through certain mechanisms and die immediately from the damage taken (i.e. on the displacer's turn). The key factor appears to be that "killed while downed" overrides burning to ash. A non-exhaustive list includes:
    - being [Thrown](../../features/actions/throw.md) **does not** trigger burning to ash. Neither does [Telekinesis](../../spells/level-5/telekinesis.md).
    - being [Shoved](../../features/actions/shove.md) **does** trigger burning to ash, as do [Boot of the Giants](../../features/actions/boot-of-the-giants.md) and [Mobile Flourish (Ranged)](../../features/actions/mobile-flourish-ranged.md)
    - displacement methods that would otherwise trigger burning to ash do not do so if the target is already [Prone](../../conditions/prone.md)

---
id: kobold-hole
title_en: Kobold Hole
section: world
source_url: https://bg3.wiki/wiki/Kobold_Hole
source_revision: 430846
source_lastmod: '2026-11-16T21:50:57Z'
retrieved: '2026-12-03'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Environmental object pages with no stats
- Environmental object pages with no treasure
- Environmental object pages with no model
- Resistant to all Slashing
- Resistant to all Piercing
- Resistant to all Acid
- Immune to all Necrotic
- Resistant to all Fire
- Resistant to all Lightning
- Resistant to all Cold
- Immune to all Psychic
- Immune to all Poison
- Immune to all Radiant
- Resistant to all Force
- Environmental objects
---

# Kobold Hole

## Kobold Hole

- In-game
- Portrait

### Type

[Environmental object](../core-rules/environmental-object.md)

## Stats

### HP

26

## Technical

### UID

`PUZ_LOW_KoboldHole`

### UUID

`7ba0e6a8-257e-4dcf-85cc-72ed67ab62de`

## Variant 1

### UID

`PUZ_LOW_KoboldHoleItem`

### UUID

`09a68c0c-7f97-4e5d-8675-7dc061a583e9`

**Kobold Hole** is a special combat entity that spawns Kobolds ([Inventors](../creatures/kobold-inventor.md), [Scouts](../creatures/kobold-scout.md), and regular Kobolds) for 5 turns.

## Involvement

Kobold Holes are only found if the party enters combat with [Bugthimble](../creatures/bugthimble.md). He calls his friends, using the kobold holes.

## Combat

Spawns a Kobold every turn, for 5 turns, provided the hole is not blocked. If an object of sufficient weight is standing on top of the hole, it receives the [Blocked Warrens](../conditions/blocked-warrens.md) condition. Otherwise it receives the [Open Warrens](../conditions/open-warrens.md) condition, signifying it will spawn a kobold.

Kobold holes can be targeted by attacks; damage of 26 or more permanently closes and destroys them.

## Related locations

- [Graveyard (Lower City)](../locations/graveyard-lower-city.md)

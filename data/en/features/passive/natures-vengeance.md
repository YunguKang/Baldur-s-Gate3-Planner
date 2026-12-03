---
id: natures-vengeance
title_en: Nature's Vengeance
section: features/passive
source_url: https://bg3.wiki/wiki/Nature's_Vengeance
source_revision: 432913
source_lastmod: '2026-11-28T13:24:53Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Passive item features
- Passive features
uids:
- UNI_MartyrAmulet_Passive
---

# Nature's Vengeance

**Nature's Vengeance** is a passive feature which inflicts extra conditions based on the type of surface the wearer is standing on.

## Description

When the wearer stands on certain surfaces and casts a spell that deals damage, the target also suffers the surface's effects.

Qualifying surfaces are [Fire](../../core-rules/surfaces/fire-surface.md), [Acid](../../core-rules/surfaces/acid-surface.md), [Caustic Brine](../../core-rules/surfaces/caustic-brine.md), and [Simple Toxin](../../core-rules/surfaces/simple-toxin-surface.md).

## Technical details

UID

`UNI_MartyrAmulet_Passive`

Stats functor context: `OnDamage`

## Condition: Burning

**[Burning](../../conditions/burning.md)**

Duration: 2 turns

- Takes 1d4 [Fire](../../core-rules/damage-types/fire.md) damage per turn.

## Condition: Caustic Brine

**[Caustic Brine](../../conditions/caustic-brine-condition.md)**

Duration: 2 turns

- Takes 1d4 [Acid](../../core-rules/damage-types/acid.md) damage per turn.

## Condition: Poisoned

**[Poisoned](../../conditions/poisoned.md)**

Duration: 2 turns

- Suffers [Disadvantage](../../core-rules/advantage.md) on [Attack Rolls](../../core-rules/attacks.md) and [Ability Checks](../../core-rules/abilities.md).

## Condition: Acid

**[Acid](../../conditions/acid-condition.md)**

Duration: 2 turns

- Reduces [Armour Class](../../core-rules/armour-class.md) by 2.

## How to learn

Granted by the equipment:

- [Amulet of Elemental Torment](../../equipment/amulets/amulet-of-elemental-torment.md)

## Notes

- The surface effects applied by Nature's Vengeance are:
  - [Fire](../../core-rules/surfaces/fire-surface.md): Apply [Burning](../../conditions/burning.md) for 2 turns. Deals the first tick of 1d4 [Fire](../../core-rules/damage-types/fire.md) damage immediately.
  - [Caustic Brine](../../core-rules/surfaces/caustic-brine.md): Apply [Caustic Brine](../../conditions/caustic-brine-condition.md) for 2 turns. Deals the first tick of 1d4 [Acid](../../core-rules/damage-types/acid.md) damage immediately.
  - [Simple Toxin](../../core-rules/surfaces/simple-toxin-surface.md): Apply [Poisoned](../../conditions/poisoned.md) for 2 turns.
  - [Acid](../../core-rules/surfaces/acid-surface.md): Apply [Acid](../../conditions/acid-condition.md) for 2 turns.
- Nature's Vengeance does not work with any other surfaces. This includes the other basic elemental surfaces like [Ice](../../core-rules/surfaces/ice.md) surfaces or [Electrified Water](../../core-rules/surfaces/electrified-water.md) surfaces.
- Valid poison surfaces can be created by breaking [Simple Toxin](../../items/consumables/simple-toxin.md) vials or with [Chromatic Orb](../../spells/level-1/chromatic-orb.md). Surfaces created by breaking stronger poisons like [Serpent Fang Toxin](../../items/consumables/serpent-fang-toxin.md) are different and do not work.

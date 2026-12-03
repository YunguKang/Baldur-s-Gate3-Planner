---
id: ice
title_en: Ice
section: core-rules/surfaces
source_url: https://bg3.wiki/wiki/Ice
source_revision: 439852
source_lastmod: '2026-11-22T06:48:02Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Surfaces
- Areas
---

# Ice

> This article is about the slippery ice surface. For other uses, see [Ice (disambiguation)](https://bg3.wiki/wiki/Ice_(disambiguation)).

**Ice** is a type of [area](../areas.md). Created in numerous ways, it can knock [Prone](../../conditions/prone.md) anyone who travels over it.

## Description

Difficult terrain - [movement speed](../resources.md) is halved and creatures may fall Prone.

## Properties

- Type: [Surface](../areas.md)

## Condition: Prone

**[Prone](../../conditions/prone.md)**

Duration: 1 turn

[DEX](../abilities/dexterity.md) [Save](../saving-throws.md) ([Spell save DC](../dice-rolls.md))

- Can't move or take [Actions](../resources.md), [Bonus Actions](../resources.md), or [Reactions](../resources.md), and has [Disadvantage](../advantage.md) on [Strength](../abilities/strength.md) and [Dexterity](../abilities/dexterity.md) [Saving Throws](../saving-throws.md).
- Attacks against a Prone creature have [Advantage](../advantage.md) if they're made within 3 m (10 ft) of the creature.
- A Prone creature must spend half its [Movement Speed](../resources.md) to stand up.
- Falling Prone immediately ends [Concentration](../concentration.md).
- If a creatures falls Prone on its turn, the turn immediately ends.

## Condition: Difficult Terrain

**[Difficult Terrain](../../conditions/difficult-terrain.md)**

Duration: Whilst on surface

- [Movement Speed](../resources.md) halved

## Creation

This area can be created by the following:

### Items

- [Snowburst Ring](../../equipment/rings/snowburst-ring.md)
- [Arrow of Ice](../../items/consumables/arrow-of-ice.md)

### Spells and actions

- [Blade of Rime](../../features/actions/blade-of-rime.md)
- [Chromatic Orb: Cold](../../spells/level-1/chromatic-orb-cold.md)
- [Death Burst (Cold)](../../features/actions/death-burst-cold.md)
- [Explosive Icicle](../../features/actions/explosive-icicle.md)
- [Ice Knife](../../spells/level-1/ice-knife.md)
- [Ice Storm](../../spells/level-4/ice-storm.md)
- [Icy Regurgitation](../../features/actions/icy-regurgitation.md)
- [Magic Allergy: Ice Bloom](../../features/actions/magic-allergy-ice-bloom.md)
- [Otiluke's Freezing Sphere (Launch)](../../spells/level-6/otilukes-freezing-sphere-launch.md)
- [Sleet Storm](../../spells/level-3/sleet-storm.md)
- [Sphere of Elemental Balance: Cold](../../features/actions/sphere-of-elemental-balance-cold.md)

## Interactions

- Ice can be formed when many "wet" surfaces are exposed to [Cold](../damage-types/cold.md) damage. Ice formed this way lasts for 2 turns and melts into water afterwards. These surfaces include:
  - [Blood](blood-surface.md)
  - [Water](water-surface.md)
  - [Alcohol](alcohol-surface.md)
  - [Acid](acid-surface.md)
  - [Simple Toxin](simple-toxin-surface.md) and other coatings
- Ice melts into [Water](water-surface.md) when exposed to [Fire](../damage-types/fire.md) damage.
- Ice surfaces created (by any method) on top of existing surfaces behave differently from those made on normal ground. Ice surfaces on normal ground instantly trigger a saving throw to fall Prone on creation, while those made on other surfaces do not.
  - [Blood](blood-surface.md) surfaces are produced by most instances of [physical damage](https://bg3.wiki/wiki/Physical_damage), so to ensure that creatures make an initial save to fall Prone when creating an ice surface beneath them, avoid dealing physical damage.

## Notes

- When an ice surface is made through converting another surface with [Cold](../damage-types/cold.md) damage or by the [Snowburst Ring](../../equipment/rings/snowburst-ring.md), it uses the attacker's [spell save DC](../dice-rolls.md) (i.e., the spell save DC of their newest class). When created by a spell, it uses the spell save DC of the class to which the spell belongs (i.e., Intelligence-based spells use Intelligence for the spell save DC). The exception is [Sleet Storm](../../spells/level-3/sleet-storm.md), which always uses the spell save DC of the caster's newest class.
- A creature slipping on an ice surface attributes the source of the Prone condition to the character that formed the ice surface. This can trigger the [Boots of Stormy Clamour](../../equipment/footwear/boots-of-stormy-clamour.md) and similar effects.
- The [Arrow of Ice](../../items/consumables/arrow-of-ice.md) uses a fixed DC 12 save to avoid becoming Prone for any creature in range of the *initial* hit. This is a different save from the Dexterity save of the ice surface left behind afterwards, which behaves as a non-spell-created ice surface and uses the spell save DC of the attacker's newest class.
- If a creature succeeds on the saving throw to fall Prone, it can walk up to 4 m (13 ft) before triggering the next saving throw.
- If an ice surface is created on top of another surface, the first saving throw is only triggered after more than 1 m (3 ft) of movement.

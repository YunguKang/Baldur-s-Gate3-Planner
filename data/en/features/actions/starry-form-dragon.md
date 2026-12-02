---
id: starry-form-dragon
title_en: 'Starry Form: Dragon'
section: features/actions
source_url: https://bg3.wiki/wiki/Starry_Form:_Dragon
source_revision: 448333
source_lastmod: '2026-11-28T13:28:47Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Class actions
- Bonus actions
- Wild Shape actions
- Bugs
- Patch 8 content
uids:
- Shout_Wildshape_Star_Dragon
properties:
  Cost: Bonus Action + Wild Shape Charge
  Details:
  - 'Range: Self'
  - 'Duration: Until long rest'
---

# Starry Form: Dragon

**Starry Form: Dragon** is a bonus action available to [Circle of the Stars](../../classes/subclasses/circle-of-the-stars.md) druids. It lets them enter a [Starry Form](../passive/starry-form.md) where they gain a radiant breath attack and significant bonus to [concentration](../../core-rules/concentration.md) saving throws. At higher levels, druids in this form additionally gain the ability to hover and fly.

## Description

A constellation of a wise dragon appears on you. When you make a [Saving Throw](../../core-rules/saving-throws.md) to maintain [Concentration](../../core-rules/concentration.md) on a spell, a roll result of 9 or lower is considered a 10.

As a [Bonus Action](../../core-rules/resources.md) while in this Starry Form, you can cast [Dazzling Breath](https://bg3.wiki/wiki/Dazzling_Breath).

## Properties

- **Cost**: [Bonus Action](../../core-rules/resources.md) + [Wild Shape Charge](../other/wild-shape-charge.md)
- **Details**
  - Range: Self
  - Duration: Until [long rest](../../core-rules/resting.md)

## At higher levels

- At level 2, Dazzling Breath does 2d6 + [Spellcasting modifier](../../spells/spells.md) [Radiant](../../core-rules/damage-types/radiant.md) damage.
- At level 5, Dazzling Breath does 3d6 + [Spellcasting modifier](../../spells/spells.md) [Radiant](../../core-rules/damage-types/radiant.md) damage.
- At level 10, [Twinkling Constellations](../passive/twinkling-constellations.md) upgrades this form with the ability to hover and [Fly](https://bg3.wiki/wiki/Fly_(Starry_Form)). Dazzling Breath does 4d6 + [Spellcasting modifier](../../spells/spells.md) [Radiant](../../core-rules/damage-types/radiant.md) damage.

## Technical details

UID

`Shout_Wildshape_Star_Dragon`

Spell flags

[HasSomaticComponent](https://bg3.wiki/wiki/HasSomaticComponent_(spell_flag)), UnavailableInDialogs, Wildshape

## Grants:

- [Dazzling Breath](https://bg3.wiki/wiki/Dazzling_Breath)
- [Fly (Starry Form)](https://bg3.wiki/wiki/Fly_(Starry_Form))

## Condition: Starry Form: Dragon

**[Starry Form: Dragon](https://bg3.wiki/wiki/Starry_Form:_Dragon_(condition))**

Duration: Until [long rest](../../core-rules/resting.md)

- In Starry Form. When you make a [Saving Throw](../../core-rules/saving-throws.md) to maintain [Concentration](../../core-rules/concentration.md) on a spell, a roll result of 9 or lower is considered a 10.
- As a Bonus Action while in this Starry Form, you can cast [Dazzling Breath](https://bg3.wiki/wiki/Dazzling_Breath).

## How to learn

Classes:

- Class level 2: [Circle of the Stars](../../classes/subclasses/circle-of-the-stars.md)

This spell is a variation of:<br>[Starry Form](../passive/starry-form.md)

## Notes

- This action is listed in the [Wild Shape](wild-shape.md) container action along with the normal Wild Shape forms.
- The level 10 upgrade makes the druid 'hover' while in dragon form. This grants immunity to all [surface effects](../../core-rules/surfaces/surfaces.md) and [fall damage](https://bg3.wiki/wiki/Fall_damage); however, the character still uses normal walking animations and does not visually appear to be hovering. This effect is equivalent to the surface immunity provided by a [Swarmkeeper's](../../classes/subclasses/swarmkeeper.md) [Writhing Tide](writhing-tide.md).
- Note that scripted cutscenes and conversations before combat automatically dismiss Wild Shape (e.g., the conversations before the battle of [raiding the Emerald Grove](../../quests/raid-the-emerald-grove.md)). This could seriously sabotage the fight once combat starts if the player character is unaware.[*verify*]

## Bugs

- After taking this action, characters receive both a [condition](../../core-rules/conditions.md) and a [passive](https://bg3.wiki/wiki/Passive) with the same name, 'Starry Form: Dragon', yet they have different descriptions. Starry Form: Dragon only affects [concentration saving throws](../../core-rules/concentration.md) and does not affect any [ability checks](../../core-rules/abilities.md) or other [Constitution](../../core-rules/abilities/constitution.md) [Saving Throws](../../core-rules/saving-throws.md) despite the passive stating otherwise:

> *When you make Intelligence or Wisdom Checks or Constitution Saving Throws, you can replace rolls of 9 or lower with a 10.*

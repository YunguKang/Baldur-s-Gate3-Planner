---
id: freedom-of-movement
title_en: Freedom of Movement
section: spells/level-4
source_url: https://bg3.wiki/wiki/Freedom_of_Movement
source_revision: 379132
source_lastmod: '2026-11-28T13:23:56Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Spells that last until long rest
- Spells
- Level 4 Spells
- Abjuration spells
- Actions
- Bugs
uids:
- Target_FreedomOfMovement
properties:
  Cost: Action + Level 4 Spell Slot
  Details: 'Melee: 1.5 m (5 ft)'
---

# Freedom of Movement

**Freedom of Movement** is a [level 4 abjuration spell](../spells.md). It allows spellcasters to imbue an ally with the ability to avoid some slowing effects.

## Description

Snap an ally out of any [Stun](../../conditions/stunned.md). [Difficult Terrain](../../conditions/difficult-terrain.md) can't slow them down, and they can't be magically [Paralysed](../../conditions/paralysed.md) or [Restrained](../../conditions/restrained.md).

If the target is restrained by non-magical means, it can spend 1.5 m (5 ft) of [Movement](../../core-rules/resources.md) to free itself.

## Properties

- **Cost**: [Action](../../core-rules/resources.md) + [Level 4 Spell Slot](../spells.md)
- **Details**: Melee: 1.5 m (5 ft)

## At higher levels

Casting this spell at a higher level grants no additional benefit.

## Technical details

UID

`Target_FreedomOfMovement`

Spell flags

[HasSomaticComponent](https://bg3.wiki/wiki/HasSomaticComponent_(spell_flag)), [HasVerbalComponent](https://bg3.wiki/wiki/HasVerbalComponent_(spell_flag)), [IsMelee](https://bg3.wiki/wiki/IsMelee_(spell_flag)), [IsSpell](https://bg3.wiki/wiki/IsSpell_(spell_flag))

## Condition: Freedom of Movement

**[Freedom of Movement](../../conditions/freedom-of-movement-condition.md)**

Duration: Until [long rest](../../core-rules/resting.md)

- The affected creature's [Movement Speed](../../core-rules/resources.md) cannot be reduced by [Difficult Terrain](../../conditions/technical/difficult-terrain-status-group.md), spells or magical effects.
- The affected creature cannot be [Paralyzed](../../conditions/technical/paralyzed-status-group.md) or [Restrained](../../conditions/technical/restrained-status-group.md).

## How to learn

Classes:

- Class level 7: [Bard](../../classes/bard.md), [Cleric](../../classes/cleric.md), [Druid](../../classes/druid.md), [War Domain](../../classes/subclasses/war-domain.md) (Domain Spell), [Tempest Domain](../../classes/subclasses/tempest-domain.md) (Domain Spell), and [Circle of the Land](../../classes/subclasses/circle-of-the-land.md) (Coast or Grassland)

## Notes

- Freedom of Movement only ignores the additional movement cost of [Difficult Terrain](../../conditions/difficult-terrain.md). Secondary effects of terrain (such as falling [Prone](../../conditions/prone.md) on an [Ice](../../core-rules/surfaces/ice.md) surface or taking [Lightning](../../core-rules/damage-types/lightning.md) damage on an [Electrified Water](../../core-rules/surfaces/electrified-water.md) surface) can still affect a party member who has Freedom of Movement.
- If cast by a [Cleric](../../classes/cleric.md) or [Druid](../../classes/druid.md) who does not have Freedom of Movement as a Domain/Circle Spell, this spell must remain [Prepared](../spells.md). Removing this spell from the caster's Prepared Spells list removes the buff from all party members whom the caster applied it to.

## Bugs

- Despite the description, there is no differentiation between magical and non-magical sources of [Paralysed](../../conditions/paralysed.md) or [Restrained](../../conditions/restrained.md) (all are removed/prevented), nor is there any function which allows an affected creature to spend 1.5 m (5 ft) of Movement to free itself from any effects.
- Ineffective against [Maimed](../../conditions/maimed.md).

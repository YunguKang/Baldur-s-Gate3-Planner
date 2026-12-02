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

**Freedom of Movement** is a [level 4 abjuration spell](https://bg3.wiki/wiki/Spells). It allows spellcasters to imbue an ally with the ability to avoid some slowing effects.

## Description

Snap an ally out of any [Stun](https://bg3.wiki/wiki/Stunned). [Difficult Terrain](https://bg3.wiki/wiki/Difficult_Terrain) can't slow them down, and they can't be magically [Paralysed](https://bg3.wiki/wiki/Paralysed) or [Restrained](https://bg3.wiki/wiki/Restrained).

If the target is restrained by non-magical means, it can spend 1.5 m (5 ft) of [Movement](https://bg3.wiki/wiki/Movement_Speed) to free itself.

## Properties

- **Cost**: [Action](https://bg3.wiki/wiki/Resources#Action) + [Level 4 Spell Slot](https://bg3.wiki/wiki/Spells#Spell_slots)
- **Details**: Melee: 1.5 m (5 ft)

## At higher levels

Casting this spell at a higher level grants no additional benefit.

## Technical details

UID

`Target_FreedomOfMovement`

Spell flags

[HasSomaticComponent](https://bg3.wiki/wiki/HasSomaticComponent_(spell_flag)), [HasVerbalComponent](https://bg3.wiki/wiki/HasVerbalComponent_(spell_flag)), [IsMelee](https://bg3.wiki/wiki/IsMelee_(spell_flag)), [IsSpell](https://bg3.wiki/wiki/IsSpell_(spell_flag))

## Condition: Freedom of Movement

**[Freedom of Movement](https://bg3.wiki/wiki/Freedom_of_Movement_(condition))**

Duration: Until [long rest](https://bg3.wiki/wiki/Long_rest)

- The affected creature's [Movement Speed](https://bg3.wiki/wiki/Movement_Speed) cannot be reduced by [Difficult Terrain](https://bg3.wiki/wiki/Difficult_Terrain_(status_group)), spells or magical effects.
- The affected creature cannot be [Paralyzed](https://bg3.wiki/wiki/Paralyzed_(status_group)) or [Restrained](https://bg3.wiki/wiki/Restrained_(status_group)).

## How to learn

Classes:

- Class level 7: [Bard](https://bg3.wiki/wiki/Bard), [Cleric](https://bg3.wiki/wiki/Cleric), [Druid](https://bg3.wiki/wiki/Druid), [War Domain](https://bg3.wiki/wiki/War_Domain) (Domain Spell), [Tempest Domain](https://bg3.wiki/wiki/Tempest_Domain) (Domain Spell), and [Circle of the Land](https://bg3.wiki/wiki/Circle_of_the_Land) (Coast or Grassland)

## Notes

- Freedom of Movement only ignores the additional movement cost of [Difficult Terrain](https://bg3.wiki/wiki/Difficult_Terrain). Secondary effects of terrain (such as falling [Prone](https://bg3.wiki/wiki/Prone) on an [Ice](https://bg3.wiki/wiki/Ice) surface or taking [Lightning](https://bg3.wiki/wiki/Lightning) damage on an [Electrified Water](https://bg3.wiki/wiki/Electrified_Water) surface) can still affect a party member who has Freedom of Movement.
- If cast by a [Cleric](https://bg3.wiki/wiki/Cleric) or [Druid](https://bg3.wiki/wiki/Druid) who does not have Freedom of Movement as a Domain/Circle Spell, this spell must remain [Prepared](https://bg3.wiki/wiki/Spells#Prepared_Spells). Removing this spell from the caster's Prepared Spells list removes the buff from all party members whom the caster applied it to.

## Bugs

- Despite the description, there is no differentiation between magical and non-magical sources of [Paralysed](https://bg3.wiki/wiki/Paralysed) or [Restrained](https://bg3.wiki/wiki/Restrained) (all are removed/prevented), nor is there any function which allows an affected creature to spend 1.5 m (5 ft) of Movement to free itself from any effects.
- Ineffective against [Maimed](https://bg3.wiki/wiki/Maimed).

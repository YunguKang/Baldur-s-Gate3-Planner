---
id: mapped-terror-betrayal
title_en: 'Mapped Terror: Betrayal'
section: spells/level-4
source_url: https://bg3.wiki/wiki/Mapped_Terror:_Betrayal
source_revision: 420802
source_lastmod: '2026-11-28T13:27:45Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Spells
- Level 4 Spells
- Illusion spells
- Wisdom saving throws
- Actions
uids:
- Target_LOW_HouseOfGrief_ExploitFear_Betrayal
properties:
  Cost: Action + Level 4 Spell Slot
  Details:
  - WIS Save
  - 'Range: 18 m (60 ft)'
  - 'AoE: 18 m (60 ft) Radius'
  - 'Recharge: Per turn'
---

# Mapped Terror: Betrayal

> For other versions of Mapped Terror, see [Mapped Terror (disambiguation)](https://bg3.wiki/wiki/Mapped_Terror_(disambiguation)).

**Mapped Terror: Betrayal** is a [level 4 illusion spell](https://bg3.wiki/wiki/Spells). This spell dominates a target and then frightens their ally with the inexorable terror of betrayal. It cannot be learned by party members.

## Description

Exploit the target's mapped fear to [Frighten](https://bg3.wiki/wiki/Frightened) it and [Dominate](https://bg3.wiki/wiki/Dominated) one of its allies.

## Properties

- **Cost**: [Action](https://bg3.wiki/wiki/Resources#Action) + [Level 4 Spell Slot](https://bg3.wiki/wiki/Spells#Spell_slots)
- **Details**
  - [WIS](https://bg3.wiki/wiki/Wisdom) [Save](https://bg3.wiki/wiki/Saving_throws)
  - Range: 18 m (60 ft)
  - AoE: 18 m (60 ft) Radius
  - Recharge: Per turn

## At higher levels

Casting this spell at a higher level grants no additional benefit.

## Technical details

UID

`Target_LOW_HouseOfGrief_ExploitFear_Betrayal`

Spell flags

[HasSomaticComponent](https://bg3.wiki/wiki/HasSomaticComponent_(spell_flag)), [HasVerbalComponent](https://bg3.wiki/wiki/HasVerbalComponent_(spell_flag)), [IsEnemySpell](https://bg3.wiki/wiki/IsEnemySpell_(spell_flag)), [IsHarmful](https://bg3.wiki/wiki/IsHarmful_(spell_flag))

## Condition: Frightened

**[Frightened](https://bg3.wiki/wiki/Frightened)**

Duration: 2 turns

[WIS](https://bg3.wiki/wiki/Wisdom) [Save](https://bg3.wiki/wiki/Saving_throws) ([DC](https://bg3.wiki/wiki/DC) 16)

- Cannot move. Frightened entities also have [Disadvantage](https://bg3.wiki/wiki/Disadvantage) on [Ability Checks](https://bg3.wiki/wiki/Ability_Check) and [Attack Rolls](https://bg3.wiki/wiki/Attack_Roll).

## Condition: Dominated

**[Dominated](https://bg3.wiki/wiki/Dominated)**

Duration: 2 turns

[WIS](https://bg3.wiki/wiki/Wisdom) [Save](https://bg3.wiki/wiki/Saving_throws) ([DC](https://bg3.wiki/wiki/DC) 16)

- Affected entity will follow and fight alongside the caster of this spell.
- Every time it takes damage, it may break the caster's control over it with a successful Wisdom [Saving Throw](https://bg3.wiki/wiki/Saving_Throw).

## How to learn

Used by creatures: [Viconia DeVir](https://bg3.wiki/wiki/Viconia_DeVir)

## Notes

- Cast by [Viconia DeVir](https://bg3.wiki/wiki/Viconia_DeVir) after using [Castigate Heartform](https://bg3.wiki/wiki/Castigate_Heartform) on a character who professed to fearing "Betrayal" during the [Mapping of the Heart](https://bg3.wiki/wiki/Mapping_of_the_Heart)
- The spell targets one of the party members who *did not* undergo the mapping of the heart. On a failed save, they are [Dominated](https://bg3.wiki/wiki/Dominated). If the character who underwent the mapping is within 18 m (60 ft) of that party member, then they make the same save or become [Frightened](https://bg3.wiki/wiki/Frightened).
- This spell inflicts a special version of Dominated with a `StackPriority` of 2. This means that it overwrites any existing Dominated conditions.
- The target who makes a save against being Dominated still benefits from effects which grant advantage or disadvantage on saving throws against being Frightened, such as [Countercharm](https://bg3.wiki/wiki/Countercharm_(condition)).

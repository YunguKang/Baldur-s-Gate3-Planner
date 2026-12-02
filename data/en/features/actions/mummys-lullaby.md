---
id: mummys-lullaby
title_en: Mummy's Lullaby
section: features/actions
source_url: https://bg3.wiki/wiki/Mummy's_Lullaby
source_revision: 295202
source_lastmod: '2026-11-28T13:28:48Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Class actions
- Actions
uids:
- Target_SCL_Oliver_Sleep_Shadow_Parents
properties:
  Cost: Action + Level 1 Spell Slot
  Details:
  - 'Range: 18 m (60 ft)'
  - 'AoE: 6 m (20 ft) Radius'
  - 'Targets: Creatures with combined HP of at most 120'
---

# Mummy's Lullaby

**Mummy's Lullaby** is a class action used by [Mummy](https://bg3.wiki/wiki/Mummy_(wraith)) that forces conscious creatures to fall into a deep slumber.

## Description

Mummy sings a soothing lullaby that puts creatures up to a combined 120 [hit points](https://bg3.wiki/wiki/Hit_points) into a magical slumber.

## Properties

- **Cost**: [Action](https://bg3.wiki/wiki/Resources#Action) + [Level 1 Spell Slot](https://bg3.wiki/wiki/Spells#Spell_slots)
- **Details**
  - Range: 18 m (60 ft)
  - AoE: 6 m (20 ft) Radius
  - Targets: Creatures with combined HP of at most 120

## Technical details

UID

`Target_SCL_Oliver_Sleep_Shadow_Parents`

Spell flags

[HasHighGroundRangeExtension](https://bg3.wiki/wiki/HasHighGroundRangeExtension_(spell_flag)), [HasSomaticComponent](https://bg3.wiki/wiki/HasSomaticComponent_(spell_flag)), [HasVerbalComponent](https://bg3.wiki/wiki/HasVerbalComponent_(spell_flag)), [IgnorePreviouslyPickedEntities](https://bg3.wiki/wiki/IgnorePreviouslyPickedEntities_(spell_flag)), [IsHarmful](https://bg3.wiki/wiki/IsHarmful_(spell_flag)), [RangeIgnoreVerticalThreshold](https://bg3.wiki/wiki/RangeIgnoreVerticalThreshold_(spell_flag))

## Condition: Sleeping

**[Sleeping](https://bg3.wiki/wiki/Sleeping)**

Duration: 2 turns

- A sleeping creature cannot move or act.
- Moreover, the creature automatically fails [Strength](https://bg3.wiki/wiki/Strength) and [Dexterity](https://bg3.wiki/wiki/Dexterity) [Saving Throws](https://bg3.wiki/wiki/Saving_Throw).
- [Attack Rolls](https://bg3.wiki/wiki/Attack_Roll) against it have [Advantage](https://bg3.wiki/wiki/Advantage), and any attack that hits the creature is a [critical hit](https://bg3.wiki/wiki/Critical_hit) if the attacker is within 1.5 m (5 ft) of the creature.
- Removed by taking damage, becoming [Wet](https://bg3.wiki/wiki/Wet), receiving [Help](https://bg3.wiki/wiki/Help) or being [Shoved](https://bg3.wiki/wiki/Shove).

## How to learn

Used by creatures: [Mummy (wraith)](https://bg3.wiki/wiki/Mummy_(wraith))

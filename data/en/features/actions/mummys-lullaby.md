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

**Mummy's Lullaby** is a class action used by [Mummy](../../creatures/mummy-wraith.md) that forces conscious creatures to fall into a deep slumber.

## Description

Mummy sings a soothing lullaby that puts creatures up to a combined 120 [hit points](../../core-rules/hit-points.md) into a magical slumber.

## Properties

- **Cost**: [Action](../../core-rules/resources.md) + [Level 1 Spell Slot](../../spells/spells.md)
- **Details**
  - Range: 18 m (60 ft)
  - AoE: 6 m (20 ft) Radius
  - Targets: Creatures with combined HP of at most 120

## Technical details

UID

`Target_SCL_Oliver_Sleep_Shadow_Parents`

Spell flags

[HasHighGroundRangeExtension](../../spells/technical/hashighgroundrangeextension-spell-flag.md), [HasSomaticComponent](../../spells/technical/hassomaticcomponent-spell-flag.md), [HasVerbalComponent](../../spells/technical/hasverbalcomponent-spell-flag.md), [IgnorePreviouslyPickedEntities](../../spells/technical/ignorepreviouslypickedentities-spell-flag.md), [IsHarmful](../../spells/technical/isharmful-spell-flag.md), [RangeIgnoreVerticalThreshold](../../spells/technical/rangeignoreverticalthreshold-spell-flag.md)

## Condition: Sleeping

**[Sleeping](../../conditions/sleeping.md)**

Duration: 2 turns

- A sleeping creature cannot move or act.
- Moreover, the creature automatically fails [Strength](../../core-rules/abilities/strength.md) and [Dexterity](../../core-rules/abilities/dexterity.md) [Saving Throws](../../core-rules/saving-throws.md).
- [Attack Rolls](../../core-rules/attacks.md) against it have [Advantage](../../core-rules/advantage.md), and any attack that hits the creature is a [critical hit](../../core-rules/critical-hit.md) if the attacker is within 1.5 m (5 ft) of the creature.
- Removed by taking damage, becoming [Wet](../../conditions/wet.md), receiving [Help](help.md) or being [Shoved](shove.md).

## How to learn

Used by creatures: [Mummy (wraith)](../../creatures/mummy-wraith.md)

---
id: daylight-sphere
title_en: 'Daylight: Sphere'
section: spells/level-3
source_url: https://bg3.wiki/wiki/Daylight:_Sphere
source_revision: 360321
source_lastmod: '2026-11-28T13:23:20Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Spells
- Level 3 Spells
- Evocation spells
- Actions
- Bugs
uids:
- Target_Daylight
properties:
  Cost: Action + Level 3 Spell Slot
  Details:
  - 'Range: 18 m (60 ft)'
  - 'AoE: 15 m (50 ft) Radius'
  - 'Creates Area: Daylight'
---

# Daylight: Sphere

**Daylight: Sphere** is a [level 3 evocation spell](../spells.md). This spell is a variant of the spell [Daylight](daylight.md) This variant allows spellcasters to dispel darkness by summoning a sphere of light.

## Description

Summon a sphere of sunlight that dispels all darkness around it. The sphere cannot be moved.

## Properties

- **Cost**: [Action](../../core-rules/resources.md) + [Level 3 Spell Slot](../spells.md)
- **Details**
  - Range: 18 m (60 ft)
  - AoE: 15 m (50 ft) Radius
  - Creates Area: Daylight

## At higher levels

Casting this spell at a higher level grants no additional benefit.

## Technical details

UID

`Target_Daylight`

Spell flags

CannotTargetCharacter, CannotTargetItems, [HasSomaticComponent](../technical/hassomaticcomponent-spell-flag.md), [HasVerbalComponent](../technical/hasverbalcomponent-spell-flag.md), [IsSpell](../technical/isspell-spell-flag.md)

## Area: Daylight

**[Daylight](../areas/daylight-area.md)**Duration: Until [long rest](../../core-rules/resting.md)AoE: 15 m (50 ft) Radius A sphere of powerful light, bright as the sun. Type: [Summoned](../../core-rules/areas.md) Condition: Daylight **[Daylight](../../conditions/daylight-condition.md)** • Shining with the light of the sun. Dispels [Darkness](../../core-rules/surfaces/darkness-cloud.md) within a radius of 15 m (50 ft).<br>• The [Enchant Item](daylight-enchant-item.md) version of this spell requires the target creature have a [Weapon](../../equipment/weapons/weapons.md) in their main hand.

## How to learn

This spell is a variation of:<br>[Daylight](daylight.md)

## Notes

- Darkness clouds within range are only dispelled when this sphere is initially summoned.
- Daylight does not cause [Sussur Blooms](../../items/other/sussur-bloom.md) to wither while in the [Underdark](../../locations/underdark.md).

## Bugs

- Although exposing [Duergar](../../races/dwarf.md), [Drow](../../races/drow.md) and other NPCs to light within radius from spell does trigger [Sunlight Sensitivity](../../features/passive/sunlight-sensitivity.md), it will not show any status effect for the player to see (e.g., as a passive or condition on their character sheets, if examined), yet one can check the combat logs to see the effects of [Disadvantage](../../core-rules/advantage.md) being applied.

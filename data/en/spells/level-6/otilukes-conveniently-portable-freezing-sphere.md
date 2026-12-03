---
id: otilukes-conveniently-portable-freezing-sphere
title_en: Otiluke's Conveniently Portable Freezing Sphere
section: spells/level-6
source_url: https://bg3.wiki/wiki/Otiluke's_Conveniently_Portable_Freezing_Sphere
source_revision: 413068
source_lastmod: '2026-11-28T13:27:49Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Spells
- Level 6 Spells
- Evocation spells
- Constitution saving throws
- Actions
- Sources of Cold damage
- Item summoning actions
uids:
- Target_FreezingSphere_Throw
properties:
  Cost: Action + Level 6 Spell Slot
  'Damage: 10~60': 10d6 Cold
  Details:
  - CON Save
  - 'Melee: 1.5 m (5 ft)'
  - 'Targets: 1 ally'
---

# Otiluke's Conveniently Portable Freezing Sphere

**Otiluke's Conveniently Portable Freezing Sphere** is a [level 6 evocation spell](../spells.md).

## Description

Create a vessel for [Otiluke's Freezing Sphere](otilukes-freezing-sphere-launch.md). Put it in your pocket, give it to an ally, or throw it away. It will explode after 10 turn(s).

## Properties

- **Cost**: [Action](../../core-rules/resources.md) + [Level 6 Spell Slot](../spells.md)
- **Damage: 10~60**: 10d6 [Cold](../../core-rules/damage-types/cold.md)
- **Details**
  - [CON](../../core-rules/abilities/constitution.md) [Save](../../core-rules/saving-throws.md)
  - Melee: 1.5 m (5 ft)
  - Targets: 1 ally

## At higher levels

Casting this spell at a higher level grants no additional benefit.

## Technical details

UID

`Target_FreezingSphere_Throw`

Spell flags

[HasSomaticComponent](../technical/hassomaticcomponent-spell-flag.md), [HasVerbalComponent](../technical/hasverbalcomponent-spell-flag.md), [IsSpell](../technical/isspell-spell-flag.md)

## Item: Otiluke's Conveniently Portable Freezing Sphere (item)

**[Otiluke's Conveniently Portable Freezing Sphere](../../items/other/otilukes-conveniently-portable-freezing-sphere-item.md)** (1x) – Duration: 10 turns

**Effect** ([Action](../../core-rules/resources.md))

- Hurls the sphere, equivalent to [Otiluke's Freezing Sphere (Launch)](otilukes-freezing-sphere-launch.md)
  - Damage: 10d6 [Cold](../../core-rules/damage-types/cold.md)
  - Range: 18 m (60 ft)
  - Creates area: Ice

**Properties**

- [Miscellaneous](../../items/other/miscellaneous.md)
- Price: 0 gp
- Weight: 0.3 kg (0.6 lb)

## How to learn

This spell is a variation of:<br>[Otiluke's Freezing Sphere](otilukes-freezing-sphere.md)

## Notes

- This variant of the spell creates an item of the same name with the condition [Explosion Imminent!](../../conditions/explosion-imminent.md), which can be passed to another party member, dropped, or thrown as a grenade. It casts the spell when thrown or when the condition expires.
- The target can be a creature that doesn't have an inventory, such as a summon. They won't be able to drop or throw the sphere.

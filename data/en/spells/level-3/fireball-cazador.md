---
id: fireball-cazador
title_en: Fireball (Cazador)
section: spells/level-3
source_url: https://bg3.wiki/wiki/Fireball_(Cazador)
source_revision: 447407
source_lastmod: '2026-11-28T13:28:53Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Spells
- Level 3 Spells
- Evocation spells
- Spells that gain benefits at higher levels
- Dexterity saving throws
- Actions
- Sources of Fire damage
uids:
- Projectile_LOW_Fireball_Cazador
properties:
  Cost: Action + Level 3 Spell Slot
  'Damage: 10~60': 10d6 Fire
  Details:
  - 'DEX Save (On Save: Targets still take half damage.)'
  - 'Range: 18 m (60 ft)'
  - 'AoE: 4 m (13 ft) Radius'
---

# Fireball (Cazador)

> This article is about the version of the spell used by [Cazador Szarr](../../creatures/cazador-szarr.md). For the normal spell, see [Fireball](fireball.md).

**Fireball** is a [level 3 evocation spell](../spells.md). After Cazador ascends and becomes the [Sinister Lord](../../conditions/sinister-lord.md), he gains access to this spell. It allows him to unleash a streak of fire from his hands, which ignites into a large explosion at a chosen point within range. It cannot be learned by party members.

## Description

Shoot a bright flame from your fingers that explodes upon contact, torching everything in the vicinity for 10d6 [Fire](../../core-rules/damage-types/fire.md) damage.

## Properties

- **Cost**: [Action](../../core-rules/resources.md) + [Level 3 Spell Slot](../spells.md)
- **Damage: 10~60**: 10d6 [Fire](../../core-rules/damage-types/fire.md)
- **Details**
  - [DEX](../../core-rules/abilities/dexterity.md) [Save](../../core-rules/saving-throws.md) (On Save: Targets still take half damage.)
  - Range: 18 m (60 ft)
  - AoE: 4 m (13 ft) Radius

## At higher levels

When the spell is cast using a 4th level slot or higher, damage increases by 1d6 [Fire](../../core-rules/damage-types/fire.md) for each spell slot level above 3rd.

## Technical details

UID

`Projectile_LOW_Fireball_Cazador`

Spell flags

[CanAreaDamageEvade](../technical/canareadamageevade-spell-flag.md), [HasHighGroundRangeExtension](../technical/hashighgroundrangeextension-spell-flag.md), [HasSomaticComponent](../technical/hassomaticcomponent-spell-flag.md), [HasVerbalComponent](../technical/hasverbalcomponent-spell-flag.md), [IsHarmful](../technical/isharmful-spell-flag.md), [IsSpell](../technical/isspell-spell-flag.md), [RangeIgnoreVerticalThreshold](../technical/rangeignoreverticalthreshold-spell-flag.md)

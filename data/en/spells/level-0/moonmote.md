---
id: moonmote
title_en: Moonmote
section: spells/level-0
source_url: https://bg3.wiki/wiki/Moonmote
source_revision: 320852
source_lastmod: '2026-11-28T13:27:20Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Spells
- Cantrips
- Evocation spells
- Actions
- Bugs
uids:
- Target_SHA_SeluneBlessing_Moonfire
properties:
  Cost: Action
  Details:
  - 'Range: 18 m (60 ft)'
  - 'AoE: 9 m (30 ft) Radius'
  - 'Creates Area: Dancing Lights'
  - 'Recharge: Long rest'
  - Concentration
---

# Moonmote

**Moonmote** is a [cantrip (Evocation)](../spells.md). It is granted by the [Selûne's Spear of Night](../../equipment/weapons/selunes-spear-of-night.md). This ability decreases enemy movement around you and gives you and your allies extra [Radiant](../../core-rules/damage-types/radiant.md) damage.

## Description

Illuminate the area around you with wisps of moonish light that make movement difficult for enemies and bolster your allies' damage.

At the start of their turn, each hostile creature within the light must succeed a Wisdom [Saving Throw](../../core-rules/saving-throws.md) or they must treat the lighted area as [Difficult Terrain](../../conditions/difficult-terrain.md). Each ally within the light deals an additional 1d4 [Radiant](../../core-rules/damage-types/radiant.md) damage on a hit with melee attacks.

## Properties

- **Cost**: [Action](../../core-rules/resources.md)
- **Details**
  - Range: 18 m (60 ft)
  - AoE: 9 m (30 ft) Radius
  - Creates Area: Dancing Lights
  - Recharge: [Long rest](../../core-rules/resting.md)
  - [Concentration](../../core-rules/concentration.md)

## Technical details

UID

`Target_SHA_SeluneBlessing_Moonfire`

Spell flags

CannotTargetItems, [HasHighGroundRangeExtension](https://bg3.wiki/wiki/HasHighGroundRangeExtension_(spell_flag)), [HasSomaticComponent](https://bg3.wiki/wiki/HasSomaticComponent_(spell_flag)), [HasVerbalComponent](https://bg3.wiki/wiki/HasVerbalComponent_(spell_flag)), [IsConcentration](https://bg3.wiki/wiki/IsConcentration_(spell_flag))

## Condition: Selune's Blessing: Lunar Brand

**[Selune's Blessing: Lunar Brand](https://bg3.wiki/wiki/Selune's_Blessing:_Lunar_Brand)**

- Your attacks deal an additional 1d4 [Radiant](../../core-rules/damage-types/radiant.md) damage.

## Condition: Selune's Blessing: Moonsnare

**[Selune's Blessing: Moonsnare](https://bg3.wiki/wiki/Selune's_Blessing:_Moonsnare)**

[WIS](../../core-rules/abilities/wisdom.md) [Save](../../core-rules/saving-throws.md) ([DC](../../core-rules/dice-rolls.md) 14)

- [Movement speed](../../core-rules/resources.md) halved.

## Area: Dancing Lights

**[Dancing Lights](https://bg3.wiki/wiki/Dancing_Lights_(area))**Duration: 10 turnsAoE: 9 m (30 ft) Radius Illuminates 9 m (30 ft) radius. Type: [Summoned](../../core-rules/areas.md)

## How to learn

Granted by items:

- [Selûne's Spear of Night](../../equipment/weapons/selunes-spear-of-night.md)

## Notes

- Creates an area called Selune's Blessing: Moonmote Aura that applies Selune's Blessing: Lunar Brand and Selune's Blessing: Moonsnare to creatures inside it and lasts for 10 turns.

## Bugs

- The spell tooltip states that this aura applies only to melee attacks while the condition tooltip states that this aura applies to "attacks". In actuality, it applies to weapon and unarmed attacks, but does not apply to any spells which are also attacks.

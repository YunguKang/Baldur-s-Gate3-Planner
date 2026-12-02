---
id: incinerate
title_en: Incinerate
section: spells/level-6
source_url: https://bg3.wiki/wiki/Incinerate
source_revision: 438412
source_lastmod: '2026-11-28T13:27:36Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Spells
- Level 6 Spells
- Evocation spells
- Dexterity saving throws
- Actions
- Sources of Fire damage
- Bugs
uids:
- Target_LOW_Raphael_FlameFury
properties:
  Cost: Action
  'Damage: 8~64': 8d8 Fire
  Details:
  - 'DEX Save (DC 15) (On Save: Target still takes half damage.)'
  - 'AoE: 3 m (10 ft) Radius'
  - 'Creates Area: Fire'
---

# Incinerate

**Incinerate** is a [level 6 evocation spell](../spells.md). It can be cast by [Raphael](https://bg3.wiki/wiki/Raphael) for two [Soul Charges](https://bg3.wiki/wiki/Soul_Charges), dealing 8d8 [Fire](../../core-rules/damage-types/fire.md) damage in an area. It cannot be learned by party members.

## Description

Spend 2 [souls](https://bg3.wiki/wiki/Soul_Charges_(condition)) to wreath a target in malevolent flame.

## Properties

- **Cost**: [Action](../../core-rules/resources.md)
- **Damage: 8~64**: 8d8 [Fire](../../core-rules/damage-types/fire.md)
- **Details**
  - [DEX](../../core-rules/abilities/dexterity.md) [Save](../../core-rules/saving-throws.md) ([DC](../../core-rules/dice-rolls.md) 15) (On Save: Target still takes half damage.)
  - AoE: 3 m (10 ft) Radius
  - Creates Area: Fire

## At higher levels

Casting this spell at a higher level grants no additional benefit.

## Technical details

UID

`Target_LOW_Raphael_FlameFury`

Spell flags

[CanAreaDamageEvade](https://bg3.wiki/wiki/CanAreaDamageEvade_(spell_flag)), [HasSomaticComponent](https://bg3.wiki/wiki/HasSomaticComponent_(spell_flag)), [HasVerbalComponent](https://bg3.wiki/wiki/HasVerbalComponent_(spell_flag)), [IsHarmful](https://bg3.wiki/wiki/IsHarmful_(spell_flag)), [IsSpell](https://bg3.wiki/wiki/IsSpell_(spell_flag))

## Area: Fire

**[Fire](../../core-rules/surfaces/fire-surface.md)**Duration: 2 turnsAoE: 3 m (10 ft) Radius Deals 1d4 [Fire](../../core-rules/damage-types/fire.md) damage per turn. Type: [Surface](../../core-rules/areas.md) Condition: Burning **[Burning](../../conditions/burning.md)**Duration: 1 turn • Takes 1d4 [Fire](../../core-rules/damage-types/fire.md) damage per turn.

## How to learn

Used by creatures: [Raphael](https://bg3.wiki/wiki/Raphael)

## Bugs

- The in-game tooltip is malformed and fails to mention that the spell costs two [Soul Charges](https://bg3.wiki/wiki/Soul_Charges).

---
id: hells-furnace
title_en: Hell's Furnace
section: features/actions
source_url: https://bg3.wiki/wiki/Hell's_Furnace
source_revision: 447398
source_lastmod: '2026-11-28T13:29:06Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Class actions
- Dexterity saving throws
- Actions
- Sources of Fire damage
uids:
- Projectile_HAV_InfernalFire
properties:
  Cost: Action
  'Damage: 3~18': 3d6 Fire (halved on save)
  Details:
  - DEX Save (DC 13)
  - 'AoE: 4 m (13 ft) Radius'
---

# Hell's Furnace

**Hell's Furnace** is a special class action used by an [Orthon Explosive](../../items/consumables/orthon-explosive.md) when thrown.

## Description

Fling an explosive that damages creatures and objects. Creatures struck by the blast are stricken with [Fiendish Fire](../../conditions/infernal-burning.md) and cannot regain [hit points](../../core-rules/hit-points.md).

## Properties

- **Cost**: [Action](../../core-rules/resources.md)
- **Damage: 3~18**: 3d6 [Fire](../../core-rules/damage-types/fire.md) (halved on save)
- **Details**
  - [DEX](../../core-rules/abilities/dexterity.md) [Save](../../core-rules/saving-throws.md) ([DC](../../core-rules/dice-rolls.md) 13)
  - AoE: 4 m (13 ft) Radius

## Technical details

UID

`Projectile_HAV_InfernalFire`

Spell flags

[CanAreaDamageEvade](../../spells/technical/canareadamageevade-spell-flag.md), DisplayInItemTooltip, ImmediateCast, [IsHarmful](../../spells/technical/isharmful-spell-flag.md)

## Condition: Infernal Burning

**[Infernal Burning](../../conditions/infernal-burning.md)**

Duration: 3 turns

[DEX](../../core-rules/abilities/dexterity.md) [Save](../../core-rules/saving-throws.md) ([DC](../../core-rules/dice-rolls.md) 13)

- Affected entity takes 1d4 [Fire](../../core-rules/damage-types/fire.md) damage on their turn and cannot recover [hit points](../../core-rules/hit-points.md).

## How to learn

Other ways to learn:

- Used by the [Orthon Explosive](../../items/consumables/orthon-explosive.md) when thrown.

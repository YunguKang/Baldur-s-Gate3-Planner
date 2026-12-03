---
id: fiendish-flameblast
title_en: Fiendish Flameblast
section: features/actions
source_url: https://bg3.wiki/wiki/Fiendish_Flameblast
source_revision: 447397
source_lastmod: '2026-11-28T13:28:04Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Class actions
- Dexterity saving throws
- Bonus actions
- Sources of Force damage
- Sources of Fire damage
- Bugs
uids:
- Projectile_MineExplosion_Orthon
properties:
  Cost: Bonus Action
  'Damage: 8~64': 4d8 Force (halved on save) + 4d8 Fire (halved on save)
  Details:
  - DEX Save (DC 17)
  - 'AoE: 2 m (7 ft) Radius'
---

# Fiendish Flameblast

**Fiendish Flameblast** is a special class action used by a [Orthonic Handbomb](../../items/consumables/orthonic-handbomb.md) and [Sanguine Explosive](../../items/consumables/sanguine-explosive.md) when thrown.

## Description

Explode in a powerful blast that ignites creatures with [Burning](../../conditions/burning-orthonic.md).

## Properties

- **Cost**: [Bonus Action](../../core-rules/resources.md)
- **Damage: 8~64**: 4d8 [Force](../../core-rules/damage-types/force.md) (halved on save)+ 4d8 [Fire](../../core-rules/damage-types/fire.md) (halved on save)
- **Details**
  - [DEX](../../core-rules/abilities/dexterity.md) [Save](../../core-rules/saving-throws.md) ([DC](../../core-rules/dice-rolls.md) 17)
  - AoE: 2 m (7 ft) Radius

## Technical details

UID

`Projectile_MineExplosion_Orthon`

Spell flags

[CanAreaDamageEvade](../../spells/technical/canareadamageevade-spell-flag.md), DisplayInItemTooltip, [IsHarmful](../../spells/technical/isharmful-spell-flag.md)

## Condition: Burning (Orthonic)

**[Burning](../../conditions/burning-orthonic.md)**

Duration: 2 turns

[DEX](../../core-rules/abilities/dexterity.md) [Save](../../core-rules/saving-throws.md) ([DC](../../core-rules/dice-rolls.md) 17)

- Takes 1d4 [Fire](../../core-rules/damage-types/fire.md) damage per turn.

## How to learn

Other ways to learn:

- Used by the [Orthonic Handbomb](../../items/consumables/orthonic-handbomb.md) when thrown by [Yurgir](../../creatures/yurgir.md).
- Used by the [Sanguine Explosive](../../items/consumables/sanguine-explosive.md) when thrown.

## Bugs

- The spell description states it should apply [Infernal Burning](../../conditions/infernal-burning.md), but it instead applies [Burning (Orthonic)](../../conditions/burning-orthonic.md).

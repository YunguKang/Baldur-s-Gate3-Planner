---
id: brutal-servitude
title_en: Brutal Servitude
section: features/actions
source_url: https://bg3.wiki/wiki/Brutal_Servitude
source_revision: 379781
source_lastmod: '2026-11-28T13:28:21Z'
retrieved: '2026-12-03'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Class actions
- Wisdom saving throws
- Actions
- Sources of Necrotic damage
uids:
- Shout_Slow_TollCollector_Face
properties:
  Cost: Action
  'Damage: 4~18': 2d8 + 2 Necrotic
  Details:
  - 'WIS Save (DC 14) (On Save: Targets still take full damage but are not Slowed.)'
  - 'Range: Self'
  - 'AoE: 4 m (13 ft) Radius'
  - 'Recharge: Per turn'
---

# Brutal Servitude

**Brutal Servitude** is a class action used by the [Visage of Obedience](../../creatures/visage-of-obedience.md) to damage enemies in an area.

## Description

Unleash a roar that wounds and [Slows](../../conditions/slowed.md) nearby foes.

## Properties

- **Cost**: [Action](../../core-rules/resources.md)
- **Damage: 4~18**: 2d8 + 2 [Necrotic](../../core-rules/damage-types/necrotic.md)
- **Details**
  - [WIS](../../core-rules/abilities/wisdom.md) [Save](../../core-rules/saving-throws.md) ([DC](../../core-rules/dice-rolls.md) 14) (On Save: Targets still take full damage but are not [Slowed](../../conditions/slowed.md).)
  - Range: Self
  - AoE: 4 m (13 ft) Radius
  - Recharge: Per turn

## Technical details

UID

`Shout_Slow_TollCollector_Face`

Spell flags

[IsEnemySpell](../../spells/technical/isenemyspell-spell-flag.md), [IsHarmful](../../spells/technical/isharmful-spell-flag.md)

## Condition: Slowed

**[Slowed](../../conditions/slowed.md)**

Duration: 2 turns

[WIS](../../core-rules/abilities/wisdom.md) [Save](../../core-rules/saving-throws.md) ([DC](../../core-rules/dice-rolls.md) 14)

- Affected entity's [Movement Speed](../../core-rules/resources.md) is halved, and its [Armour Class](../../core-rules/armour-class.md) and [Dexterity](../../core-rules/abilities/dexterity.md) [Saving Throws](../../core-rules/saving-throws.md) are reduced by 2.
- The entity can't take [Reactions](../../core-rules/resources.md)*[[See Notes](../../conditions/slowed.md)]* or make more than 1 attack per turn,*[[See: Bugs](../../conditions/slowed.md)]* and can only take either an [Action](../../core-rules/resources.md) or a [Bonus Action](../../core-rules/resources.md).
- Spells cast might be delayed for 1 turn.*[[See: Bugs](../../conditions/slowed.md)]*

## How to learn

Used by creatures: [Visage of Obedience](../../creatures/visage-of-obedience.md)

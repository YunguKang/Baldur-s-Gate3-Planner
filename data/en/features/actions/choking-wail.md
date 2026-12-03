---
id: choking-wail
title_en: Choking Wail
section: features/actions
source_url: https://bg3.wiki/wiki/Choking_Wail
source_revision: 379782
source_lastmod: '2026-11-28T13:28:21Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Class actions
- Constitution saving throws
- Actions
- Sources of Psychic damage
uids:
- Shout_Paralyze_TollCollector_Face
properties:
  Cost: Action
  'Damage: 4~18': 2d8 + 2 Psychic
  Details:
  - 'CON Save (DC 12) (On Save: Targets still take full damage but are not Paralysed.)'
  - 'AoE: 4 m (13 ft) Radius'
  - 'Recharge: Per turn'
---

# Choking Wail

**Choking Wail** is a class action used by the [Visage of Regret](../../creatures/visage-of-regret.md) to damage and paralyse enemies in an area.

## Description

Unleash a wail that wounds and [Paralyses](../../conditions/paralysed.md) nearby foes.

## Properties

- **Cost**: [Action](../../core-rules/resources.md)
- **Damage: 4~18**: 2d8 + 2 [Psychic](../../core-rules/damage-types/psychic.md)
- **Details**
  - [CON](../../core-rules/abilities/constitution.md) [Save](../../core-rules/saving-throws.md) ([DC](../../core-rules/dice-rolls.md) 12) (On Save: Targets still take full damage but are not [Paralysed](../../conditions/paralysed.md).)
  - AoE: 4 m (13 ft) Radius
  - Recharge: Per turn

## Technical details

UID

`Shout_Paralyze_TollCollector_Face`

Spell flags

[IsEnemySpell](../../spells/technical/isenemyspell-spell-flag.md), [IsHarmful](../../spells/technical/isharmful-spell-flag.md)

## Condition: Paralysed

**[Paralysed](../../conditions/paralysed.md)**

Duration: 2 turns

[CON](../../core-rules/abilities/constitution.md) [Save](../../core-rules/saving-throws.md) ([DC](../../core-rules/dice-rolls.md) 12)

- Affected entity can't move or take [Actions](../../core-rules/resources.md), [Bonus Actions](../../core-rules/resources.md), or [Reactions](../../core-rules/resources.md).
- Attacks against the entity are always [critical hits](../../core-rules/critical-hit.md) if the attacker is within 3 m (10 ft).
- Attack rolls against the entity have [Advantage](../../core-rules/advantage.md).
- Affected entity automatically fails all [Strength](../../core-rules/abilities/strength.md) and [Dexterity](../../core-rules/abilities/dexterity.md) [Saving Throws](../../core-rules/saving-throws.md).

## How to learn

Used by creatures: [Visage of Regret](../../creatures/visage-of-regret.md)

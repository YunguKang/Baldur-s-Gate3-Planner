---
id: storms-fury
title_en: Storm's Fury
section: features/actions
source_url: https://bg3.wiki/wiki/Storm's_Fury
source_revision: 444611
source_lastmod: '2026-11-28T13:25:02Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Class actions
- Strength saving throws
- Reactions
- Sources of Lightning damage
- Bugs
- Actions that push or pull
uids:
- Target_StormsFury
properties:
  Cost: Reaction
  Damage: (Sorcerer Level) Lightning
  Details:
  - 'STR Save (Spell save DC) (On Save: Target still takes the full damage, but is not pushed away.)'
  - 'Pushes: 6 m (20 ft)'
---

# Storm's Fury

> For the reaction that triggers this action and the passive that grants it, see [Storm's Fury (passive feature)](../passive/storms-fury-passive-feature.md)

**Storm's Fury** is a [Storm Sorcery](../../classes/subclasses/storm-sorcery.md) sorcerer class action triggered by the [Storm's Fury](../passive/storms-fury-passive-feature.md) passive. When struck by a melee attacker, the sorcerer can use this reaction push the attacker away with a blast of lightning damage.

## Description

When struck by a melee attack, you may deal [Lightning](../../core-rules/damage-types/lightning.md) damage to the attacker and possibly push them back 6 m (20 ft).

## Properties

- **Cost**: [Reaction](../../core-rules/resources.md)
- **Damage**: (Sorcerer Level) [Lightning](../../core-rules/damage-types/lightning.md)
- **Details**
  - [STR](../../core-rules/abilities/strength.md) [Save](../../core-rules/saving-throws.md) ([Spell save DC](../../core-rules/dice-rolls.md)) (On Save: Target still takes the full damage, but is not pushed away.)
  - Pushes: 6 m (20 ft)

## Technical details

UID

`Target_StormsFury`

Spell flags

[IsHarmful](../../spells/technical/isharmful-spell-flag.md)

## How to learn

Classes:

- Class level 11: [Storm Sorcery](../../classes/subclasses/storm-sorcery.md)

## Notes

- Prior to Patch 8, this reaction incorrectly dealt [Thunder](../../core-rules/damage-types/thunder.md) damage.

## Bugs

- The retaliatory attack is still incorrectly flagged with a `DamageType` of Thunder.

---
id: gaze-of-the-dead
title_en: Gaze of the Dead
section: features/actions
source_url: https://bg3.wiki/wiki/Gaze_of_the_Dead
source_revision: 449162
source_lastmod: '2026-11-28T13:26:58Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Class actions
- Constitution saving throws
- Bonus actions
- Sources of Necrotic damage
uids:
- Target_Gaze_Apostle
properties:
  Cost: Bonus Action
  'Damage: 4~32 + modifiers': 4d8 + Spellcasting modifier Necrotic
  Details:
  - 'CON Save (Spell save DC) (On Save: Target still takes half damage.)'
  - 'Range: 30 m (100 ft)'
  - 'Recharge: Per turn'
---

# Gaze of the Dead

> See also: [Legendary Action: Gaze of the Dead](../passive/legendary-action-gaze-of-the-dead.md)

**Gaze of the Dead** is a bonus action used by the [Apostle of Myrkul](../../creatures/apostle-of-myrkul.md). It frightens the target character and deals [Necrotic](../../core-rules/damage-types/necrotic.md) damage.

## Description

Cast your empty eyes towards a creature and [Frighten](../../conditions/frightened.md) it.

## Properties

- **Cost**: [Bonus Action](../../core-rules/resources.md)
- **Damage: 4~32 + modifiers**: 4d8 + [Spellcasting modifier](../../spells/spells.md) [Necrotic](../../core-rules/damage-types/necrotic.md)
- **Details**
  - [CON](../../core-rules/abilities/constitution.md) [Save](../../core-rules/saving-throws.md) ([Spell save DC](../../core-rules/dice-rolls.md)) (On Save: Target still takes half damage.)
  - Range: 30 m (100 ft)
  - Recharge: Per turn

## Technical details

UID

`Target_Gaze_Apostle`

Spell flags

[IsEnemySpell](../../spells/technical/isenemyspell-spell-flag.md), [IsHarmful](../../spells/technical/isharmful-spell-flag.md)

## Condition: Frightened

**[Frightened](../../conditions/frightened.md)**

Duration: 2 turns

[CON](../../core-rules/abilities/constitution.md) [Save](../../core-rules/saving-throws.md) ([Spell save DC](../../core-rules/dice-rolls.md))

- Cannot move. Frightened entities also have [Disadvantage](../../core-rules/advantage.md) on [Ability Checks](../../core-rules/abilities.md) and [Attack Rolls](../../core-rules/attacks.md).

## How to learn

Used by creatures: [Apostle of Myrkul](../../creatures/apostle-of-myrkul.md)

## Notes

- In [Honour mode](../../core-rules/difficulty.md), the Apostle of Myrkul can also use this ability a second time each round with [Legendary Action: Gaze of the Dead](../passive/legendary-action-gaze-of-the-dead.md).
- As of Patch 5, this ability adds the spellcasting modifier to the damage.

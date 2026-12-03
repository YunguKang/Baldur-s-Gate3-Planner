---
id: possession
title_en: Possession
section: spells/level-5
source_url: https://bg3.wiki/wiki/Possession
source_revision: 328638
source_lastmod: '2026-11-28T13:26:51Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Spells
- Level 5 Spells
- Enchantment spells
- Charisma saving throws
- Actions
- Unique Spells
uids:
- Target_LOW_OskarsBeloved_Possession
properties:
  Cost: Action
  Details:
  - CHA Save (DC 15)
  - 'Range: 18 m (60 ft)'
  - 'Recharge: Per turn'
---

# Possession

**Possession** is a [level 5 enchantment spell](../spells.md). It allows spellcasters to possess a creature, forcing it to do their bidding and dealing [Necrotic](../../core-rules/damage-types/necrotic.md) damage every turn. It cannot be learned by party members.

## Description

Possess a creature, forcing it to act according to your will and dealing 4d8 [Necrotic](../../core-rules/damage-types/necrotic.md) damage to it every turn.

While possessing another creature, you cannot be targeted by spells or attacks.

## Properties

- **Cost**: [Action](../../core-rules/resources.md)
- **Details**
  - [CHA](../../core-rules/abilities/charisma.md) [Save](../../core-rules/saving-throws.md) ([DC](../../core-rules/dice-rolls.md) 15)
  - Range: 18 m (60 ft)
  - Recharge: Per turn

## At higher levels

Casting this spell at a higher level grants no additional benefit.

## Technical details

UID

`Target_LOW_OskarsBeloved_Possession`

Spell flags

[IsEnemySpell](../technical/isenemyspell-spell-flag.md), [IsHarmful](../technical/isharmful-spell-flag.md), [IsSpell](../technical/isspell-spell-flag.md)

## Condition: Malefic Possession

**[Malefic Possession](../../conditions/malefic-possession.md)**

Duration: 10 turns

[CHA](../../core-rules/abilities/charisma.md) [Save](../../core-rules/saving-throws.md) ([DC](../../core-rules/dice-rolls.md) 15)

- The affected entity acts according to the Possessing ghost's will and takes 4d8 [Necrotic](../../core-rules/damage-types/necrotic.md) damage each turn until it dies or is [Turned](../../conditions/turned.md).

## Condition: Possessing

**[Possessing](../../conditions/possessing-condition.md)**

Duration: 10 turns

- The affected entity cannot be targeted by spells or attacks until the creature it has [Possessed](../../conditions/malefic-possession.md) dies or is [Turned](../../conditions/turned.md).

## How to learn

Used by creatures: [Echo of a Lost Love](../../creatures/echo-of-a-lost-love.md)

---
id: bufotoxin
title_en: Bufotoxin
section: features/actions
source_url: https://bg3.wiki/wiki/Bufotoxin
source_revision: 297189
source_lastmod: '2026-11-28T13:21:47Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Class actions
- Constitution saving throws
- Actions
- Sources of Acid damage
uids:
- Target_Bufotoxin_Frog_Summon
properties:
  Cost: Action
  'Damage: 1': 1 Acid
  Details:
  - CON Save (Spell save DC)
  - 'Melee: 1.5 m (5 ft)'
---

# Bufotoxin

**Bufotoxin** is a class action used by [Conjured Frogs](../../creatures/conjured-frog.md) that deals Acid damage and potentially applies a toxin.

## Description

Touch a creature and possibly impose [Disadvantage](../../core-rules/advantage.md) on its Dexterity [Saving Throws](../../core-rules/saving-throws.md).

## Properties

- **Cost**: [Action](../../core-rules/resources.md)
- **Damage: 1**: 1 [Acid](../../core-rules/damage-types/acid.md)
- **Details**
  - [CON](../../core-rules/abilities/constitution.md) [Save](../../core-rules/saving-throws.md) ([Spell save DC](../../core-rules/dice-rolls.md))
  - Melee: 1.5 m (5 ft)

## Technical details

UID

`Target_Bufotoxin_Frog_Summon`

Spell flags

[IgnoreSilence](../../spells/technical/ignoresilence-spell-flag.md), [IsAttack](../../spells/technical/isattack-spell-flag.md), [IsHarmful](../../spells/technical/isharmful-spell-flag.md), [IsMelee](../../spells/technical/ismelee-spell-flag.md)

## Condition: Bufotoxin

**[Bufotoxin](../../conditions/bufotoxin-condition.md)**

Duration: 10 turns

[CON](../../core-rules/abilities/constitution.md) [Save](../../core-rules/saving-throws.md) ([Spell save DC](../../core-rules/dice-rolls.md))

- Has [Disadvantage](../../core-rules/advantage.md) on [Dexterity](../../core-rules/abilities/dexterity.md) [Saving Throws](../../core-rules/saving-throws.md).

## How to learn

Used by creatures: [Conjured Frog](../../creatures/conjured-frog.md)

## Notes

- The spellcasting ability of a conjured frog is Dexterity so this will have a DC of 11 which could theoretically be improved by feeding the familiar a [Elixir of Battlemage's Power](../../items/consumables/elixir-of-battlemages-power.md).
- This is one of a very small handful of attacks that do not use [Attack Rolls](../../core-rules/attacks.md) but work with [Extra Attack](../passive/extra-attack.md). This exception is made so that [Pact of the Chain's](../passive/pact-of-the-chain.md) [Deepened Pact](../passive/deepened-pact.md) works with frog familiars.

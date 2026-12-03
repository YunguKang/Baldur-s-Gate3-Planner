---
id: terrifying-howl
title_en: Terrifying Howl
section: features/actions
source_url: https://bg3.wiki/wiki/Terrifying_Howl
source_revision: 361251
source_lastmod: '2026-11-28T13:27:42Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Class actions
- Wisdom saving throws
- Bonus actions
- Bugs
uids:
- Shout_Terrifying_Howl
properties:
  Cost: Bonus Action
  Details: WIS Save
---

# Terrifying Howl

This action [frightens](../../conditions/frightened.md) all [humanoids](../../races/humanoid.md) and [beasts](../../creatures/beast.md) within a very generous range.

## Description

Let out a blood-curdling howl that [Frightens](../../conditions/frightened.md) all beasts and humanoids that hear it.

## Properties

- **Cost**: [Bonus Action](../../core-rules/resources.md)
- **Details**: [WIS](../../core-rules/abilities/wisdom.md) [Save](../../core-rules/saving-throws.md)

## Technical details

UID

`Shout_Terrifying_Howl`

Spell flags

[HasVerbalComponent](../../spells/technical/hasverbalcomponent-spell-flag.md), [IsEnemySpell](../../spells/technical/isenemyspell-spell-flag.md), [IsHarmful](../../spells/technical/isharmful-spell-flag.md)

## Condition: Frightened

**[Frightened](../../conditions/frightened.md)**

Duration: 2 turns

[WIS](../../core-rules/abilities/wisdom.md) [Save](../../core-rules/saving-throws.md) ([DC](../../core-rules/dice-rolls.md) Spellcaster)

- Cannot move. Frightened entities also have [Disadvantage](../../core-rules/advantage.md) on [Ability Checks](../../core-rules/abilities.md) and [Attack Rolls](../../core-rules/attacks.md).

## How to learn

Used by creatures: [Rocky](../../creatures/rocky.md), [Gordis](../../creatures/gordis.md), [Zina](../../creatures/zina.md), and [Shadow Mastiff Alpha](../../creatures/shadow-mastiff-alpha.md)

## Bugs

- This action applies [Fearful](../../conditions/fearful.md) instead of [Frightened](../../conditions/frightened.md) when used by [Shadow Mastiff Alpha](../../creatures/shadow-mastiff-alpha.md).

---
id: mud-breath
title_en: Mud Breath
section: features/actions
source_url: https://bg3.wiki/wiki/Mud_Breath
source_revision: 387744
source_lastmod: '2026-11-28T13:26:51Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Class actions
- Dexterity saving throws
- Actions
uids:
- Zone_Mephit_MudBreath
properties:
  Cost: Action
  Details:
  - DEX Save (Spell save DC)
  - 'AoE: 5 m (17 ft) Cone'
  - 'Recharge: Per turn'
---

# Mud Breath

**Mud Breath** is a [Mud Mephit](../../creatures/mud-mephit.md) action. Mud Mephits use this ability to vomit mud at all enemies in a cone.

## Description

Belch viscid mud at a foe to [Restrain](../../conditions/muddy.md) it.

## Properties

- **Cost**: [Action](../../core-rules/resources.md)
- **Details**
  - [DEX](../../core-rules/abilities/dexterity.md) [Save](../../core-rules/saving-throws.md) ([Spell save DC](../../core-rules/dice-rolls.md))
  - AoE: 5 m (17 ft) Cone
  - Recharge: Per turn

## Technical details

UID

`Zone_Mephit_MudBreath`

Spell flags

[CanAreaDamageEvade](../../spells/technical/canareadamageevade-spell-flag.md), [IsEnemySpell](../../spells/technical/isenemyspell-spell-flag.md), [IsHarmful](../../spells/technical/isharmful-spell-flag.md)

## Condition: Muddy

**[Muddy](../../conditions/muddy.md)**

Duration: 2 turns

[DEX](../../core-rules/abilities/dexterity.md) [Save](../../core-rules/saving-throws.md) ([Spell save DC](../../core-rules/dice-rolls.md))

- Affect entity is covered in hardened mud and its [Movement Speed](../../core-rules/resources.md) is halved.
- [Attack Rolls](../../core-rules/attacks.md) against it have [Advantage](../../core-rules/advantage.md), while the entity's Attack Rolls and [Dexterity](../../core-rules/abilities/dexterity.md) [Saving Throws](../../core-rules/saving-throws.md) have [Disadvantage](../../core-rules/advantage.md).
- [Immune](../../core-rules/resistances.md) to [Burning](../../conditions/burning.md) and [Wild Magic: Burning](../../conditions/wild-magic-burning-condition.md).
- [Resistant](../../core-rules/resistances.md) to [Fire](../../core-rules/damage-types/fire.md) damage.

## How to learn

Used by creatures: [Mud Mephit](../../creatures/mud-mephit.md)

## Notes

- Despite **Mud Breath** saying it [Restrains](../../conditions/restrained.md) targets, it actually applies [Muddy](../../conditions/muddy.md).

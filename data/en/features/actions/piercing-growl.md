---
id: piercing-growl
title_en: Piercing Growl
section: features/actions
source_url: https://bg3.wiki/wiki/Piercing_Growl
source_revision: 430866
source_lastmod: '2026-11-28T13:27:35Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Damage Rider As Source
- Class actions
- Constitution saving throws
- Actions
- Sources of Piercing damage
- Bugs
- Slayer actions
uids:
- Zone_Slayer_DeathGrowl
properties:
  Cost: Action
  'Damage: 7~28': 3d8 + 4 Piercing
  Details:
  - 'CON Save (Spell save DC) (On Save: Targets still take half damage. [ See: Bugs ])'
  - 'AoE: 9 m (30 ft) Cone'
---

# Piercing Growl

**Piercing Growl** is a special class action available to the [Slayer](../../creatures/slayer.md). The Slayer howls so fiercely that nearby foes are wounded.

## Description

Fierce howls rise from your guts and wound nearby foes, possibly inflicting [Bleeding](../../conditions/bleeding.md) and [Fear](../../conditions/fearful.md).

## Properties

- **Cost**: [Action](../../core-rules/resources.md)
- **Damage: 7~28**: 3d8 + 4 [Piercing](../../core-rules/damage-types/piercing.md)
- **Details**
  - [CON](../../core-rules/abilities/constitution.md) [Save](../../core-rules/saving-throws.md) ([Spell save DC](../../core-rules/dice-rolls.md)) (On Save: Targets still take half damage.*[See: Bugs]*)
  - AoE: 9 m (30 ft) Cone

## Technical details

UID

`Zone_Slayer_DeathGrowl`

Spell flags

[IsHarmful](../../spells/technical/isharmful-spell-flag.md), Wildshape

## Condition: Bleeding

**[Bleeding](../../conditions/bleeding.md)**

Duration: 2 turns

[CON](../../core-rules/abilities/constitution.md) [Save](../../core-rules/saving-throws.md) ([Spell save DC](../../core-rules/dice-rolls.md))

- Takes 2 [Slashing](../../core-rules/damage-types/slashing.md)[DRS](../../core-rules/damage-mechanics.md) damage at the start of each turn and has [Disadvantage](../../core-rules/advantage.md) on [Constitution](../../core-rules/abilities/constitution.md) [Saving Throws](../../core-rules/saving-throws.md).
- Removed by healing.

## Condition: Fearful

**[Fearful](../../conditions/fearful.md)**

Duration: 2 turns

[CON](../../core-rules/abilities/constitution.md) [Save](../../core-rules/saving-throws.md) ([Spell save DC](../../core-rules/dice-rolls.md))

- Has [Disadvantage](../../core-rules/advantage.md) on [Ability Checks](../../core-rules/abilities.md) and [Attack Rolls](../../core-rules/attacks.md).
- It must run from the source of its fear and cannot take any additional actions.
- Targets can make a [Saving Throw](../../core-rules/saving-throws.md) to shake off this effect if they end their turn out of sight from their source of fear.

## How to learn

Granted by items:

- [Regarding the Slayer](../../items/books/regarding-the-slayer.md)

Used by creatures: [Slayer](../../creatures/slayer.md)

## Bugs

- The [spell save DC](../../core-rules/dice-rolls.md) of the Slayer's actions uses the [spellcasting ability](../../spells/spells.md) of the last class you took a *first* level in, but with the Slayer's ability scores. This results in a very low DC due to the Slayer's low mental ability scores. In particular, Fighters, Rogues, Wizards, Clerics, Druids, Monks, and Rangers have a +0 spellcasting modifier from Intelligence or Wisdom in Slayer form, while Barbarians, Bards, Paladins, Sorcerers, and Warlocks have a -1 spellcasting modifier from Charisma while in Slayer form.

- Targets actually take full damage on a saving throw.

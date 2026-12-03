---
id: sumptuous-blood-bath
title_en: Sumptuous Blood Bath
section: features/actions
source_url: https://bg3.wiki/wiki/Sumptuous_Blood_Bath
source_revision: 316905
source_lastmod: '2026-11-28T13:27:35Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Damage Rider As Source
- Class actions
- Constitution saving throws
- Actions
- Sources of Slashing damage
- Bugs
- Slayer actions
uids:
- Target_BloodBath_Slayer
- Target_BloodBath_Slayer_10
properties:
  Cost: Action
  'Damage: 2~20': 2d10 Slashing
  'Healing: 2~12': 2d6 Healing (To self)
  Details:
  - 'CON Save (Spell save DC) (On Save: Targets still takes half damage.)'
  - 'Melee: 1.5 m (5 ft)'
---

# Sumptuous Blood Bath

**Sumptuous Blood Bath** is a special class action available only to the [Slayer](../../creatures/slayer.md). It allows the Slayer to rip apart its target, causing the target to bleed and covering the Slayer in blood, healing the Slayer.

## Description

Slash open a foe's vital arteries. They start [Bleeding](../../conditions/bleeding.md), and the ensuing gush continuously heals your wounds.

## Properties

- **Cost**: [Action](../../core-rules/resources.md)
- **Damage: 2~20**: 2d10 [Slashing](../../core-rules/damage-types/slashing.md)
- **Healing: 2~12**: 2d6 [Healing](../../core-rules/healing.md) (To self)
- **Details**
  - [CON](../../core-rules/abilities/constitution.md) [Save](../../core-rules/saving-throws.md) ([Spell save DC](../../core-rules/dice-rolls.md)) (On Save: Targets still takes half damage.)
  - Melee: 1.5 m (5 ft)

## At higher levels

At Level 10, the damage is increased to 3d10 [Slashing](../../core-rules/damage-types/slashing.md) and the healing is increased to 4d6 [Healing](../../core-rules/healing.md).

## Technical details

UIDs

`Target_BloodBath_Slayer`

Base version

`Target_BloodBath_Slayer_10`

Upgraded level 10 version

Spell flags

[IsHarmful](../../spells/technical/isharmful-spell-flag.md), [IsMelee](../../spells/technical/ismelee-spell-flag.md)

## Condition: Bleeding

**[Bleeding](../../conditions/bleeding.md)**

Duration: 3 turns

[CON](../../core-rules/abilities/constitution.md) [Save](../../core-rules/saving-throws.md) ([Spell save DC](../../core-rules/dice-rolls.md))

- Takes 2 [Slashing](../../core-rules/damage-types/slashing.md)[DRS](../../core-rules/damage-mechanics.md) damage at the start of each turn and has [Disadvantage](../../core-rules/advantage.md) on [Constitution](../../core-rules/abilities/constitution.md) [Saving Throws](../../core-rules/saving-throws.md).
- Removed by healing.

## Condition: Revitalising Gore

**[Revitalising Gore](../../conditions/revitalising-gore.md)**

Duration: 3 turns

[CON](../../core-rules/abilities/constitution.md) [Save](../../core-rules/saving-throws.md) ([Spell save DC](../../core-rules/dice-rolls.md))

- Affected entity is drenched in its enemies' blood. It regains 2d6 [Hit Points](../../core-rules/hit-points.md) per turn.
- At level 10, the healing is increased to 4d6 [Hit Points](../../core-rules/hit-points.md) per turn.

## How to learn

Used by creatures: [Slayer](../../creatures/slayer.md)

## Bugs

- The [spell save DC](../../core-rules/dice-rolls.md) of the Slayer's actions uses the [spellcasting ability](../../spells/spells.md) of the last class you took a *first* level in, but with the Slayer's ability scores. This results in a very low DC due to the Slayer's low mental ability scores. In particular, Fighters, Rogues, Wizards, Clerics, Druids, Monks, and Rangers have a +0 spellcasting modifier from Intelligence or Wisdom in Slayer form, while Barbarians, Bards, Paladins, Sorcerers, and Warlocks have a -1 spellcasting modifier from Charisma while in Slayer form.

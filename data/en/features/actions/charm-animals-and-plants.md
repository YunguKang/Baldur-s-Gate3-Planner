---
id: charm-animals-and-plants
title_en: Charm Animals and Plants
section: features/actions
source_url: https://bg3.wiki/wiki/Charm_Animals_and_Plants
source_revision: 366939
source_lastmod: '2026-11-28T13:24:24Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Class actions
- Wisdom saving throws
- Actions
- Channel Divinity actions
- Bugs
uids:
- Shout_CharmAnimalsAndPlants
properties:
  Cost: Action + Channel Divinity Charge
  Details:
  - WIS Save (Spell save DC)
  - 'Range: Self'
  - 'AoE: 9 m (30 ft) Radius'
  - 'Targets: All beasts and plants in range'
---

# Charm Animals and Plants

**Charm Animals and Plants** is a class action available to [Nature Domain](../../classes/subclasses/nature-domain.md) clerics. This ability allows these clerics to reduce the aggressiveness of nearby fauna and flora.

## Description

Channel fey magic to [Charm](https://bg3.wiki/wiki/Charmed_(Charm_Animals_and_Plants)) nearby beasts and plants.

## Properties

- **Cost**: [Action](../../core-rules/resources.md) + [Channel Divinity Charge](../other/channel-divinity-charge.md)
- **Details**
  - [WIS](../../core-rules/abilities/wisdom.md) [Save](../../core-rules/saving-throws.md) ([Spell save DC](../../core-rules/dice-rolls.md))
  - Range: Self
  - AoE: 9 m (30 ft) Radius
  - Targets: All [beasts](../../creatures/beast.md) and [plants](../../races/plant.md) in range

## Technical details

UID

`Shout_CharmAnimalsAndPlants`

## Condition: Charmed (Charm Animals and Plants)

**[Charmed](https://bg3.wiki/wiki/Charmed_(Charm_Animals_and_Plants))**

Duration: 10 turns

- Friendly to the charmer and its allies. Taking damage ends this condition.

## How to learn

Classes:

- Class level 2: [Nature Domain](../../classes/subclasses/nature-domain.md)

## Notes

- Some plants, such as the [Wood Woad](../../creatures/wood-woad.md), are inherently immune to charms and will not be affected by this spell.

## Bugs

- This spell does not function as described, and instead acts similarly to [Charm Person](../../spells/level-1/charm-person.md). As such, and despite the lack of related tooltip warnings, this action is considered hostile by creatures that make a successful saving throw against it. The condition also ends early if the caster or an ally hurts the target, and in higher difficulty modes, the target might become hostile when the spell ends.
- The in-game tooltip incorrectly links the default [Charmed](../../conditions/charmed.md) condition instead of the condition it actually applies.

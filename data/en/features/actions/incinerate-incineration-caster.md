---
id: incinerate-incineration-caster
title_en: Incinerate (Incineration Caster)
section: features/actions
source_url: https://bg3.wiki/wiki/Incinerate_(Incineration_Caster)
source_revision: 335599
source_lastmod: '2026-11-28T13:28:07Z'
retrieved: '2026-12-03'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Class actions
- Dexterity saving throws
- Actions
- Sources of Fire damage
uids:
- Zone_WYR_Incinerator_Gortash
properties:
  Cost: Action
  'Damage: 10~60': 10d6 Fire
  Details:
  - 'DEX Save (DC 18) (On Save: Targets still take half damage.)'
  - 'AoE: 5 m (17 ft) Cone'
  - 'Recharge: Per turn'
---

# Incinerate (Incineration Caster)

**Incinerate** is a special class action used by [Incineration Casters](../../world/incineration-caster.md) which spews forth a cone of fire. This action has a one turn delay in order to charge up. If the device does not cool off between uses, it will [Overheat](../../conditions/overheating.md) and explode.

## Description

Belch a cone of roiling flame on all targets in the area.

## Properties

- **Cost**: [Action](../../core-rules/resources.md)
- **Damage: 10~60**: 10d6 [Fire](../../core-rules/damage-types/fire.md)
- **Details**
  - [DEX](../../core-rules/abilities/dexterity.md) [Save](../../core-rules/saving-throws.md) ([DC](../../core-rules/dice-rolls.md) 18) (On Save: Targets still take half damage.)
  - AoE: 5 m (17 ft) Cone
  - Recharge: Per turn

## Technical details

UID

`Zone_WYR_Incinerator_Gortash`

Spell flags

[IgnoreVisionBlock](../../spells/technical/ignorevisionblock-spell-flag.md), ImmediateCast

## Condition: Overheating

**[Overheating](../../conditions/overheating.md)**

Duration: 3 turns

- This overheating device will explode the next time it's used, dealing 8d8 [Fire](../../core-rules/damage-types/fire.md) to all nearby creatures. Find a way to cool it or stay away!

## How to learn

Used by creatures: [Incineration Caster](../../world/incineration-caster.md)

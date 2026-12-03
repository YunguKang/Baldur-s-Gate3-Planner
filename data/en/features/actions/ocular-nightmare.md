---
id: ocular-nightmare
title_en: Ocular Nightmare
section: features/actions
source_url: https://bg3.wiki/wiki/Ocular_Nightmare
source_revision: 421437
source_lastmod: '2026-11-28T13:28:27Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Honour mode
- Class actions
- Constitution saving throws
- Sources of Necrotic damage
- Reactions
- Legendary actions
uids:
- Shout_EyebeamNova_Spectator
- Interrupt_EyebeamNova_Spectator
properties:
  Details:
  - CON Save (Spell save DC)
  - 'AoE: 20 m (67 ft) Radius'
---

# Ocular Nightmare

This page is about content exclusive to [Honour mode](../../core-rules/difficulty.md).

**Ocular Nightmare** is a legendary action available to the [Spectator](../../creatures/spectator.md) in [Honour mode](../../core-rules/difficulty.md) that lets it flail around, shooting everything with each of its rays. The spectator can use this action when attacked after accumulating 5 stacks of [Paranoid Dreams](../../conditions/paranoid-dreams.md).

## Description

Possibly [Wound](wounding-ray-spectator.md), [Confuse](confusion-ray.md), [Paralyse](paralysing-ray.md) and [Frighten](fear-ray.md) all foes within 20 m (67 ft) with your flailing Eye Rays.

## Properties

Damage: 7~354d8 + 3 [Necrotic](../../core-rules/damage-types/necrotic.md) ([Constitution](../../core-rules/abilities/constitution.md) [Saving Throw](../../core-rules/saving-throws.md) to halve)

- **Details**
  - [CON](../../core-rules/abilities/constitution.md) [Save](../../core-rules/saving-throws.md) ([Spell save DC](../../core-rules/dice-rolls.md))
  - AoE: 20 m (67 ft) Radius

## Technical details

UIDs

`Shout_EyebeamNova_Spectator`

Action triggered by the reaction

`Interrupt_EyebeamNova_Spectator`

Reaction which triggers the action

Spell flags

[IsHarmful](../../spells/technical/isharmful-spell-flag.md)

## How to learn

Granted by features:

- [Legendary Action: Ocular Nightmare](../passive/legendary-action-ocular-nightmare.md)

Used by creatures: [Spectator](../../creatures/spectator.md)

## Notes

- Multi-hit abilities like [Magic Missile](../../spells/level-1/magic-missile.md) will apply one stack of [Paranoid Dreams](../../conditions/paranoid-dreams.md) per hit.
- Each ray involves a separate [Constitution](../../core-rules/abilities/constitution.md) [Saving Throw](../../core-rules/saving-throws.md) to apply their effects.
- It is not mentioned in the tooltip, but this action additionally applies the effect of [Unpetrification Ray](unpetrification-ray.md) to everything in the radius as well.

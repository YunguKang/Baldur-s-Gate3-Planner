---
id: divine-intervention-opulent-revival
title_en: 'Divine Intervention: Opulent Revival'
section: features/actions
source_url: https://bg3.wiki/wiki/Divine_Intervention:_Opulent_Revival
source_revision: 428997
source_lastmod: '2026-11-28T13:25:08Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Class actions
- Actions
- Bugs
uids:
- Shout_DivineIntervention_Healing
properties:
  Cost: Action
  Details:
  - 'Range: Self'
  - 'AoE: 18 m (60 ft) Radius'
  - 'Targets: Allies within range'
---

# Divine Intervention: Opulent Revival

**Divine Intervention: Opulent Revival** is a [Cleric](../../classes/cleric.md) one-time class action that can perform a [Divine Intervention](divine-intervention.md).

## Description

Resurrect fallen companions with half their hit points, and restore all nearby allies as if they had [Long Rested](../../core-rules/resting.md).

The caster can only use this feature once in their adventure.

## Properties

- **Cost**: [Action](../../core-rules/resources.md)
- **Details**
  - Range: Self
  - AoE: 18 m (60 ft) Radius
  - Targets: Allies within range

## Technical details

UID

`Shout_DivineIntervention_Healing`

## How to learn

Classes:

- Class level 10: [Cleric](../../classes/cleric.md)

This spell is a variation of:<br>[Divine Intervention](divine-intervention.md)

## Bugs

- This does not restore many abilities that should recharge after a long rest, such as:
  - Any of the new class resources added in Patch 8
  - [Freecast](../illithid-powers/freecast.md)
  - [Indomitable](../passive/indomitable.md)
  - [Luck of the Far Realms](../illithid-powers/luck-of-the-far-realms.md)
  - [Portent](../passive/portent.md)
  - [Psionic Dominance](../illithid-powers/psionic-dominance.md)
- Hit points are restored to characters based on the maximum hit points of *the caster*, not the affected character.

---
id: bite-vampire-spawn
title_en: Bite (Vampire Spawn)
section: features/actions
source_url: https://bg3.wiki/wiki/Bite_(Vampire_Spawn)
source_revision: 434058
source_lastmod: '2026-11-28T13:26:58Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Actions with unspecified attack roll type
- Class actions
- Actions
- Sources of Piercing damage
- Sources of Necrotic damage
- Bugs
uids:
- Target_Bite_Vampire
properties:
  Cost: Action
  'Damage: 3~18 + modifiers': 1d6 + Strength or Dexterity modifier Piercing + 2d6 Necrotic
  Details:
  - Attack Roll
  - 'Melee: 1.5 m (5 ft)'
---

# Bite (Vampire Spawn)

> This article is about the variant of Bite available to vampire spawn. For the variant used by Astarion, see [Vampire Bite](https://bg3.wiki/wiki/Vampire_Bite). For other uses, see [Bite (disambiguation)](https://bg3.wiki/wiki/Bite_(disambiguation)).

**Bite** is a class action available to [Vampire Spawn](https://bg3.wiki/wiki/Vampire_Spawn). It deals necrotic damage and blood-saps a target.

## Description

Sink your fangs into a target and [Sap](https://bg3.wiki/wiki/Blood-Sapped) its blood.

Subsequent attacks that sap blood will further reduce the target's maximum hit points.

## Properties

- **Cost**: [Action](../../core-rules/resources.md)
- **Damage: 3~18 + modifiers**: 1d6 + [Strength or Dexterity modifier](../../equipment/weapon-properties/finesse.md) [Piercing](../../core-rules/damage-types/piercing.md)+ 2d6 [Necrotic](../../core-rules/damage-types/necrotic.md)
- **Details**
  - [Attack Roll](../../core-rules/attacks.md)
  - Melee: 1.5 m (5 ft)

## Technical details

UID

`Target_Bite_Vampire`

Spell flags

[IsHarmful](https://bg3.wiki/wiki/IsHarmful_(spell_flag)), [IsMelee](https://bg3.wiki/wiki/IsMelee_(spell_flag))

## Condition: Blood-Sapped

**[Blood-Sapped](https://bg3.wiki/wiki/Blood-Sapped)**

Duration: 4 turns

- Hit point maximum reduced. Creature will die if its hit point maximum is reduced to 0.

## How to learn

Used by creatures: [Vampire Spawn](https://bg3.wiki/wiki/Vampire_Spawn)

Other ways to learn:

- Agree to be bitten by [Astarion](../../creatures/astarion.md) after he completes [Cazador's](../../creatures/cazador-szarr.md) ritual (requires him to be romanced)

## Notes

- Subsequent hits with this attack increase the remaining duration of Blood-Sapped by 4 turns.

## Bugs

- Despite the description, subsequent applications of Blood-Sapped do not further reduce the target's maximum hit points.

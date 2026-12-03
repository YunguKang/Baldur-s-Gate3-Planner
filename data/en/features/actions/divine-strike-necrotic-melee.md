---
id: divine-strike-necrotic-melee
title_en: 'Divine Strike: Necrotic (Melee)'
section: features/actions
source_url: https://bg3.wiki/wiki/Divine_Strike:_Necrotic_(Melee)
source_revision: 417831
source_lastmod: '2026-11-28T13:28:53Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Weapon actions
- Melee weapon attacks
- Actions
- Sources of Necrotic damage
- Bugs
- Patch 8 content
uids:
- Target_DivineStrike_Melee_Death
properties:
  Cost: Action
  'Damage: 1~8': Normal weapon damage + 1d8 Necrotic
  Details:
  - Melee Weapon Attack Roll
  - 'Melee: 1.5 m (5 ft)'
  - 'Recharge: Per turn'
---

# Divine Strike: Necrotic (Melee)

> This article is about the melee version. For the ranged version, see [Divine Strike: Necrotic (Ranged)](divine-strike-necrotic-ranged.md). For general information about the feature, see [Divine Strike](divine-strike.md).

**Divine Strike: Necrotic (Melee)** is a [Death Domain](../../classes/subclasses/death-domain.md) cleric weapon action and reaction that deals extra necrotic damage upon a melee weapon strike.

## Description

Deal an additional 1d8 [Necrotic](../../core-rules/damage-types/necrotic.md).

## Properties

- **Cost**: [Action](../../core-rules/resources.md)
- **Damage: 1~8**: Normal weapon damage+ 1d8 [Necrotic](../../core-rules/damage-types/necrotic.md)
- **Details**
  - Melee Weapon [Attack Roll](../../core-rules/attacks.md)
  - Melee: 1.5 m (5 ft)
  - Recharge: Per turn

## Technical details

UID

`Target_DivineStrike_Melee_Death`

Spell flags

[IsHarmful](../../spells/technical/isharmful-spell-flag.md), [IsMelee](../../spells/technical/ismelee-spell-flag.md)

## How to learn

This spell is a variation of:<br>[Divine Strike: Necrotic](divine-strike-necrotic.md)

## Notes

- This action can be triggered as a post-strike reaction (without spending a [Reaction](../../core-rules/resources.md)), similar to [Divine Smite](divine-smite.md).
- Refer to [Divine Strike](divine-strike.md) for details about this family of weapon actions.

## Bugs

- This attack is not correctly marked with a necrotic `DamageType` flag, which means it does not trigger certain effects which check for necrotic damage such as [Malefic Funghi](../passive/malefic-funghi.md).
- A hidden technical condition, which is responsible for applying a visual effect to struck targets, triggers the passives from [Boots of Stormy Clamour](../../equipment/footwear/boots-of-stormy-clamour.md), [Coldbrim Hat](../../equipment/headwear/coldbrim-hat.md), and [Diadem of Arcane Synergy](../../equipment/headwear/diadem-of-arcane-synergy.md).

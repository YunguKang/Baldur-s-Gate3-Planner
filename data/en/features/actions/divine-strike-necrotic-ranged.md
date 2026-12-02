---
id: divine-strike-necrotic-ranged
title_en: 'Divine Strike: Necrotic (Ranged)'
section: features/actions
source_url: https://bg3.wiki/wiki/Divine_Strike:_Necrotic_(Ranged)
source_revision: 417832
source_lastmod: '2026-11-24T18:58:26Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Weapon actions
- Ranged weapon attacks
- Actions
- Sources of Necrotic damage
- Bugs
- Patch 8 content
properties:
  Cost: Action
  'Damage: 1~8': Normal weapon damage + 1d8 Necrotic
  Details:
  - Ranged Weapon Attack Roll
  - 'Range: 18 m (60 ft)'
  - 'Recharge: Per turn'
---

# Divine Strike: Necrotic (Ranged)

> This article is about the ranged version. For the melee version, see [Divine Strike: Necrotic (Melee)](divine-strike-necrotic-melee.md). For general information about the feature, see [Divine Strike](divine-strike.md).

**Divine Strike: Necrotic (Ranged)** is a [Death Domain](../../classes/subclasses/death-domain.md) cleric weapon action and reaction that deals extra necrotic damage upon a ranged weapon strike.

## Description

Deal an additional 1d8 [Necrotic](../../core-rules/damage-types/necrotic.md).

## Properties

- **Cost**: [Action](../../core-rules/resources.md)
- **Damage: 1~8**: Normal weapon damage+ 1d8 [Necrotic](../../core-rules/damage-types/necrotic.md)
- **Details**
  - Ranged Weapon [Attack Roll](../../core-rules/attacks.md)
  - Range: 18 m (60 ft)
  - Recharge: Per turn

## How to learn

This spell is a variation of:<br>[Divine Strike: Necrotic](divine-strike-necrotic.md)

## Notes

- This action can be triggered as a post-strike reaction (without spending a [Reaction](../../core-rules/resources.md)), similar to [Divine Smite](divine-smite.md).
- Refer to [Divine Strike](divine-strike.md) for details about this family of weapon actions.

## Bugs

- When wielding two [Hand Crossbows](../../equipment/other/hand-crossbows.md) and [Dual Wielding](../passive/dual-wielder.md) toggle is enabled, this attack consumes both an [Action](../../core-rules/resources.md) and [Bonus Action](../../core-rules/resources.md), but the offhand attack does not occur.
- This attack is incorrectly marked with a piercing `DamageType` flag, rather than necrotic, which means it does not trigger certain effects which check for necrotic damage such as [Malefic Funghi](../passive/malefic-funghi.md).
- A hidden technical condition, which is responsible for applying a visual effect to struck targets, triggers the passives from [Boots of Stormy Clamour](../../equipment/footwear/boots-of-stormy-clamour.md), [Coldbrim Hat](../../equipment/headwear/coldbrim-hat.md), and [Diadem of Arcane Synergy](../../equipment/headwear/diadem-of-arcane-synergy.md).

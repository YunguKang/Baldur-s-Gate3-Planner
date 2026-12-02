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

> This article is about the ranged version. For the melee version, see [Divine Strike: Necrotic (Melee)](https://bg3.wiki/wiki/Divine_Strike:_Necrotic_(Melee)). For general information about the feature, see [Divine Strike](https://bg3.wiki/wiki/Divine_Strike).

**Divine Strike: Necrotic (Ranged)** is a [Death Domain](https://bg3.wiki/wiki/Death_Domain) cleric weapon action and reaction that deals extra necrotic damage upon a ranged weapon strike.

## Description

Deal an additional 1d8 [Necrotic](https://bg3.wiki/wiki/Necrotic).

## Properties

- **Cost**: [Action](https://bg3.wiki/wiki/Resources#Action)
- **Damage: 1~8**: Normal weapon damage+ 1d8 [Necrotic](https://bg3.wiki/wiki/Necrotic)
- **Details**
  - Ranged Weapon [Attack Roll](https://bg3.wiki/wiki/Attack_Roll)
  - Range: 18 m (60 ft)
  - Recharge: Per turn

## How to learn

This spell is a variation of:<br>[Divine Strike: Necrotic](https://bg3.wiki/wiki/Divine_Strike:_Necrotic)

## Notes

- This action can be triggered as a post-strike reaction (without spending a [Reaction](https://bg3.wiki/wiki/Resources#Reaction)), similar to [Divine Smite](https://bg3.wiki/wiki/Divine_Smite).
- Refer to [Divine Strike](https://bg3.wiki/wiki/Divine_Strike) for details about this family of weapon actions.

## Bugs

- When wielding two [Hand Crossbows](https://bg3.wiki/wiki/Hand_Crossbows) and [Dual Wielding](https://bg3.wiki/wiki/Dual_Wielder) toggle is enabled, this attack consumes both an [Action](https://bg3.wiki/wiki/Resources#Action) and [Bonus Action](https://bg3.wiki/wiki/Resources#Bonus_Action), but the offhand attack does not occur.
- This attack is incorrectly marked with a piercing `DamageType` flag, rather than necrotic, which means it does not trigger certain effects which check for necrotic damage such as [Malefic Funghi](https://bg3.wiki/wiki/Malefic_Funghi).
- A hidden technical condition, which is responsible for applying a visual effect to struck targets, triggers the passives from [Boots of Stormy Clamour](https://bg3.wiki/wiki/Boots_of_Stormy_Clamour), [Coldbrim Hat](https://bg3.wiki/wiki/Coldbrim_Hat), and [Diadem of Arcane Synergy](https://bg3.wiki/wiki/Diadem_of_Arcane_Synergy).

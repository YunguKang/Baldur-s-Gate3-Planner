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

> This article is about the melee version. For the ranged version, see [Divine Strike: Necrotic (Ranged)](https://bg3.wiki/wiki/Divine_Strike:_Necrotic_(Ranged)). For general information about the feature, see [Divine Strike](https://bg3.wiki/wiki/Divine_Strike).

**Divine Strike: Necrotic (Melee)** is a [Death Domain](https://bg3.wiki/wiki/Death_Domain) cleric weapon action and reaction that deals extra necrotic damage upon a melee weapon strike.

## Description

Deal an additional 1d8 [Necrotic](https://bg3.wiki/wiki/Necrotic).

## Properties

- **Cost**: [Action](https://bg3.wiki/wiki/Resources#Action)
- **Damage: 1~8**: Normal weapon damage+ 1d8 [Necrotic](https://bg3.wiki/wiki/Necrotic)
- **Details**
  - Melee Weapon [Attack Roll](https://bg3.wiki/wiki/Attack_Roll)
  - Melee: 1.5 m (5 ft)
  - Recharge: Per turn

## Technical details

UID

`Target_DivineStrike_Melee_Death`

Spell flags

[IsHarmful](https://bg3.wiki/wiki/IsHarmful_(spell_flag)), [IsMelee](https://bg3.wiki/wiki/IsMelee_(spell_flag))

## How to learn

This spell is a variation of:<br>[Divine Strike: Necrotic](https://bg3.wiki/wiki/Divine_Strike:_Necrotic)

## Notes

- This action can be triggered as a post-strike reaction (without spending a [Reaction](https://bg3.wiki/wiki/Resources#Reaction)), similar to [Divine Smite](https://bg3.wiki/wiki/Divine_Smite).
- Refer to [Divine Strike](https://bg3.wiki/wiki/Divine_Strike) for details about this family of weapon actions.

## Bugs

- This attack is not correctly marked with a necrotic `DamageType` flag, which means it does not trigger certain effects which check for necrotic damage such as [Malefic Funghi](https://bg3.wiki/wiki/Malefic_Funghi).
- A hidden technical condition, which is responsible for applying a visual effect to struck targets, triggers the passives from [Boots of Stormy Clamour](https://bg3.wiki/wiki/Boots_of_Stormy_Clamour), [Coldbrim Hat](https://bg3.wiki/wiki/Coldbrim_Hat), and [Diadem of Arcane Synergy](https://bg3.wiki/wiki/Diadem_of_Arcane_Synergy).

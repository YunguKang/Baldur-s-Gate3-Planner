---
id: synaptic-discharge-us
title_en: Synaptic Discharge (Us)
section: features/actions
source_url: https://bg3.wiki/wiki/Synaptic_Discharge_(Us)
source_revision: 441498
source_lastmod: '2026-11-28T13:28:54Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Class actions
- Ranged unarmed attacks
- Actions
- Sources of Psychic damage
- Bugs
uids:
- Projectile_SynapticDischarge_IntDev_Colony
properties:
  Cost: Action
  'Damage: 5~26': 3d8 + 2 Psychic
  Details:
  - Ranged Unarmed Attack Roll
  - 'Range: 18 m (60 ft)'
  - 'Recharge: Per turn'
---

# Synaptic Discharge (Us)

> This article is about the attack used by non-lobotomised Us. For the version used by normal Intellect Devourers and Us when lobotomised, see [Synaptic Discharge](https://bg3.wiki/wiki/Synaptic_Discharge).

**Synaptic Discharge** is an action used by [Us](https://bg3.wiki/wiki/Us) when summoned by [Conjure Us](https://bg3.wiki/wiki/Conjure_Us). It is a ranged attack that deals significant [Psychic](https://bg3.wiki/wiki/Psychic) damage. If Us is [Lobotomised](https://bg3.wiki/wiki/Lobotomised) in the prologue, it will instead have the [weaker version](https://bg3.wiki/wiki/Synaptic_Discharge) used by normal [Intellect Devourers](https://bg3.wiki/wiki/Intellect_Devourer).

## Description

Expel a wave of telepathic energy.

## Properties

- **Cost**: [Action](https://bg3.wiki/wiki/Resources#Action)
- **Damage: 5~26**: 3d8 + 2 [Psychic](https://bg3.wiki/wiki/Psychic)
- **Details**
  - Ranged Unarmed [Attack Roll](https://bg3.wiki/wiki/Attack_Roll)
  - Range: 18 m (60 ft)
  - Recharge: Per turn

## Technical details

UID

`Projectile_SynapticDischarge_IntDev_Colony`

Spell flags

[IgnoreSilence](https://bg3.wiki/wiki/IgnoreSilence_(spell_flag)), [IsEnemySpell](https://bg3.wiki/wiki/IsEnemySpell_(spell_flag))

## How to learn

Used by creatures: [Us](https://bg3.wiki/wiki/Us)

## Bugs

- Despite dealing damage, this spell lacks the [IsHarmful](https://bg3.wiki/wiki/IsHarmful_(spell_flag)) flag, meaning it can target creatures protected by [Sanctuary](https://bg3.wiki/wiki/Sanctuary_(condition)) and doesn't break [Charmed](https://bg3.wiki/wiki/Charmed).

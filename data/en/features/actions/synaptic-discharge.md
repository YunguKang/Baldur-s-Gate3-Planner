---
id: synaptic-discharge
title_en: Synaptic Discharge
section: features/actions
source_url: https://bg3.wiki/wiki/Synaptic_Discharge
source_revision: 441499
source_lastmod: '2026-11-28T13:23:43Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Class actions
- Ranged unarmed attacks
- Actions
- Sources of Psychic damage
- Bugs
uids:
- Projectile_SynapticDischarge_IntDev
properties:
  Cost: Action
  'Damage: 3~8': 1d6 + 2 Psychic
  Details:
  - Ranged Unarmed Attack Roll
  - 'Range: 18 m (60 ft)'
  - 'Recharge: Per turn'
---

# Synaptic Discharge

**Synaptic Discharge** is an action used by [Intellect Devourers](https://bg3.wiki/wiki/Intellect_Devourer) to deal ranged psychic damage.

## Description

Expel a wave of telepathic energy.

## Properties

- **Cost**: [Action](https://bg3.wiki/wiki/Resources#Action)
- **Damage: 3~8**: 1d6 + 2 [Psychic](https://bg3.wiki/wiki/Psychic)
- **Details**
  - Ranged Unarmed [Attack Roll](https://bg3.wiki/wiki/Attack_Roll)
  - Range: 18 m (60 ft)
  - Recharge: Per turn

## Technical details

UID

`Projectile_SynapticDischarge_IntDev`

Spell flags

[IgnoreSilence](https://bg3.wiki/wiki/IgnoreSilence_(spell_flag)), [IsEnemySpell](https://bg3.wiki/wiki/IsEnemySpell_(spell_flag))

## How to learn

Used by creatures: [Intellect Devourer](https://bg3.wiki/wiki/Intellect_Devourer)

## Notes

- This ability was available to [Aberrant Shape](https://bg3.wiki/wiki/Aberrant_Shape) [Druids](https://bg3.wiki/wiki/Druid) in [Early Access](https://bg3.wiki/wiki/Early_Access).
- This version of the ability is only used by [Us](https://bg3.wiki/wiki/Us) if it was [Lobotomised](https://bg3.wiki/wiki/Lobotomised) in the prologue. If Us was not lobotomised, it will have a [much stronger](https://bg3.wiki/wiki/Synaptic_Discharge_(Us)) version of the attack.

## Bugs

- Despite dealing damage, this spell lacks the [IsHarmful](https://bg3.wiki/wiki/IsHarmful_(spell_flag)) flag, meaning it can target creatures protected by [Sanctuary](https://bg3.wiki/wiki/Sanctuary_(condition)) and doesn't break [Charmed](https://bg3.wiki/wiki/Charmed).

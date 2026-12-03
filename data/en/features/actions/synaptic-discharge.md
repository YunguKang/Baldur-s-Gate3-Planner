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

**Synaptic Discharge** is an action used by [Intellect Devourers](../../creatures/intellect-devourer.md) to deal ranged psychic damage.

## Description

Expel a wave of telepathic energy.

## Properties

- **Cost**: [Action](../../core-rules/resources.md)
- **Damage: 3~8**: 1d6 + 2 [Psychic](../../core-rules/damage-types/psychic.md)
- **Details**
  - Ranged Unarmed [Attack Roll](../../core-rules/attacks.md)
  - Range: 18 m (60 ft)
  - Recharge: Per turn

## Technical details

UID

`Projectile_SynapticDischarge_IntDev`

Spell flags

[IgnoreSilence](../../spells/technical/ignoresilence-spell-flag.md), [IsEnemySpell](../../spells/technical/isenemyspell-spell-flag.md)

## How to learn

Used by creatures: [Intellect Devourer](../../creatures/intellect-devourer.md)

## Notes

- This ability was available to [Aberrant Shape](aberrant-shape.md) [Druids](../../classes/druid.md) in [Early Access](../../meta/early-access.md).
- This version of the ability is only used by [Us](../../creatures/us.md) if it was [Lobotomised](../../conditions/lobotomised.md) in the prologue. If Us was not lobotomised, it will have a [much stronger](synaptic-discharge-us.md) version of the attack.

## Bugs

- Despite dealing damage, this spell lacks the [IsHarmful](../../spells/technical/isharmful-spell-flag.md) flag, meaning it can target creatures protected by [Sanctuary](../../conditions/sanctuary-condition.md) and doesn't break [Charmed](../../conditions/charmed.md).

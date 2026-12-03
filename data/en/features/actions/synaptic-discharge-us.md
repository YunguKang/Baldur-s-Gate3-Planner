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

> This article is about the attack used by non-lobotomised Us. For the version used by normal Intellect Devourers and Us when lobotomised, see [Synaptic Discharge](synaptic-discharge.md).

**Synaptic Discharge** is an action used by [Us](../../creatures/us.md) when summoned by [Conjure Us](../../spells/level-0/conjure-us.md). It is a ranged attack that deals significant [Psychic](../../core-rules/damage-types/psychic.md) damage. If Us is [Lobotomised](../../conditions/lobotomised.md) in the prologue, it will instead have the [weaker version](synaptic-discharge.md) used by normal [Intellect Devourers](../../creatures/intellect-devourer.md).

## Description

Expel a wave of telepathic energy.

## Properties

- **Cost**: [Action](../../core-rules/resources.md)
- **Damage: 5~26**: 3d8 + 2 [Psychic](../../core-rules/damage-types/psychic.md)
- **Details**
  - Ranged Unarmed [Attack Roll](../../core-rules/attacks.md)
  - Range: 18 m (60 ft)
  - Recharge: Per turn

## Technical details

UID

`Projectile_SynapticDischarge_IntDev_Colony`

Spell flags

[IgnoreSilence](../../spells/technical/ignoresilence-spell-flag.md), [IsEnemySpell](../../spells/technical/isenemyspell-spell-flag.md)

## How to learn

Used by creatures: [Us](../../creatures/us.md)

## Bugs

- Despite dealing damage, this spell lacks the [IsHarmful](../../spells/technical/isharmful-spell-flag.md) flag, meaning it can target creatures protected by [Sanctuary](../../conditions/sanctuary-condition.md) and doesn't break [Charmed](../../conditions/charmed.md).

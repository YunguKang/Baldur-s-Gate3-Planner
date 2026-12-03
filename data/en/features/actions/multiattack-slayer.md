---
id: multiattack-slayer
title_en: Multiattack (Slayer)
section: features/actions
source_url: https://bg3.wiki/wiki/Multiattack_(Slayer)
source_revision: 421172
source_lastmod: '2026-11-28T13:27:35Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Class actions
- Melee unarmed attacks
- Actions
- Sources of Slashing damage
- Bugs
- Slayer actions
uids:
- Target_Multiattack_Slayer
properties:
  Cost: Action
  'Damage: 4~16': 1d4 Slashing + 1d4 Slashing + 1d4 Slashing + 1d4 Slashing
  Details:
  - Melee Unarmed Attack Roll
  - 'Melee: 1.5 m (5 ft)'
  - 'Recharge: Per turn'
---

# Multiattack (Slayer)

> This article is about the Multiattack action used by the Slayer. For other uses, see [Multiattack (disambiguation)](https://bg3.wiki/wiki/Multiattack_(disambiguation)).

**Multiattack** is a class action that allows the [Slayer](../../creatures/slayer.md) to attack an enemy four times, with each hit potentially doing more depending on if the target is bleeding or dazed.

## Description

Lash out with your claws, rending foes to screeching slivers.

If the target is [Bleeding](../../conditions/bleeding.md), you deal an additional [Strength](../../core-rules/abilities/strength.md) [modifier](../../core-rules/abilities.md) damage per hit.

If the target is [Dazed](../../conditions/dazed.md), the attack will be a [Critical Hit](../../core-rules/critical-hit.md).

## Properties

- **Cost**: [Action](../../core-rules/resources.md)
- **Damage: 4~16**: 1d4 [Slashing](../../core-rules/damage-types/slashing.md)+ 1d4 [Slashing](../../core-rules/damage-types/slashing.md)+ 1d4 [Slashing](../../core-rules/damage-types/slashing.md)+ 1d4 [Slashing](../../core-rules/damage-types/slashing.md)
- **Details**
  - Melee Unarmed [Attack Roll](../../core-rules/attacks.md)
  - Melee: 1.5 m (5 ft)
  - Recharge: Per turn

Against [Bleeding](../../conditions/bleeding.md) creatures, the damage is

Damage: 4~16 + modifiers1d4 + [Strength modifier](../../core-rules/abilities/strength.md) [Slashing](../../core-rules/damage-types/slashing.md)+ 1d4 + [Strength modifier](../../core-rules/abilities/strength.md) [Slashing](../../core-rules/damage-types/slashing.md)+ 1d4 + [Strength modifier](../../core-rules/abilities/strength.md) [Slashing](../../core-rules/damage-types/slashing.md)+ 1d4 + [Strength modifier](../../core-rules/abilities/strength.md) [Slashing](../../core-rules/damage-types/slashing.md)

## Technical details

UID

`Target_Multiattack_Slayer`

Spell flags

[IsEnemySpell](../../spells/technical/isenemyspell-spell-flag.md), [IsHarmful](../../spells/technical/isharmful-spell-flag.md), [IsMelee](../../spells/technical/ismelee-spell-flag.md)

## How to learn

Used by creatures: [Slayer](../../creatures/slayer.md)

## Notes

- Contrary to other [Multiattacks](../../disambiguation/multiattack.md), this attack does not add the Slayer's Strength modifier to any of its damage rolls unless the target is Bleeding.

## Bugs

- The description for this ability states it conditionally deals an additional 4d6 [Slashing](../../core-rules/damage-types/slashing.md) damage, but this is an analog for the additional Strength modifier damage when the target is Bleeding.

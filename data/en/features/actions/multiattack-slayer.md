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

**Multiattack** is a class action that allows the [Slayer](https://bg3.wiki/wiki/Slayer) to attack an enemy four times, with each hit potentially doing more depending on if the target is bleeding or dazed.

## Description

Lash out with your claws, rending foes to screeching slivers.

If the target is [Bleeding](https://bg3.wiki/wiki/Bleeding), you deal an additional [Strength](https://bg3.wiki/wiki/Strength) [modifier](https://bg3.wiki/wiki/Ability_scores#Ability_score_modifiers) damage per hit.

If the target is [Dazed](https://bg3.wiki/wiki/Dazed), the attack will be a [Critical Hit](https://bg3.wiki/wiki/Critical_Hit).

## Properties

- **Cost**: [Action](https://bg3.wiki/wiki/Resources#Action)
- **Damage: 4~16**: 1d4 [Slashing](https://bg3.wiki/wiki/Slashing)+ 1d4 [Slashing](https://bg3.wiki/wiki/Slashing)+ 1d4 [Slashing](https://bg3.wiki/wiki/Slashing)+ 1d4 [Slashing](https://bg3.wiki/wiki/Slashing)
- **Details**
  - Melee Unarmed [Attack Roll](https://bg3.wiki/wiki/Attack_Roll)
  - Melee: 1.5 m (5 ft)
  - Recharge: Per turn

Against [Bleeding](https://bg3.wiki/wiki/Bleeding) creatures, the damage is

Damage: 4~16 + modifiers1d4 + [Strength modifier](https://bg3.wiki/wiki/Strength#Strength_modifier_chart) [Slashing](https://bg3.wiki/wiki/Slashing)+ 1d4 + [Strength modifier](https://bg3.wiki/wiki/Strength#Strength_modifier_chart) [Slashing](https://bg3.wiki/wiki/Slashing)+ 1d4 + [Strength modifier](https://bg3.wiki/wiki/Strength#Strength_modifier_chart) [Slashing](https://bg3.wiki/wiki/Slashing)+ 1d4 + [Strength modifier](https://bg3.wiki/wiki/Strength#Strength_modifier_chart) [Slashing](https://bg3.wiki/wiki/Slashing)

## Technical details

UID

`Target_Multiattack_Slayer`

Spell flags

[IsEnemySpell](https://bg3.wiki/wiki/IsEnemySpell_(spell_flag)), [IsHarmful](https://bg3.wiki/wiki/IsHarmful_(spell_flag)), [IsMelee](https://bg3.wiki/wiki/IsMelee_(spell_flag))

## How to learn

Used by creatures: [Slayer](https://bg3.wiki/wiki/Slayer)

## Notes

- Contrary to other [Multiattacks](https://bg3.wiki/wiki/Multiattack), this attack does not add the Slayer's Strength modifier to any of its damage rolls unless the target is Bleeding.

## Bugs

- The description for this ability states it conditionally deals an additional 4d6 [Slashing](https://bg3.wiki/wiki/Slashing) damage, but this is an analog for the additional Strength modifier damage when the target is Bleeding.

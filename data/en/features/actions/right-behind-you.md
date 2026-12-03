---
id: right-behind-you
title_en: Right Behind You
section: features/actions
source_url: https://bg3.wiki/wiki/Right_Behind_You
source_revision: 449300
source_lastmod: '2026-11-28T13:28:47Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Reactions defined in other pages
- Class actions
- Melee weapon attacks
- Reactions
- Sources of Necrotic damage
- Bugs
- Patch 8 content
uids:
- Target_RightBehindYou_Specter
- Interrupt_RightBehindYou
- Interrupt_RightBehindYou_Hound
- Interrupt_RightBehindYou
properties:
  Cost: Reaction
  'Damage: 1~12 + modifiers': 1d12 + Summoner's Charisma modifier Necrotic
  Details:
  - Melee Weapon Attack Roll
  - 'Range: 18 m (60 ft)'
---

# Right Behind You

**Right Behind You** is a special class action/reaction available to the [Feeble Spectre](../../creatures/feeble-spectre.md), the [Mundane Spectre](../../creatures/mundane-spectre.md), and the [Primordial Spectre](../../creatures/primordial-spectre.md). It can additionally be acquired by [Nimbus](../../creatures/nimbus.md) by moving adjacent to an accursed spectre.

## Description

Materialise next to your summoner's victim.

## Properties

- **Cost**: [Reaction](../../core-rules/resources.md)
- **Damage: 1~12 + modifiers**: 1d12 + Summoner's Charisma modifier [Necrotic](../../core-rules/damage-types/necrotic.md)
- **Details**
  - Melee Weapon [Attack Roll](../../core-rules/attacks.md)
  - Range: 18 m (60 ft)

## Technical details

UIDs

`Target_RightBehindYou_Specter`

Actual attack ability

`Interrupt_RightBehindYou`

Reaction which triggers the attack

`Interrupt_RightBehindYou_Hound`

Version of the reaction granted to Nimbus

Spell flags

[IsHarmful](../../spells/technical/isharmful-spell-flag.md)

## Reaction: Right Behind You

Right Behind You (Reaction)

When your warlock attacks a target, materialise next to that target.

- Ask
- UID `Interrupt_RightBehindYou`

## How to learn

Used by creatures: [Feeble Spectre](../../creatures/feeble-spectre.md), [Mundane Spectre](../../creatures/mundane-spectre.md), [Primordial Spectre](../../creatures/primordial-spectre.md), and [Nimbus](../../creatures/nimbus.md)

## Notes

- This reaction is triggered when the [Hexblade](../../classes/subclasses/the-hexblade.md) hits a target with a [Hexed Weapon](../../conditions/hexed-weapon.md).
- When Nimbus moves within 3 m (10 ft) of an [Accursed Spectre](../passive/accursed-spectre-passive-feature.md), he gains the [Shadow Infusion](../../conditions/shadow-infusion-hound-of-ill-omen.md) condition that grants this reaction until a long rest. This version of the reaction is triggered when the sorcerer hits a target with any melee weapon attack and does not require a [Hexed Weapon](../../conditions/hexed-weapon.md). Additionally, the damage is just 1d12 [Necrotic](../../core-rules/damage-types/necrotic.md) without the bonus from the summoner's Charisma modifier.

## Bugs

- This reaction triggers on a killing blow, automatically spending the Reaction point of the summoned creature without providing any effect.

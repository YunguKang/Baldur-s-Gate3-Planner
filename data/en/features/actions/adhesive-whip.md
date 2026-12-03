---
id: adhesive-whip
title_en: Adhesive Whip
section: features/actions
source_url: https://bg3.wiki/wiki/Adhesive_Whip
source_revision: 318051
source_lastmod: '2026-11-28T13:28:04Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Class actions
- Dexterity saving throws
- Bonus actions
- Actions that push or pull
uids:
- Target_ThornWhip_ShadowMound_ExtraRange
- Target_ThornWhip_ShadowMound
properties:
  Cost: Bonus Action
  Details:
  - DEX Save (Spell save DC)
  - 'Range: 15 m (50 ft)'
  - 'Pulls: 15 m (50 ft)'
  - 'Targets: 1 enemy at least 6 m (20 ft) away.'
---

# Adhesive Whip

**Adhesive Whip** is a class action available to the [Shadow-Cursed Shambling Mound](../../creatures/shadow-cursed-shambling-mound.md) that allows it to pull enemies closer towards it, in order to restrain and digest them.

## Description

Seize a target to drag it towards you and possibly make it fall [Prone](../../conditions/prone.md).

## Properties

- **Cost**: [Bonus Action](../../core-rules/resources.md)
- **Details**
  - [DEX](../../core-rules/abilities/dexterity.md) [Save](../../core-rules/saving-throws.md) ([Spell save DC](../../core-rules/dice-rolls.md))
  - Range: 15 m (50 ft)
  - Pulls: 15 m (50 ft)
  - Targets: 1 enemy at least 6 m (20 ft) away.

## Technical details

UIDs

`Target_ThornWhip_ShadowMound_ExtraRange`

`Target_ThornWhip_ShadowMound`

Spell flags

[AddFallDamageOnLand](../../spells/technical/addfalldamageonland-spell-flag.md), [IsEnemySpell](../../spells/technical/isenemyspell-spell-flag.md), [IsHarmful](../../spells/technical/isharmful-spell-flag.md)

## Condition: Prone

**[Prone](../../conditions/prone.md)**

Duration: 2 turns

[DEX](../../core-rules/abilities/dexterity.md) [Save](../../core-rules/saving-throws.md) ([Spell save DC](../../core-rules/dice-rolls.md))

- Can't move or take [Actions](../../core-rules/resources.md), [Bonus Actions](../../core-rules/resources.md), or [Reactions](../../core-rules/resources.md), and has [Disadvantage](../../core-rules/advantage.md) on [Strength](../../core-rules/abilities/strength.md) and [Dexterity](../../core-rules/abilities/dexterity.md) [Saving Throws](../../core-rules/saving-throws.md).
- Attacks against a Prone creature have [Advantage](../../core-rules/advantage.md) if they're made within 3 m (10 ft) of the creature.
- A Prone creature must spend half its [Movement Speed](../../core-rules/resources.md) to stand up.
- Falling Prone immediately ends [Concentration](../../core-rules/concentration.md).
- If a creatures falls Prone on its turn, the turn immediately ends.

## How to learn

Used by creatures: [Shadow-Cursed Shambling Mound](../../creatures/shadow-cursed-shambling-mound.md)

## Notes

- The Shambling Mound has access to two versions of this ability which differ in range.
  - The shorter range version can target enemies between 6 m (20 ft) and 9 m (30 ft) away and pulls the target 9 m (30 ft) closer.
  - The longer range version can target enemies between 9 m (30 ft) and 15 m (50 ft) away and pulls the target 15 m (50 ft) closer.
  - The AI prioritizes using the longer range version.

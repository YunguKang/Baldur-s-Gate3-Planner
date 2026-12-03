---
id: mindsteal-tempest
title_en: Mindsteal Tempest
section: features/actions
source_url: https://bg3.wiki/wiki/Mindsteal_Tempest
source_revision: 444179
source_lastmod: '2026-11-28T13:28:21Z'
retrieved: '2026-12-03'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Class actions
- Intelligence saving throws
- Actions
uids:
- Shout_CRE_GithyankiInquisitor_Mindsteal_Tempest
- Projectile_CRE_GithyankiInquisitor_Mindsteal_Tempest
- Projectile_CRE_GithyankiInquisitor_Mindsteal_Tempest_Allies
properties:
  Cost: Action
  Details:
  - INT Save (Spell save DC)
  - 'Range: 20 m (67 ft)'
  - 'AoE: 40 m (133 ft) Radius'
  - 'Recharge: Per combat'
---

# Mindsteal Tempest

> See also: [Mindsteal Link](mindsteal-link.md)

**Mindsteal Tempest** is a class action used by [Ch'r'ai W'wargaz](https://bg3.wiki/wiki/Ch'r'ai_W'wargaz) that forces a psychic connection upon those around him. It is an area of effect version of [Mindsteal Link](mindsteal-link.md) that is usable once per combat.

## Description

Force a psychic connection on those around you. Use [Mindsteal Link](mindsteal-link.md) on all nearby creatures.

You gain a +1 bonus to your [Armour Class](../../core-rules/armour-class.md) and deal an additional 1d4 [Psychic](../../core-rules/damage-types/psychic.md) with weapon attacks.

The target receives a -2 penalty to its Armour Class and becomes [Vulnerable](../../core-rules/resistances.md) to Psychic damage.

## Properties

- **Cost**: [Action](../../core-rules/resources.md)
- **Details**
  - [INT](../../core-rules/abilities/intelligence.md) [Save](../../core-rules/saving-throws.md) ([Spell save DC](../../core-rules/dice-rolls.md))
  - Range: 20 m (67 ft)
  - AoE: 40 m (133 ft) Radius
  - Recharge: Per combat

## Technical details

UIDs

`Shout_CRE_GithyankiInquisitor_Mindsteal_Tempest`

Actual action

`Projectile_CRE_GithyankiInquisitor_Mindsteal_Tempest`

AoE which affects enemies

`Projectile_CRE_GithyankiInquisitor_Mindsteal_Tempest_Allies`

AoE which affects allies

Spell flags

[IsEnemySpell](../../spells/technical/isenemyspell-spell-flag.md)

## Condition: Mindsteal Link (source, condition)

**[Mindsteal Link](../../conditions/mindsteal-link-source-condition.md)**

- Leeching the psychic energy of those around him.
- Receives a +1 bonus to [Armour Class](../../core-rules/armour-class.md) and deals an additional 1d4 [Psychic](../../core-rules/damage-types/psychic.md) per creature he's connected to.

## Condition: Mindsteal Link (target, condition)

**[Mindsteal Link](../../conditions/mindsteal-link-target-condition.md)**

[INT](../../core-rules/abilities/intelligence.md) [Save](../../core-rules/saving-throws.md) ([Spell save DC](../../core-rules/dice-rolls.md))

- Being drained by [Ch'r'ai W'wargaz](https://bg3.wiki/wiki/Ch'r'ai_W'wargaz).
- Received a -2 penalty on its [Armour Class](../../core-rules/armour-class.md) and is [Vulnerable](../../core-rules/resistances.md) to Psychic damage.
- Condition ends when the affected entity damages Ch'r'ai W'wargaz.

## How to learn

Used by creatures: [Ch'r'ai W'wargaz](https://bg3.wiki/wiki/Ch'r'ai_W'wargaz)

## Notes

- This action also affects all of W'wargaz's allies except the [Mind-Claws of Tu'narath](../../creatures/mind-claw-of-tunarath.md). His allies do not make saving throws to avoid the effect and automatically accept the [Mindsteal Link](../../conditions/mindsteal-link-target-condition.md).

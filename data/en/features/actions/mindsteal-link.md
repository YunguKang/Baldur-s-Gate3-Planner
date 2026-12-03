---
id: mindsteal-link
title_en: Mindsteal Link
section: features/actions
source_url: https://bg3.wiki/wiki/Mindsteal_Link
source_revision: 444029
source_lastmod: '2026-11-28T13:27:46Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Class actions
- Intelligence saving throws
- Actions
uids:
- Projectile_CRE_GithyankiInquisitor_Mindsteal_Link
properties:
  Cost: Action
  Details:
  - INT Save (Spell save DC)
  - 'Range: 20 m (67 ft)'
---

# Mindsteal Link

> See also: [Mindsteal Tempest](mindsteal-tempest.md)

**Mindsteal Link** is a free action used by [Ch'r'ai W'wargaz](https://bg3.wiki/wiki/Ch'r'ai_W'wargaz) which leeches his foe's psychic energy to make him stronger, and the foe weaker. In [Honour mode](../../core-rules/difficulty.md), W'wargaz can additionally use this action as a free reaction whenever his [Mind-Claw of Tu'narath](../../creatures/mind-claw-of-tunarath.md) strike an enemy.

## Description

Leech off a foe's psychic energy to make them more vulnerable and strengthen yourself.

You gain a +1 bonus to your [Armour Class](../../core-rules/armour-class.md) and deal an additional 1d4 [Psychic](../../core-rules/damage-types/psychic.md) with weapon attacks.

The target receives a -2 penalty to its Armour Class and becomes [Vulnerable](../../core-rules/resistances.md) to Psychic damage.

The spell ends if the target damages the spellcaster.

## Properties

- **Cost**: [Action](../../core-rules/resources.md)
- **Details**
  - [INT](../../core-rules/abilities/intelligence.md) [Save](../../core-rules/saving-throws.md) ([Spell save DC](../../core-rules/dice-rolls.md))
  - Range: 20 m (67 ft)

## Technical details

UIDs

`Projectile_CRE_GithyankiInquisitor_Mindsteal_Link`

Normal action

Spell flags

[HasHighGroundRangeExtension](../../spells/technical/hashighgroundrangeextension-spell-flag.md), [IsEnemySpell](../../spells/technical/isenemyspell-spell-flag.md), [RangeIgnoreVerticalThreshold](../../spells/technical/rangeignoreverticalthreshold-spell-flag.md)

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

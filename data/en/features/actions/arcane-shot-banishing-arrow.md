---
id: arcane-shot-banishing-arrow
title_en: 'Arcane Shot: Banishing Arrow'
section: features/actions
source_url: https://bg3.wiki/wiki/Arcane_Shot:_Banishing_Arrow
source_revision: 416030
source_lastmod: '2026-11-28T13:28:43Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Weapon actions
- Charisma saving throws
- Ranged weapon attacks
- Actions
- Patch 8 content
uids:
- Projectile_ArcaneShot_BanishingArrow
properties:
  Cost: Action
  Cost on hit: Arcane Arrow
  Damage: Normal weapon damage
  Details:
  - Ranged Weapon Attack Roll
  - CHA Save (Spell save DC)
  - 'Range: Normal weapon range'
---

# Arcane Shot: Banishing Arrow

**Arcane Shot: Banishing Arrow** is a special arcane arrow attack available to [Arcane Archers](../../classes/subclasses/arcane-archer.md) which can potentially banish the target temporarily to a different plane of existence.

## Description

Use Abjuration magic to potentially [Banish](../../conditions/banished.md) your target to the Feywild.

## Properties

- **Cost**: [Action](../../core-rules/resources.md)
- **Cost on hit**: [Arcane Arrow](../other/arcane-arrow.md)
- **Damage**: Normal weapon damage
- **Details**
  - Ranged Weapon [Attack Roll](../../core-rules/attacks.md)
  - [CHA](../../core-rules/abilities/charisma.md) [Save](../../core-rules/saving-throws.md) ([Spell save DC](../../core-rules/dice-rolls.md))
  - Range: Normal weapon range

## Technical details

UID

`Projectile_ArcaneShot_BanishingArrow`

Spell flags

[HasHighGroundRangeExtension](../../spells/technical/hashighgroundrangeextension-spell-flag.md), [IsAttack](../../spells/technical/isattack-spell-flag.md), [IsHarmful](../../spells/technical/isharmful-spell-flag.md), [RangeIgnoreVerticalThreshold](../../spells/technical/rangeignoreverticalthreshold-spell-flag.md)

## Condition: Banished

**[Banished](../../conditions/banished.md)**

Duration: 2 turns

[CHA](../../core-rules/abilities/charisma.md) [Save](../../core-rules/saving-throws.md) ([Spell save DC](../../core-rules/dice-rolls.md))

- Banished from this plane of existence.
- Can't be targeted.
- Can't move or take [Actions](../../core-rules/resources.md), [Bonus Actions](../../core-rules/resources.md), or [Reactions](../../core-rules/resources.md)

## How to learn

Classes:

- Class level 3: [Arcane Archer](../../classes/subclasses/arcane-archer.md)

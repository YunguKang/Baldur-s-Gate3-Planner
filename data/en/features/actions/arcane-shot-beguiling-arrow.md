---
id: arcane-shot-beguiling-arrow
title_en: 'Arcane Shot: Beguiling Arrow'
section: features/actions
source_url: https://bg3.wiki/wiki/Arcane_Shot:_Beguiling_Arrow
source_revision: 416031
source_lastmod: '2026-11-28T13:28:43Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Weapon actions
- Wisdom saving throws
- Ranged weapon attacks
- Actions
- Sources of Psychic damage
- Bugs
- Patch 8 content
uids:
- Projectile_ArcaneShot_BeguilingArrow
properties:
  Cost: Action
  Cost on hit: Arcane Arrow
  'Damage: 2~12': Normal weapon damage + 2d6 Psychic
  Details:
  - Ranged Weapon Attack Roll
  - WIS Save (Spell save DC)
  - 'Range: Normal weapon range'
---

# Arcane Shot: Beguiling Arrow

**Arcane Shot: Beguiling Arrow** is a special arcane arrow attack available to [Arcane Archers](../../classes/subclasses/arcane-archer.md) which deals an extra 2d6 [Psychic](../../core-rules/damage-types/psychic.md) damage and potentially charms the target.

## Description

Use Enchantment magic to deal an additional 2d6 [Psychic](../../core-rules/damage-types/psychic.md) damage. Target must succeed a [Saving Throw](../../core-rules/saving-throws.md) or become [Charmed](../../conditions/charmed.md).

## Properties

- **Cost**: [Action](../../core-rules/resources.md)
- **Cost on hit**: [Arcane Arrow](../other/arcane-arrow.md)
- **Damage: 2~12**: Normal weapon damage+ 2d6 [Psychic](../../core-rules/damage-types/psychic.md)
- **Details**
  - Ranged Weapon [Attack Roll](../../core-rules/attacks.md)
  - [WIS](../../core-rules/abilities/wisdom.md) [Save](../../core-rules/saving-throws.md) ([Spell save DC](../../core-rules/dice-rolls.md))
  - Range: Normal weapon range

## Technical details

UID

`Projectile_ArcaneShot_BeguilingArrow`

Spell flags

[HasHighGroundRangeExtension](../../spells/technical/hashighgroundrangeextension-spell-flag.md), [IsAttack](../../spells/technical/isattack-spell-flag.md), [IsHarmful](../../spells/technical/isharmful-spell-flag.md), [RangeIgnoreVerticalThreshold](../../spells/technical/rangeignoreverticalthreshold-spell-flag.md)

## Condition: Charmed

**[Charmed](../../conditions/charmed.md)**

Duration: 2 turns

[WIS](../../core-rules/abilities/wisdom.md) [Save](../../core-rules/saving-throws.md) ([Spell save DC](../../core-rules/dice-rolls.md))

- Cannot attack the spellcaster. The spellcaster has [Advantage](../../core-rules/advantage.md) on [Charisma](../../core-rules/abilities/charisma.md) [Checks](../../core-rules/abilities.md) in dialogue.

## How to learn

Classes:

- Class level 3: [Arcane Archer](../../classes/subclasses/arcane-archer.md)

## Bugs

- Due to an incorrectly used `DamageBonus` function, the bonus damage that Arcane Shots deliver on striking an enemy is not doubled on a [critical hit](../../core-rules/critical-hit.md).

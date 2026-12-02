---
id: perilous-stakes
title_en: Perilous Stakes
section: features/illithid-powers
source_url: https://bg3.wiki/wiki/Perilous_Stakes
source_revision: 421760
source_lastmod: '2026-11-28T13:25:02Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Class actions
- Intelligence saving throws
- Actions
- Bugs
- Illithid Powers
- Sources of healing
uids:
- Target_TAD_PerilousStakes
properties:
  Cost: Action
  Details:
  - INT Save (Spell save DC)
  - 'Range: 9 m (30 ft)'
  - 'Recharge: Long rest'
  - 'Duration: 3 turns'
---

# Perilous Stakes

> This article is about the partial-illithid power. For the improved full-illithid version, see [Fierce Perilous Stakes](fierce-perilous-stakes.md).

**Perilous Stakes** is an [illithid power](illithid-powers.md) which causes a creature to heal when it attacks at the cost of making it [vulnerable](../../core-rules/resistances.md) to all damage. Outside of [Honour](../../core-rules/difficulty.md) mode, this can target any creature including enemies, but in Honour mode, it can only target allies.

## Description

Invest a creature with power that heals it when it attacks, but also makes it [Vulnerable](../../core-rules/resistances.md) to all damage.

## Properties

- **Cost**: [Action](../../core-rules/resources.md)
- **Details**
  - [INT](../../core-rules/abilities/intelligence.md) [Save](../../core-rules/saving-throws.md) ([Spell save DC](../../core-rules/dice-rolls.md))
  - Range: 9 m (30 ft)
  - Recharge: [Long rest](../../core-rules/resting.md)
  - Duration: 3 turns

## Technical details

UID

`Target_TAD_PerilousStakes`

Spell flags

DisableBlood, [IsHarmful](https://bg3.wiki/wiki/IsHarmful_(spell_flag))

## Condition: Perilous Stakes

**[Perilous Stakes](https://bg3.wiki/wiki/Perilous_Stakes_(condition))**

Duration: 3 turns

[INT](../../core-rules/abilities/intelligence.md) [Save](../../core-rules/saving-throws.md) ([Spell save DC](../../core-rules/dice-rolls.md))

- Affected entity is [Vulnerable](../../core-rules/resistances.md) to all damage, but when it attacks it heals 2d8 [Hit Points](../../core-rules/hit-points.md).

## How to learn

Other ways to learn:

- Unlock from the [illithid power](illithid-powers.md) skill tree with a [Mind Flayer Parasite Specimen](../../items/consumables/mind-flayer-parasite-specimen.md) after obtaining the following:
  - [Transfuse Health](transfuse-health.md)

## Notes

- When cast on allies, there is no saving throw to apply the condition.
- In [Honour mode](../../core-rules/difficulty.md), this ability can only be cast on allies.
  - To use this on an enemy in Honour Mode, it is possible to use an [enchantment](../../lists/enchantment-school.md) spell such as [Dominate Person](../../spells/level-5/dominate-person.md), [Dominate Beast](../../spells/level-4/dominate-beast.md) or [Planar Binding](../../spells/level-5/planar-binding.md) to make them an ally. It then becomes possible to apply Perilous Stakes and exploit the granted vulnerability.

## Bugs

- [Perilous Stakes](https://bg3.wiki/wiki/Perilous_Stakes_(condition)) can be stacked multiple times upon the same character, providing multiple occurrences of healing without any additional negative effect.

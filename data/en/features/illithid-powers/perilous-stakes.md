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

> This article is about the partial-illithid power. For the improved full-illithid version, see [Fierce Perilous Stakes](https://bg3.wiki/wiki/Fierce_Perilous_Stakes).

**Perilous Stakes** is an [illithid power](https://bg3.wiki/wiki/Illithid_powers) which causes a creature to heal when it attacks at the cost of making it [vulnerable](https://bg3.wiki/wiki/Vulnerable) to all damage. Outside of [Honour](https://bg3.wiki/wiki/Honour) mode, this can target any creature including enemies, but in Honour mode, it can only target allies.

## Description

Invest a creature with power that heals it when it attacks, but also makes it [Vulnerable](https://bg3.wiki/wiki/Vulnerable) to all damage.

## Properties

- **Cost**: [Action](https://bg3.wiki/wiki/Resources#Action)
- **Details**
  - [INT](https://bg3.wiki/wiki/Intelligence) [Save](https://bg3.wiki/wiki/Saving_throws) ([Spell save DC](https://bg3.wiki/wiki/Dice_rolls#Spell_save_DC))
  - Range: 9 m (30 ft)
  - Recharge: [Long rest](https://bg3.wiki/wiki/Long_rest)
  - Duration: 3 turns

## Technical details

UID

`Target_TAD_PerilousStakes`

Spell flags

DisableBlood, [IsHarmful](https://bg3.wiki/wiki/IsHarmful_(spell_flag))

## Condition: Perilous Stakes

**[Perilous Stakes](https://bg3.wiki/wiki/Perilous_Stakes_(condition))**

Duration: 3 turns

[INT](https://bg3.wiki/wiki/Intelligence) [Save](https://bg3.wiki/wiki/Saving_throws) ([Spell save DC](https://bg3.wiki/wiki/Dice_rolls#Spell_save_DC))

- Affected entity is [Vulnerable](https://bg3.wiki/wiki/Vulnerable) to all damage, but when it attacks it heals 2d8 [Hit Points](https://bg3.wiki/wiki/Hit_points).

## How to learn

Other ways to learn:

- Unlock from the [illithid power](https://bg3.wiki/wiki/Illithid_powers) skill tree with a [Mind Flayer Parasite Specimen](https://bg3.wiki/wiki/Mind_Flayer_Parasite_Specimen) after obtaining the following:
  - [Transfuse Health](https://bg3.wiki/wiki/Transfuse_Health)

## Notes

- When cast on allies, there is no saving throw to apply the condition.
- In [Honour mode](https://bg3.wiki/wiki/Difficulty#Honour), this ability can only be cast on allies.
  - To use this on an enemy in Honour Mode, it is possible to use an [enchantment](https://bg3.wiki/wiki/Enchantment_(school)) spell such as [Dominate Person](https://bg3.wiki/wiki/Dominate_Person), [Dominate Beast](https://bg3.wiki/wiki/Dominate_Beast) or [Planar Binding](https://bg3.wiki/wiki/Planar_Binding) to make them an ally. It then becomes possible to apply Perilous Stakes and exploit the granted vulnerability.

## Bugs

- [Perilous Stakes](https://bg3.wiki/wiki/Perilous_Stakes_(condition)) can be stacked multiple times upon the same character, providing multiple occurrences of healing without any additional negative effect.

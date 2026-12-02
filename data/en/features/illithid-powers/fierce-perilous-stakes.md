---
id: fierce-perilous-stakes
title_en: Fierce Perilous Stakes
section: features/illithid-powers
source_url: https://bg3.wiki/wiki/Fierce_Perilous_Stakes
source_revision: 418465
source_lastmod: '2026-11-28T13:27:37Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Class actions
- Intelligence saving throws
- Actions
- Bugs
- Illithid Powers
- Sources of Psychic damage
- Sources of healing
uids:
- Target_MF_PerilousStakes
properties:
  Cost: Action
  Details:
  - INT Save (Spell save DC)
  - 'Range: 9 m (30 ft)'
---

# Fierce Perilous Stakes

> This article is about the improved full-illithid power. For the normal version, see [Perilous Stakes](https://bg3.wiki/wiki/Perilous_Stakes).

**Fierce Perilous Stakes** is an action and [illithid power](https://bg3.wiki/wiki/Illithid_power) available to [Full-Illithids](https://bg3.wiki/wiki/Full-Illithid). It grants a target a massive boost to [critical hit](https://bg3.wiki/wiki/Critical_hit) chance and bonus psychic damage, but at the cost of suffering [vulnerability](https://bg3.wiki/wiki/Vulnerability) to all damage types.

## Description

Grant an ally an additional 15 [Psychic](https://bg3.wiki/wiki/Psychic) damage, healing 2~16 [Hit Points](https://bg3.wiki/wiki/Hit_points) when they attack. They become [Vulnerable](https://bg3.wiki/wiki/Vulnerable) to all damage for the duration of this effect.

## Properties

- **Cost**: [Action](https://bg3.wiki/wiki/Resources#Action)
- **Details**
  - [INT](https://bg3.wiki/wiki/Intelligence) [Save](https://bg3.wiki/wiki/Saving_throws) ([Spell save DC](https://bg3.wiki/wiki/Dice_rolls#Spell_save_DC))
  - Range: 9 m (30 ft)

## Technical details

UID

`Target_MF_PerilousStakes`

Spell flags

DisableBlood, [IsHarmful](https://bg3.wiki/wiki/IsHarmful_(spell_flag)), Wildshape

## Condition: Fierce Perilous Stakes

**[Perilous Stakes](https://bg3.wiki/wiki/Fierce_Perilous_Stakes_(condition))**

Duration: 3 turns

- Affected entity's attacks deal an additional 15 [Psychic](https://bg3.wiki/wiki/Psychic) damage and heal 2d8 [Hit Points](https://bg3.wiki/wiki/Hit_points). The entity scores a [Critical Hit](https://bg3.wiki/wiki/Critical_Hit) when rolling a 15 or higher. The entity is [Vulnerable](https://bg3.wiki/wiki/Vulnerable) to all damage.

## How to learn

Used by creatures: [Full-Illithid](https://bg3.wiki/wiki/Full-Illithid)

## Notes

- This action is unlocked automatically after becoming a Full-Illithid.
- When targeting enemies, there is an [Intelligence](https://bg3.wiki/wiki/Intelligence) [Saving Throw](https://bg3.wiki/wiki/Saving_Throw) to apply the effect. This saving throw automatically succeeds when targeting allies.
- As with [Perilous Stakes](https://bg3.wiki/wiki/Perilous_Stakes), in honour mode this ability can only target allies.

## Bugs

- This can be cast multiple times on the same target to apply multiple instances of [Perilous Stakes](https://bg3.wiki/wiki/Fierce_Perilous_Stakes_(condition)) at once, and can even stack with [Perilous Stakes](https://bg3.wiki/wiki/Perilous_Stakes_(condition)). The critical hit threshold reduction, bonus damage, and healing effect from each application all stack with each other. The damage vulnerability does not stack.

---
id: favourable-beginnings
title_en: Favourable Beginnings
section: features/illithid-powers
source_url: https://bg3.wiki/wiki/Favourable_Beginnings
source_revision: 432546
source_lastmod: '2026-11-28T13:22:38Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Bugs
- Passive features
- Illithid Powers
uids:
- TAD_PeaceBreaker
---

# Favourable Beginnings

**Favourable Beginnings** is a passive feature and [Illithid Power](https://bg3.wiki/wiki/Illithid_Power). This feature applies a character's [Proficiency Bonus](../../core-rules/proficiency.md) to the first [Attack Roll](../../core-rules/attacks.md) or [Ability Check](../../core-rules/abilities.md) made against a target.

## Description

The first [Attack Roll](../../core-rules/attacks.md) or [Ability Check](../../core-rules/abilities.md) you make against any target gains a bonus equal to your [Proficiency Bonus](../../core-rules/proficiency.md).

## Technical details

UID

`TAD_PeaceBreaker`

Property flags: Highlighted

Boost context: `OnCreate`, `OnEquip`

Stats functor context: `OnAbilityCheck`, `OnAttack`

## How to learn

Used by creatures:

- [Blasphemous Acolyte](https://bg3.wiki/wiki/Blasphemous_Acolyte), [Full-illithid](../../races/full-illithid.md), [Minthara](../../creatures/minthara.md), [Orpheus](../../creatures/orpheus.md)

Other ways to learn:

- Unlock from the [illithid power](illithid-powers.md) skill tree with a [Mind Flayer Parasite Specimen](../../items/consumables/mind-flayer-parasite-specimen.md).
- Unlocked automatically after becoming a Partial-Illithid

## Notes

- When multiple characters with Favourable Beginnings attack the same target, only the first character benefits from this passive.

## Bugs

- Contrary to the description, only Deception and Persuasion receive ability check bonuses.
- Due to a hidden technical condition that is applied to the target, this passive triggers effects such as [Coldbrim Chill](../passive/coldbrim-chill.md) from [Coldbrim Hat](../../equipment/headwear/coldbrim-hat.md).

## Brief preview

First [attack roll](../../core-rules/attacks.md) or [ability check](../../core-rules/abilities.md) against any target gains [proficiency](../../core-rules/proficiency.md) bonus.

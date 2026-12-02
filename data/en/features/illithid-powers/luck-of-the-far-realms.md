---
id: luck-of-the-far-realms
title_en: Luck of the Far Realms
section: features/illithid-powers
source_url: https://bg3.wiki/wiki/Luck_of_the_Far_Realms
source_revision: 432797
source_lastmod: '2026-11-28T13:22:32Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Reactions defined in other pages
- Bugs
- Passive features
- Illithid Powers
uids:
- TAD_LuckOfTheFarRealms
- Interrupt_TAD_LuckOfTheFarRealms
---

# Luck of the Far Realms

**Luck of the Far Realms** is a passive feature/reaction and [Illithid Power](https://bg3.wiki/wiki/Illithid_Power). It allows a character to change a successful [Attack Roll](../../core-rules/attacks.md) into a [Critical Hit](../../core-rules/critical-hit.md) once per long rest.

## Description

Once per [Long Rest](../../core-rules/resting.md), you can change a successful [Attack Roll](../../core-rules/attacks.md) against a foe into a [Critical Hit](../../core-rules/critical-hit.md).

## Technical details

UID

`TAD_LuckOfTheFarRealms`

Property flags: Highlighted

## Reaction: Luck of the Far Realms

Luck of the Far Realms (Reaction)

When you make a successful [Attack Roll](../../core-rules/attacks.md) against a foe, you can change that hit into a [Critical Hit](../../core-rules/critical-hit.md).

- Recharge: [Long rest](../../core-rules/resting.md)
- Ask
- UID `Interrupt_TAD_LuckOfTheFarRealms`

## How to learn

Used by creatures:

- [Full-illithid](../../races/full-illithid.md), [Orpheus](../../creatures/orpheus.md)

Other ways to learn:

- Unlock from the [illithid power](illithid-powers.md) skill tree with a [Mind Flayer Parasite Specimen](../../items/consumables/mind-flayer-parasite-specimen.md) after obtaining the following:
  - [Favourable Beginnings](favourable-beginnings.md)

## Notes

- Combines well with abilities which add numerous damage die to a single hit, such as [Sneak Attack](../../disambiguation/sneak-attack-disambiguation.md) or [Divine Smite](../actions/divine-smite.md).

## Bugs

- Due to the way this passive's reaction is coded[1], it triggers on attacks that are not natural 20 rolls but are already critical hits due to [Critical Hit Threshold Reductions](../../core-rules/critical-hit.md).
- Luck of the Far Realms is not reset when consuming a [Potion of Angelic Slumber](../../items/consumables/potion-of-angelic-slumber.md) nor when affected by [Divine Intervention: Opulent Revival](../actions/divine-intervention-opulent-revival.md).
- This reaction cannot be used while affected by [Starry Form](../passive/starry-form.md).

1. ↑ From the definition of `LuckOfTheFarRealmCheck()` in `Mods/Shared/Scripts/thoth/helpers/CommonConditionsDev.khn`: Show code function LuckOfTheFarRealmCheck() local notCrit = context.InterruptedRoll.NaturalRoll < 20 and context.InterruptedRoll.NaturalRoll > 1 local isHit = context.InterruptedRoll.Total >= context.InterruptedRoll.Difficulty return ConditionResult(notCrit and isHit) end

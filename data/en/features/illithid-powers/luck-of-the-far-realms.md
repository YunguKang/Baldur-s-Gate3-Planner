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

**Luck of the Far Realms** is a passive feature/reaction and [Illithid Power](https://bg3.wiki/wiki/Illithid_Power). It allows a character to change a successful [Attack Roll](https://bg3.wiki/wiki/Attack_Roll) into a [Critical Hit](https://bg3.wiki/wiki/Critical_Hit) once per long rest.

## Description

Once per [Long Rest](https://bg3.wiki/wiki/Long_Rest), you can change a successful [Attack Roll](https://bg3.wiki/wiki/Attack_Roll) against a foe into a [Critical Hit](https://bg3.wiki/wiki/Critical_Hit).

## Technical details

UID

`TAD_LuckOfTheFarRealms`

Property flags: Highlighted

## Reaction: Luck of the Far Realms

Luck of the Far Realms (Reaction)

When you make a successful [Attack Roll](https://bg3.wiki/wiki/Attack_Roll) against a foe, you can change that hit into a [Critical Hit](https://bg3.wiki/wiki/Critical_Hit).

- Recharge: [Long rest](https://bg3.wiki/wiki/Long_rest)
- Ask
- UID `Interrupt_TAD_LuckOfTheFarRealms`

## How to learn

Used by creatures:

- [Full-illithid](https://bg3.wiki/wiki/Full-illithid), [Orpheus](https://bg3.wiki/wiki/Orpheus)

Other ways to learn:

- Unlock from the [illithid power](https://bg3.wiki/wiki/Illithid_powers) skill tree with a [Mind Flayer Parasite Specimen](https://bg3.wiki/wiki/Mind_Flayer_Parasite_Specimen) after obtaining the following:
  - [Favourable Beginnings](https://bg3.wiki/wiki/Favourable_Beginnings)

## Notes

- Combines well with abilities which add numerous damage die to a single hit, such as [Sneak Attack](https://bg3.wiki/wiki/Sneak_Attack) or [Divine Smite](https://bg3.wiki/wiki/Divine_Smite).

## Bugs

- Due to the way this passive's reaction is coded[1], it triggers on attacks that are not natural 20 rolls but are already critical hits due to [Critical Hit Threshold Reductions](https://bg3.wiki/wiki/Critical_hit#Reducing_critical_threshold).
- Luck of the Far Realms is not reset when consuming a [Potion of Angelic Slumber](https://bg3.wiki/wiki/Potion_of_Angelic_Slumber) nor when affected by [Divine Intervention: Opulent Revival](https://bg3.wiki/wiki/Divine_Intervention:_Opulent_Revival).
- This reaction cannot be used while affected by [Starry Form](https://bg3.wiki/wiki/Starry_Form).

1. ↑ From the definition of `LuckOfTheFarRealmCheck()` in `Mods/Shared/Scripts/thoth/helpers/CommonConditionsDev.khn`: Show code function LuckOfTheFarRealmCheck() local notCrit = context.InterruptedRoll.NaturalRoll < 20 and context.InterruptedRoll.NaturalRoll > 1 local isHit = context.InterruptedRoll.Total >= context.InterruptedRoll.Difficulty return ConditionResult(notCrit and isHit) end

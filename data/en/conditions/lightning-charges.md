---
id: lightning-charges
title_en: Lightning Charges
section: conditions
source_url: https://bg3.wiki/wiki/Lightning_Charges
source_revision: 447003
source_lastmod: '2026-11-28T13:54:33Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Has stack ID
- No status groups (temp)
- No stack priority (temp)
- No status properties (temp)
- Damage Rider As Source
- Has tick type
- Has stack type
- Bugs
- Conditions
uids:
- MAG_CHARGED_LIGHTNING
- MAG_CHARGED_LIGHTNING
---

# Lightning Charges

> This article is about the condition. For items that grant or interact with it, see [Sparkstruck set](https://bg3.wiki/wiki/Sparkstruck_set).

**Lightning Charges**

- Lightning courses through you. You have +1 to [Attack Rolls](https://bg3.wiki/wiki/Attack_Rolls) and deal an additional 1 [Lightning](https://bg3.wiki/wiki/Lightning) damage.
- If you gain 5 charges, they are consumed the next time you deal damage, and you deal an additional 1d8 [Lightning](https://bg3.wiki/wiki/Lightning)[DRS](https://bg3.wiki/wiki/Damage_rider_as_source) damage.
- You lose 1 charge per turn.

## Technical details

UID

`MAG_CHARGED_LIGHTNING`

[Stack ID](https://bg3.wiki/wiki/Stack_ID): `MAG_CHARGED_LIGHTNING`

[Loses duration](https://bg3.wiki/wiki/Conditions#Duration): start of turn

[If already applied](https://bg3.wiki/wiki/Conditions#Stack_type): add to duration

## Notes

- The extra damage is added to [Falling damage](https://bg3.wiki/wiki/Falling_damage) if the falling creature was shoved or pushed by someone with Lightning Charges.
- Enemies with lightning resistance do not receive the additional 1 [Lightning](https://bg3.wiki/wiki/Lightning) damage.
- Patch #3 changed how Lightning Charge damages enemies:
  - For Area of Effect spells such as [Shatter](https://bg3.wiki/wiki/Shatter), the Lightning Charge damage is now dealt to every target hit.
  - For spells with two damage components such as [Ice Knife](https://bg3.wiki/wiki/Ice_Knife) or [Ice Storm](https://bg3.wiki/wiki/Ice_Storm), Lightning Charge damage is added to every component that damages a target.
  - [Draconic Bloodline](https://bg3.wiki/wiki/Draconic_Bloodline) [Sorcerers](https://bg3.wiki/wiki/Sorcerer) with a Lightning Ancestor can no longer increase the Lightning charge damage through [Elemental Affinity](https://bg3.wiki/wiki/Elemental_Affinity:_Damage).

## Bugs

- The hidden technical condition which applies the lightning damage also triggers [Arcane Echomalefaction](https://bg3.wiki/wiki/Arcane_Echomalefaction) and [Coldbrim Chill](https://bg3.wiki/wiki/Coldbrim_Chill) against enemy targets.

## Sources of Lightning Charges

- [Crackling with Kereska's Lightning](https://bg3.wiki/wiki/Crackling_with_Kereska%27s_Lightning)
- [Conductive Strikes](https://bg3.wiki/wiki/Conductive_Strikes)
- [Electric Blood](https://bg3.wiki/wiki/Electric_Blood)
- [Electric Veins](https://bg3.wiki/wiki/Electric_Veins)
- [Speedy Sparks](https://bg3.wiki/wiki/Speedy_Sparks)
- [Watersparks](https://bg3.wiki/wiki/Watersparks)

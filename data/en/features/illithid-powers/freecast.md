---
id: freecast
title_en: Freecast
section: features/illithid-powers
source_url: https://bg3.wiki/wiki/Freecast
source_revision: 438839
source_lastmod: '2026-11-28T13:22:38Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Bugs
- Passive features
- Toggleable passive features
- Illithid Powers
uids:
- TAD_Freecast
properties:
  _:
  - 'Recharge: Long rest'
  - Toggleable
---

# Freecast

**Freecast** is a toggleable passive feature and a [power](https://bg3.wiki/wiki/Illithid_Powers) available to [Partial-Illithids](https://bg3.wiki/wiki/Partial-Illithid). It allows them to bypass the normal expenditure of spell slots, charges or other similar resource costs for their next chosen [Action](https://bg3.wiki/wiki/Resources#Action), once per [Long Rest](https://bg3.wiki/wiki/Long_Rest).

## Description

You have discovered a marvellous adaptability within yourself. Spell slots, charges, and similar resource costs for your next action or spell are removed. Refreshes after a **Long Rest**.

## Properties

- **Details**

- Recharge: [Long rest](https://bg3.wiki/wiki/Long_rest)
- Toggleable

## Technical details

UID

`TAD_Freecast`

Property flags: Highlighted, IsToggled, ToggledDefaultAddToHotbar

Enabled context: `OnEquip`, `OnStatusApplied`, `OnStatusRemoved`

Stats functor context: `OnCast`

## How to learn

Other ways to learn:

- After becoming a [Partial-Illithid](https://bg3.wiki/wiki/Partial-Illithid), unlock from the [illithid power](https://bg3.wiki/wiki/Illithid_powers) skill tree with a [Mind Flayer Parasite Specimen](https://bg3.wiki/wiki/Mind_Flayer_Parasite_Specimen) after obtaining one of the following:
  - [Shield of Thralls](https://bg3.wiki/wiki/Shield_of_Thralls)
  - [Mind Sanctuary](https://bg3.wiki/wiki/Mind_Sanctuary)

## Notes

- If an action takes more than one type of resource (e.g., [Metamagic: Quickened Spell](https://bg3.wiki/wiki/Metamagic:_Quickened_Spell) with any spell that is not a cantrip), both costs are removed.
- Prior to [Patch 6](https://bg3.wiki/wiki/Patch_6), this feature did not remove [Channel Oath Charge](https://bg3.wiki/wiki/Channel_Oath_Charge) costs.
- [Arcane Arrow](https://bg3.wiki/wiki/Arcane_Arrow), [Bladesong Power](https://bg3.wiki/wiki/Bladesong_Power), [Cosmic Omen](https://bg3.wiki/wiki/Cosmic_Omen_(resource)), [Fungal Infestation Charge](https://bg3.wiki/wiki/Fungal_Infestation_Charge), [Star Map](https://bg3.wiki/wiki/Star_Map), and [Writhing Current](https://bg3.wiki/wiki/Writhing_Current) action costs are not affected by Freecast.

## Bugs

- Freecast can be easily reset by having another character apply a condition (such as [Guidance](https://bg3.wiki/wiki/Guidance_(condition)) or [Aura of Protection](https://bg3.wiki/wiki/Aura_of_Protection_(aura))) on the character seeking to (re)use Freecast. This includes conditions applied by items, such as the [Idol of Silvanus](https://bg3.wiki/wiki/Idol_of_Silvanus) or a [Moonlantern](https://bg3.wiki/wiki/Moonlantern).
- Freecast becomes disabled when equipping or unequipping a weapon from the ranged weapon slot. It can be re-enabled by re-equipping a melee weapon.

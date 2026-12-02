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

**Freecast** is a toggleable passive feature and a [power](illithid-powers.md) available to [Partial-Illithids](https://bg3.wiki/wiki/Partial-Illithid). It allows them to bypass the normal expenditure of spell slots, charges or other similar resource costs for their next chosen [Action](../../core-rules/resources.md), once per [Long Rest](../../core-rules/resting.md).

## Description

You have discovered a marvellous adaptability within yourself. Spell slots, charges, and similar resource costs for your next action or spell are removed. Refreshes after a **Long Rest**.

## Properties

- **Details**

- Recharge: [Long rest](../../core-rules/resting.md)
- Toggleable

## Technical details

UID

`TAD_Freecast`

Property flags: Highlighted, IsToggled, ToggledDefaultAddToHotbar

Enabled context: `OnEquip`, `OnStatusApplied`, `OnStatusRemoved`

Stats functor context: `OnCast`

## How to learn

Other ways to learn:

- After becoming a [Partial-Illithid](https://bg3.wiki/wiki/Partial-Illithid), unlock from the [illithid power](illithid-powers.md) skill tree with a [Mind Flayer Parasite Specimen](../../items/consumables/mind-flayer-parasite-specimen.md) after obtaining one of the following:
  - [Shield of Thralls](shield-of-thralls.md)
  - [Mind Sanctuary](mind-sanctuary.md)

## Notes

- If an action takes more than one type of resource (e.g., [Metamagic: Quickened Spell](../passive/metamagic-quickened-spell.md) with any spell that is not a cantrip), both costs are removed.
- Prior to [Patch 6](https://bg3.wiki/wiki/Patch_6), this feature did not remove [Channel Oath Charge](../other/channel-oath-charge.md) costs.
- [Arcane Arrow](../other/arcane-arrow.md), [Bladesong Power](../other/bladesong-power.md), [Cosmic Omen](../other/cosmic-omen-resource.md), [Fungal Infestation Charge](../other/fungal-infestation-charge.md), [Star Map](../other/star-map.md), and [Writhing Current](../other/writhing-current.md) action costs are not affected by Freecast.

## Bugs

- Freecast can be easily reset by having another character apply a condition (such as [Guidance](https://bg3.wiki/wiki/Guidance_(condition)) or [Aura of Protection](https://bg3.wiki/wiki/Aura_of_Protection_(aura))) on the character seeking to (re)use Freecast. This includes conditions applied by items, such as the [Idol of Silvanus](https://bg3.wiki/wiki/Idol_of_Silvanus) or a [Moonlantern](../../equipment/weapons/moonlantern.md).
- Freecast becomes disabled when equipping or unequipping a weapon from the ranged weapon slot. It can be re-enabled by re-equipping a melee weapon.

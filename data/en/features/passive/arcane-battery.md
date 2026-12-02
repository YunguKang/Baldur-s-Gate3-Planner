---
id: arcane-battery
title_en: Arcane Battery
section: features/passive
source_url: https://bg3.wiki/wiki/Arcane_Battery
source_revision: 432062
source_lastmod: '2026-11-28T13:23:24Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Passive item features
- Bugs
- Passive features
- Toggleable passive features
uids:
- MAG_Legendary_Chromatic_Spellslot_Passive
- MAG_MagicItemPoweredCast_Passive
properties:
  _:
  - 'Recharge: Long rest'
  - Toggleable
---

# Arcane Battery

**Arcane Battery** is a toggleable passive feature which allows the user to cast a spell without using up a spell slot.

## Description

Alleviate the arcane burden of spellcasting with the power of this staff. The next spell you cast doesn't cost a [spell slot](https://bg3.wiki/wiki/Spell_Slot).

You need to toggle this feature on in order to activate this effect.

## Properties

- **Details**

- Recharge: [Long rest](https://bg3.wiki/wiki/Long_rest)
- Toggleable

## Technical details

UIDs

`MAG_Legendary_Chromatic_Spellslot_Passive`

The version used by Markoheshkir

`MAG_MagicItemPoweredCast_Passive`

The version used by Staff of Spellpower

Property flags: Highlighted, IsToggled, OncePerLongRest, Temporary

Stats functor context: `OnCast`

Toggle off context: `OnCastResolved`

## Condition: Arcane Battery

**[Arcane Battery](https://bg3.wiki/wiki/Arcane_Battery_(condition))**

- Affected entity's next spell doesn't cost a [spell slot](https://bg3.wiki/wiki/Spell_Slot) in order to cast.

## How to learn

Granted by the weapons:

- [Markoheshkir](https://bg3.wiki/wiki/Markoheshkir)
- [Staff of Spellpower](https://bg3.wiki/wiki/Staff_of_Spellpower)

## Bugs

- The [long rest](https://bg3.wiki/wiki/Resting#Long_rest) cooldown restriction on Arcane Battery is per *character*, rather than per *item*. As such, Arcane Battery can be used repeatedly by passing the weapon possessing this feature to different characters, activating it once on each.
- Arcane Battery is still consumed if active when the character casts a cantrip, despite cantrips not being highlighted in the character's cast bar.
- Toggling Arcane Battery highlights some abilities and items that do not consume spell slots, such as [Danse Macabre](https://bg3.wiki/wiki/Danse_Macabre) and [spell scrolls](https://bg3.wiki/wiki/Scrolls); these abilities and items activate properly, but are still consumed (along with Arcane Battery) in the process.

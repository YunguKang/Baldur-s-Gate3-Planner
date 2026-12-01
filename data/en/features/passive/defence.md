---
id: defence
title_en: Defence
section: features/passive
source_url: https://bg3.wiki/wiki/Defence
source_revision: 432254
source_lastmod: '2026-11-28T13:22:46Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Bugs
- Class features
- Passive features
- Fighting styles
uids:
- FightingStyle_Defense
---

# Defence

**Defence** is a [fighting style](../other/fighting-style.md) passive feature.

## Description

You gain a +1 bonus to [Armour Class](../../core-rules/armour-class.md) while wearing [armour](../../equipment/armour/armour.md).

## Technical details

UID

`FightingStyle_Defense`

Property flags: Highlighted

Boost context: `OnCreate`, `OnEquip`

## How to learn

Classes:

- Class level 1: [Fighter](../../classes/fighter.md)
- Class level 2: [Ranger](../../classes/ranger.md) and [Paladin](../../classes/paladin.md)

Used by creatures:

- [Apostle of Myrkul](https://bg3.wiki/wiki/Apostle_of_Myrkul), [Har'rak](https://bg3.wiki/wiki/Har'rak), [Ketheric Thorm](https://bg3.wiki/wiki/Ketheric_Thorm), [Losiir](https://bg3.wiki/wiki/Losiir), [Minsc](https://bg3.wiki/wiki/Minsc), [Minthara](https://bg3.wiki/wiki/Minthara), [Skoona](https://bg3.wiki/wiki/Skoona), [Varanna Sunblossom](https://bg3.wiki/wiki/Varanna_Sunblossom), [Zevlor](https://bg3.wiki/wiki/Zevlor)

## Notes

- This effect is active while wearing anything marked as light, medium, or heavy armour in any equipment slot.
- This fighting style is generally considered weaker than other, more specialized fighting styles such as [Duelling](https://bg3.wiki/wiki/Duelling) or [Archery](https://bg3.wiki/wiki/Archery).
  - However, it is useful for [Champion](https://bg3.wiki/wiki/Champion) [Fighters](../../classes/fighter.md) who can choose a second fighting style.
  - Since the benefit of [Great Weapon Fighting](great-weapon-fighting.md) becomes less effective when paired with [Savage Attacker](https://bg3.wiki/wiki/Savage_Attacker) or [Brace (Melee)](https://bg3.wiki/wiki/Brace_(Melee)), a warrior using two-handed weapons may instead want to take Defence.

## Bugs

- For [Helldusk Armour](https://bg3.wiki/wiki/Helldusk_Armour) and [Elven Chain](https://bg3.wiki/wiki/Elven_Chain), both of which lack a proficiency group, Defence does not consider them as armour proper. To work around this, these items have a hidden passive which grants +1 AC if the wearer has the Defence passive. However, if the wearer also has another piece of armour equipped which *has* a proficiency group, the normal +1 AC from Defence is additionally applied, for a total of +2 AC.

## Brief preview

+1 to [AC](../../core-rules/armour-class.md) while wearing [armour](../../equipment/armour/armour.md).

---
id: unarmoured-defence-barbarian
title_en: Unarmoured Defence (barbarian)
section: features/passive
source_url: https://bg3.wiki/wiki/Unarmoured_Defence_(barbarian)
source_revision: 439528
source_lastmod: '2026-11-28T13:22:07Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Class features
- Passive features
uids:
- UnarmouredDefence_Barbarian
---

# Unarmoured Defence (barbarian)

> See also: [Unarmoured Defence (Monk)](https://bg3.wiki/wiki/Unarmoured_Defence_(Monk))

**Unarmoured Defence** is a [barbarian](../../classes/barbarian.md) passive feature that adds a character's [Constitution](../../core-rules/abilities/constitution.md) modifier to their [Armour Class](../../core-rules/armour-class.md) in addition to their [Dexterity](../../core-rules/abilities/dexterity.md) modifier when not wearing [armour](../../equipment/armour/armour.md).

## Description

Your body is as resilient as any armour. While not wearing [armour](../../equipment/armour/armour.md), you add your [Constitution Modifier](../../core-rules/abilities/constitution.md) to your [Armour Class](../../core-rules/armour-class.md).

Wearing [Heavy Armour](https://bg3.wiki/wiki/Heavy_Armour) impedes all positive effects of your [Rage](https://bg3.wiki/wiki/Rage). This effect does not stack with Mage Armour.

## Technical details

UID

`UnarmouredDefence_Barbarian`

Property flags: Highlighted

Boost context: `OnCreate`, `OnEquip`

## How to learn

Classes:

- Class level 1: [Barbarian](../../classes/barbarian.md)

Used by creatures:

- [Abby](https://bg3.wiki/wiki/Abby), [Arthus](https://bg3.wiki/wiki/Arthus), [Baff Elkhorn](https://bg3.wiki/wiki/Baff_Elkhorn), [Bearclaw](https://bg3.wiki/wiki/Bearclaw), [Bedi](https://bg3.wiki/wiki/Bedi), [Bombasto](https://bg3.wiki/wiki/Bombasto), [Bor](https://bg3.wiki/wiki/Bor), [Dror Ragzlin](https://bg3.wiki/wiki/Dror_Ragzlin), [Eldra Luthrinn](https://bg3.wiki/wiki/Eldra_Luthrinn), [Garmor](https://bg3.wiki/wiki/Garmor), [Gleeful Clong](https://bg3.wiki/wiki/Gleeful_Clong), [Haseid](https://bg3.wiki/wiki/Haseid), [Inku Neza](https://bg3.wiki/wiki/Inku_Neza), [Kled](https://bg3.wiki/wiki/Kled), [Lady Flux](https://bg3.wiki/wiki/Lady_Flux), [Lobo Denysse](https://bg3.wiki/wiki/Lobo_Denysse), [Lord Jannath's Bodyguard](https://bg3.wiki/wiki/Lord_Jannath's_Bodyguard), [Mask of Vengeance (The Blushing Mermaid)](https://bg3.wiki/wiki/Mask_of_Vengeance_(The_Blushing_Mermaid)), [Morgya](https://bg3.wiki/wiki/Morgya), [Rage Queller](https://bg3.wiki/wiki/Rage_Queller), [Shiv Dahlia](https://bg3.wiki/wiki/Shiv_Dahlia), [Tusgront](https://bg3.wiki/wiki/Tusgront), [Ulma](https://bg3.wiki/wiki/Ulma), [Vol](https://bg3.wiki/wiki/Vol)

## Notes

- The normal base [Armour Class](../../core-rules/armour-class.md) is 10 + [Dexterity modifier](../../core-rules/abilities/dexterity.md), while this changes it to 10 + [Dexterity modifier](../../core-rules/abilities/dexterity.md) + [Constitution modifier](../../core-rules/abilities/constitution.md).
  - Characters with this passive still receive bonuses from other sources that do not change their base armour class like +1 AC [robes](https://bg3.wiki/wiki/Robes), [Bracers of Defence](https://bg3.wiki/wiki/Bracers_of_Defence), [Shield of Faith](https://bg3.wiki/wiki/Shield_of_Faith_(condition)), etc.
- [Helmets](https://bg3.wiki/wiki/Helmets), [Gloves](../../equipment/other/handwear.md) and [Footwear](../../equipment/other/footwear.md) marked as [Light](https://bg3.wiki/wiki/Light_Armour), [Medium](https://bg3.wiki/wiki/Medium_Armour) or [Heavy Armour](https://bg3.wiki/wiki/Heavy_Armour) count as armour, and prevent Unarmoured Defence from working.
- This works while wearing a [Shield](https://bg3.wiki/wiki/Shields), unlike its [Monk counterpart](https://bg3.wiki/wiki/Unarmoured_Defence_(monk)).
- [Mage Armour](https://bg3.wiki/wiki/Mage_Armour_(condition)), [Draconic Resilience](https://bg3.wiki/wiki/Draconic_Resilience), Unarmoured Defence (barbarian), [Unarmoured Defence (monk)](https://bg3.wiki/wiki/Unarmoured_Defence_(monk)) and [Barkskin](https://bg3.wiki/wiki/Barkskin_(condition)) all change a character's base armour class and therefore do not stack.
  - If a character has multiple of these they only benefit from the one that gives the most [Armour Class](../../core-rules/armour-class.md).
- Unarmoured Defence works while in [Wild Shape](../actions/wild-shape.md) as long as the user has no armour equipped in any slot before they transform.
  - This effect only works on forms with a base [Armour Class](../../core-rules/armour-class.md) less than this passive gives.

## Brief preview

While unarmoured, adds [constitution](../../core-rules/abilities/constitution.md) modifier to [AC](../../core-rules/armour-class.md).

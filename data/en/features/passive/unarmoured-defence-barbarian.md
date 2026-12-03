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

> See also: [Unarmoured Defence (Monk)](unarmoured-defence-monk.md)

**Unarmoured Defence** is a [barbarian](../../classes/barbarian.md) passive feature that adds a character's [Constitution](../../core-rules/abilities/constitution.md) modifier to their [Armour Class](../../core-rules/armour-class.md) in addition to their [Dexterity](../../core-rules/abilities/dexterity.md) modifier when not wearing [armour](../../equipment/armour/armour.md).

## Description

Your body is as resilient as any armour. While not wearing [armour](../../equipment/armour/armour.md), you add your [Constitution Modifier](../../core-rules/abilities/constitution.md) to your [Armour Class](../../core-rules/armour-class.md).

Wearing [Heavy Armour](../../equipment/armour/armour.md) impedes all positive effects of your [Rage](../actions/rage.md). This effect does not stack with Mage Armour.

## Technical details

UID

`UnarmouredDefence_Barbarian`

Property flags: Highlighted

Boost context: `OnCreate`, `OnEquip`

## How to learn

Classes:

- Class level 1: [Barbarian](../../classes/barbarian.md)

Used by creatures:

- [Abby](../../creatures/abby.md), [Arthus](../../creatures/arthus.md), [Baff Elkhorn](../../creatures/baff-elkhorn.md), [Bearclaw](../../creatures/bearclaw.md), [Bedi](../../creatures/bedi.md), [Bombasto](../../creatures/bombasto.md), [Bor](../../creatures/bor.md), [Dror Ragzlin](../../creatures/dror-ragzlin.md), [Eldra Luthrinn](../../creatures/eldra-luthrinn.md), [Garmor](../../creatures/garmor.md), [Gleeful Clong](../../creatures/gleeful-clong.md), [Haseid](../../creatures/haseid.md), [Inku Neza](../../creatures/inku-neza.md), [Kled](../../creatures/kled.md), [Lady Flux](../../creatures/lady-flux.md), [Lobo Denysse](../../creatures/lobo-denysse.md), [Lord Jannath's Bodyguard](../../creatures/lord-jannaths-bodyguard.md), [Mask of Vengeance (The Blushing Mermaid)](../../creatures/mask-of-vengeance-the-blushing-mermaid.md), [Morgya](../../creatures/morgya.md), [Rage Queller](../../creatures/rage-queller.md), [Shiv Dahlia](../../creatures/shiv-dahlia.md), [Tusgront](../../creatures/tusgront.md), [Ulma](../../creatures/ulma.md), [Vol](../../creatures/vol.md)

## Notes

- The normal base [Armour Class](../../core-rules/armour-class.md) is 10 + [Dexterity modifier](../../core-rules/abilities/dexterity.md), while this changes it to 10 + [Dexterity modifier](../../core-rules/abilities/dexterity.md) + [Constitution modifier](../../core-rules/abilities/constitution.md).
  - Characters with this passive still receive bonuses from other sources that do not change their base armour class like +1 AC [robes](../../equipment/armour/clothing.md), [Bracers of Defence](../../equipment/handwear/bracers-of-defence.md), [Shield of Faith](../../conditions/shield-of-faith-condition.md), etc.
- [Helmets](../../equipment/other/headwear.md), [Gloves](../../equipment/other/handwear.md) and [Footwear](../../equipment/other/footwear.md) marked as [Light](../../equipment/armour/armour.md), [Medium](../../equipment/armour/armour.md) or [Heavy Armour](../../equipment/armour/armour.md) count as armour, and prevent Unarmoured Defence from working.
- This works while wearing a [Shield](../../equipment/other/shields-equipment.md), unlike its [Monk counterpart](unarmoured-defence-monk.md).
- [Mage Armour](../../conditions/mage-armour-condition.md), [Draconic Resilience](draconic-resilience.md), Unarmoured Defence (barbarian), [Unarmoured Defence (monk)](unarmoured-defence-monk.md) and [Barkskin](../../conditions/barkskin-condition.md) all change a character's base armour class and therefore do not stack.
  - If a character has multiple of these they only benefit from the one that gives the most [Armour Class](../../core-rules/armour-class.md).
- Unarmoured Defence works while in [Wild Shape](../actions/wild-shape.md) as long as the user has no armour equipped in any slot before they transform.
  - This effect only works on forms with a base [Armour Class](../../core-rules/armour-class.md) less than this passive gives.

## Brief preview

While unarmoured, adds [constitution](../../core-rules/abilities/constitution.md) modifier to [AC](../../core-rules/armour-class.md).

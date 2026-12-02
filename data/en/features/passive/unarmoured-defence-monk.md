---
id: unarmoured-defence-monk
title_en: Unarmoured Defence (monk)
section: features/passive
source_url: https://bg3.wiki/wiki/Unarmoured_Defence_(monk)
source_revision: 439527
source_lastmod: '2026-11-28T13:22:21Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Class features
- Passive features
uids:
- UnarmoredDefense_Monk
---

# Unarmoured Defence (monk)

> See also: [Unarmoured Defence (barbarian)](unarmoured-defence-barbarian.md)

**Unarmoured Defence** is a [Monk](../../classes/monk.md) passive feature that adds a character's [Wisdom](../../core-rules/abilities/wisdom.md) [modifier](../../core-rules/abilities.md) to their [Armour Class](../../core-rules/armour-class.md) when not wearing [armour](../../equipment/armour/armour.md) or [shields](../../equipment/other/shields-equipment.md).

## Description

Your reflexes are as effective as any [armour](../../equipment/armour/armour.md). While not wearing armour, you add your [Wisdom Modifier](../../core-rules/abilities/wisdom.md) to your [Armour Class](../../core-rules/armour-class.md).

This effect does not stack with Mage Armour.

## Technical details

UID

`UnarmoredDefense_Monk`

Property flags: Highlighted

Boost context: `OnCreate`, `OnEquip`

## How to learn

Classes:

- Class level 1: [Monk](../../classes/monk.md)

Used by creatures:

- [G'imre](https://bg3.wiki/wiki/G'imre), [Ghik'lir](https://bg3.wiki/wiki/Ghik'lir), [Hr'ack'la](https://bg3.wiki/wiki/Hr'ack'la), [Jyd'i'](https://bg3.wiki/wiki/Jyd'i'), [K'i'lar](https://bg3.wiki/wiki/K'i'lar), [Lir'i'c](../../creatures/liric.md), [Lord Amber's Bodyguard](https://bg3.wiki/wiki/Lord_Amber's_Bodyguard), [Luke](https://bg3.wiki/wiki/Luke), [M'i'hayk](https://bg3.wiki/wiki/M'i'hayk), [Mask of Terror (The Blushing Mermaid)](https://bg3.wiki/wiki/Mask_of_Terror_(The_Blushing_Mermaid)), [Mir'ic](https://bg3.wiki/wiki/Mir'ic), [Nyk](https://bg3.wiki/wiki/Nyk), [Orpheus](../../creatures/orpheus.md), [Phase](../../creatures/phase.md), [Sh'ari](https://bg3.wiki/wiki/Sh'ari), [Sina'zith](../../creatures/sinazith.md), [Verik](https://bg3.wiki/wiki/Verik), [Way of the Profane Ki](https://bg3.wiki/wiki/Way_of_the_Profane_Ki), [Zelrin](https://bg3.wiki/wiki/Zelrin)

## Notes

- The normal base [Armour Class](../../core-rules/armour-class.md) is 10 + [Dexterity modifier](../../core-rules/abilities/dexterity.md), while this changes it to 10 + [Dexterity modifier](../../core-rules/abilities/dexterity.md) + [Wisdom modifier](../../core-rules/abilities/wisdom.md).
  - Characters with this passive still receive bonuses from other sources that do not change their base armour class like +1 AC [robes](../../equipment/armour/clothing.md), [Bracers of Defence](../../equipment/handwear/bracers-of-defence.md), [Shield of Faith](../../conditions/shield-of-faith-condition.md), etc.
- [Helmets](../../equipment/other/headwear.md) and [Gloves](../../equipment/other/handwear.md) marked as [Light](../../equipment/armour/armour.md), [Medium](../../equipment/armour/armour.md) or [Heavy Armour](../../equipment/armour/armour.md) count as armour, and prevent Unarmoured Defence from working.
- Though not stated, this does not work while wearing a [Shield](../../equipment/other/shields-equipment.md), unlike its [Barbarian counterpart](unarmoured-defence-barbarian.md).
- [Mage Armour](../../conditions/mage-armour-condition.md), [Draconic Resilience](draconic-resilience.md), [Unarmoured Defence (barbarian)](unarmoured-defence-barbarian.md), Unarmoured Defence (monk) and [Barkskin](../../conditions/barkskin-condition.md) all change a character's base armour class and therefore do not stack.
  - If a character has multiple of these they only benefit from the one that gives the most [Armour Class](../../core-rules/armour-class.md).
- Unarmoured Defence works while in [Wild Shape](../actions/wild-shape.md) as long as the user has no armour equipped in any slot before they transform.
  - This effect only works on forms with a base [Armour Class](../../core-rules/armour-class.md) less than this passive gives.

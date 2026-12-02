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

> See also: [Unarmoured Defence (barbarian)](https://bg3.wiki/wiki/Unarmoured_Defence_(barbarian))

**Unarmoured Defence** is a [Monk](https://bg3.wiki/wiki/Monk) passive feature that adds a character's [Wisdom](https://bg3.wiki/wiki/Wisdom) [modifier](https://bg3.wiki/wiki/Ability_Score_Modifier) to their [Armour Class](https://bg3.wiki/wiki/Armour_Class) when not wearing [armour](https://bg3.wiki/wiki/Armour) or [shields](https://bg3.wiki/wiki/Shields).

## Description

Your reflexes are as effective as any [armour](https://bg3.wiki/wiki/Armour). While not wearing armour, you add your [Wisdom Modifier](https://bg3.wiki/wiki/Wisdom#Wisdom_Modifier_Chart) to your [Armour Class](https://bg3.wiki/wiki/Armour_Class).

This effect does not stack with Mage Armour.

## Technical details

UID

`UnarmoredDefense_Monk`

Property flags: Highlighted

Boost context: `OnCreate`, `OnEquip`

## How to learn

Classes:

- Class level 1: [Monk](https://bg3.wiki/wiki/Monk)

Used by creatures:

- [G'imre](https://bg3.wiki/wiki/G%27imre), [Ghik'lir](https://bg3.wiki/wiki/Ghik%27lir), [Hr'ack'la](https://bg3.wiki/wiki/Hr%27ack%27la), [Jyd'i'](https://bg3.wiki/wiki/Jyd%27i%27), [K'i'lar](https://bg3.wiki/wiki/K%27i%27lar), [Lir'i'c](https://bg3.wiki/wiki/Lir%27i%27c), [Lord Amber's Bodyguard](https://bg3.wiki/wiki/Lord_Amber%27s_Bodyguard), [Luke](https://bg3.wiki/wiki/Luke), [M'i'hayk](https://bg3.wiki/wiki/M%27i%27hayk), [Mask of Terror (The Blushing Mermaid)](https://bg3.wiki/wiki/Mask_of_Terror_(The_Blushing_Mermaid)), [Mir'ic](https://bg3.wiki/wiki/Mir%27ic), [Nyk](https://bg3.wiki/wiki/Nyk), [Orpheus](https://bg3.wiki/wiki/Orpheus), [Phase](https://bg3.wiki/wiki/Phase), [Sh'ari](https://bg3.wiki/wiki/Sh%27ari), [Sina'zith](https://bg3.wiki/wiki/Sina%27zith), [Verik](https://bg3.wiki/wiki/Verik), [Way of the Profane Ki](https://bg3.wiki/wiki/Way_of_the_Profane_Ki), [Zelrin](https://bg3.wiki/wiki/Zelrin)

## Notes

- The normal base [Armour Class](https://bg3.wiki/wiki/Armour_Class) is 10 + [Dexterity modifier](https://bg3.wiki/wiki/Dexterity), while this changes it to 10 + [Dexterity modifier](https://bg3.wiki/wiki/Dexterity) + [Wisdom modifier](https://bg3.wiki/wiki/Wisdom).
  - Characters with this passive still receive bonuses from other sources that do not change their base armour class like +1 AC [robes](https://bg3.wiki/wiki/Robes), [Bracers of Defence](https://bg3.wiki/wiki/Bracers_of_Defence), [Shield of Faith](https://bg3.wiki/wiki/Shield_of_Faith_(condition)), etc.
- [Helmets](https://bg3.wiki/wiki/Helmets) and [Gloves](https://bg3.wiki/wiki/Gloves) marked as [Light](https://bg3.wiki/wiki/Light_Armour), [Medium](https://bg3.wiki/wiki/Medium_Armour) or [Heavy Armour](https://bg3.wiki/wiki/Heavy_Armour) count as armour, and prevent Unarmoured Defence from working.
- Though not stated, this does not work while wearing a [Shield](https://bg3.wiki/wiki/Shields), unlike its [Barbarian counterpart](https://bg3.wiki/wiki/Unarmoured_Defence_(barbarian)).
- [Mage Armour](https://bg3.wiki/wiki/Mage_Armour_(condition)), [Draconic Resilience](https://bg3.wiki/wiki/Draconic_Resilience), [Unarmoured Defence (barbarian)](https://bg3.wiki/wiki/Unarmoured_Defence_(barbarian)), Unarmoured Defence (monk) and [Barkskin](https://bg3.wiki/wiki/Barkskin_(condition)) all change a character's base armour class and therefore do not stack.
  - If a character has multiple of these they only benefit from the one that gives the most [Armour Class](https://bg3.wiki/wiki/Armour_Class).
- Unarmoured Defence works while in [Wild Shape](https://bg3.wiki/wiki/Wild_Shape) as long as the user has no armour equipped in any slot before they transform.
  - This effect only works on forms with a base [Armour Class](https://bg3.wiki/wiki/Armour_Class) less than this passive gives.

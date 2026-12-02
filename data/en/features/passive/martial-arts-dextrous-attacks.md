---
id: martial-arts-dextrous-attacks
title_en: 'Martial Arts: Dextrous Attacks'
section: features/passive
source_url: https://bg3.wiki/wiki/Martial_Arts:_Dextrous_Attacks
source_revision: 432835
source_lastmod: '2026-11-28T13:22:29Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Class features
- Passive features
uids:
- MartialArts_DextrousUnarmedAttacks
---

# Martial Arts: Dextrous Attacks

**Martial Arts: Dextrous Attacks** is a [Monk](../../classes/monk.md) passive which makes attacks with Monk Weapons and unarmed attacks scale with [Dexterity](../../core-rules/abilities/dexterity.md) instead of [Strength](../../core-rules/abilities/strength.md), if the user's [Dexterity](../../core-rules/abilities/dexterity.md) is higher.

## Description

Attacks with [Monk weapons](../../classes/monk.md) and unarmed attacks scale with your Dexterity instead of your Strength if your Dexterity is higher.

## Technical details

UID

`MartialArts_DextrousUnarmedAttacks`

Property flags: Highlighted

Boost context: `OnCreate`, `OnEquip`, `OnInventoryChanged`, `OnLongRest`, `OnShortRest`, `OnStatusApply`, `OnStatusRemove`

## How to learn

Classes:

- Class level 1: [Monk](../../classes/monk.md)

Used by creatures:

- [G'imre](https://bg3.wiki/wiki/G'imre), [Ghik'lir](https://bg3.wiki/wiki/Ghik'lir), [Hr'ack'la](https://bg3.wiki/wiki/Hr'ack'la), [Jyd'i'](https://bg3.wiki/wiki/Jyd'i'), [K'i'lar](https://bg3.wiki/wiki/K'i'lar), [Lir'i'c](../../creatures/liric.md), [Lord Amber's Bodyguard](https://bg3.wiki/wiki/Lord_Amber's_Bodyguard), [Luke](https://bg3.wiki/wiki/Luke), [M'i'hayk](https://bg3.wiki/wiki/M'i'hayk), [Mask of Terror (The Blushing Mermaid)](https://bg3.wiki/wiki/Mask_of_Terror_(The_Blushing_Mermaid)), [Mir'ic](https://bg3.wiki/wiki/Mir'ic), [Nyk](https://bg3.wiki/wiki/Nyk), [Orpheus](../../creatures/orpheus.md), [Phase](../../creatures/phase.md), [Sh'ari](https://bg3.wiki/wiki/Sh'ari), [Sina'zith](../../creatures/sinazith.md), [Verik](https://bg3.wiki/wiki/Verik), [Way of the Profane Ki](https://bg3.wiki/wiki/Way_of_the_Profane_Ki), [Zelrin](https://bg3.wiki/wiki/Zelrin)

## Notes

- This overrides the effect of [Shillelagh](../../spells/level-0/shillelagh.md) and [Melee Caster](melee-caster.md), even if the character's [Spellcasting modifier](../../spells/spells.md) is higher, and the effect of [Bind Pact Weapon](../actions/bind-pact-weapon.md)/ [Bind Hexed Weapon](../actions/bind-hexed-weapon.md)/[Mephistopheles Tiefling](../../races/tiefling.md) [Flame Blade](../../spells/level-2/flame-blade.md), even if the character's [Charisma](../../core-rules/abilities/charisma.md) is higher, as long as the character's Dexterity remains higher than its Strength.
- Even though this feature can make some types of non-finesse weapons behave like [Finesse](../../equipment/weapon-properties/finesse.md) weapons, it does not allow them to be used with [Sneak Attack](../../disambiguation/sneak-attack-disambiguation.md).

---
id: spiteful-thunder
title_en: Spiteful Thunder
section: features/passive
source_url: https://bg3.wiki/wiki/Spiteful_Thunder
source_revision: 433187
source_lastmod: '2026-11-28T13:25:11Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Passive item features
- Bugs
- Passive features
uids:
- MAG_Thunder_InflictDazeOnThunderDamage_Ring_Passive
---

# Spiteful Thunder

**Spiteful Thunder** is a passive feature that can daze the wearer's reverberating targets.

## Description

When the wearer deals damage*[See: Bugs]* to a [Reverberating](https://bg3.wiki/wiki/Reverberation) creature, it becomes [Dazed](https://bg3.wiki/wiki/Dazed) unless it succeeds a [Constitution](https://bg3.wiki/wiki/Constitution) [Saving Throw](https://bg3.wiki/wiki/Saving_Throw).

## Technical details

UID

`MAG_Thunder_InflictDazeOnThunderDamage_Ring_Passive`

Stats functor context: `OnDamage`

## Condition: Dazed

**[Dazed](https://bg3.wiki/wiki/Dazed)**

Duration: 2 turns

[CON](https://bg3.wiki/wiki/Constitution) [Save](https://bg3.wiki/wiki/Saving_throws) ([DC](https://bg3.wiki/wiki/DC) 13)

- Has [Disadvantage](https://bg3.wiki/wiki/Disadvantage) on [Wisdom](https://bg3.wiki/wiki/Wisdom) [Saving Throws](https://bg3.wiki/wiki/Saving_Throw), can't take [Reactions](https://bg3.wiki/wiki/Resources#Reaction), and loses the [Dexterity](https://bg3.wiki/wiki/Dexterity) bonus to their [Armour Class](https://bg3.wiki/wiki/Armour_Class).
- Removed if an ally [Helps](https://bg3.wiki/wiki/Help) this creature.

## How to learn

Granted by the equipment:

- [Ring of Spiteful Thunder](https://bg3.wiki/wiki/Ring_of_Spiteful_Thunder)

## Notes

- Spiteful Thunder can be used to inflict Dazed every turn with minimal effort. Dazed makes it more difficult for enemies to save against [certain spells](https://bg3.wiki/wiki/List_of_spell_saving_throws#Wisdom_save) like [Tasha's Hideous Laughter](https://bg3.wiki/wiki/Tasha%27s_Hideous_Laughter). This can be very helpful against boss enemies with [Legendary Resistance](https://bg3.wiki/wiki/Legendary_Resistance) and [Magic Resistance](https://bg3.wiki/wiki/Magic_Resistance).
- The saving throw is hidden and not shown in the combat log.

## Bugs

- Spiteful Thunder requires targets affected by [Reverberation](https://bg3.wiki/wiki/Reverberation) to make a save upon receiving *any* type of damage from the wearer, not just [Thunder](https://bg3.wiki/wiki/Thunder).

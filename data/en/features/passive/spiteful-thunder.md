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

When the wearer deals damage*[See: Bugs]* to a [Reverberating](../../conditions/reverberation.md) creature, it becomes [Dazed](../../conditions/dazed.md) unless it succeeds a [Constitution](../../core-rules/abilities/constitution.md) [Saving Throw](../../core-rules/saving-throws.md).

## Technical details

UID

`MAG_Thunder_InflictDazeOnThunderDamage_Ring_Passive`

Stats functor context: `OnDamage`

## Condition: Dazed

**[Dazed](../../conditions/dazed.md)**

Duration: 2 turns

[CON](../../core-rules/abilities/constitution.md) [Save](../../core-rules/saving-throws.md) ([DC](../../core-rules/dice-rolls.md) 13)

- Has [Disadvantage](../../core-rules/advantage.md) on [Wisdom](../../core-rules/abilities/wisdom.md) [Saving Throws](../../core-rules/saving-throws.md), can't take [Reactions](../../core-rules/resources.md), and loses the [Dexterity](../../core-rules/abilities/dexterity.md) bonus to their [Armour Class](../../core-rules/armour-class.md).
- Removed if an ally [Helps](../actions/help.md) this creature.

## How to learn

Granted by the equipment:

- [Ring of Spiteful Thunder](../../equipment/rings/ring-of-spiteful-thunder.md)

## Notes

- Spiteful Thunder can be used to inflict Dazed every turn with minimal effort. Dazed makes it more difficult for enemies to save against [certain spells](https://bg3.wiki/wiki/List_of_spell_saving_throws#Wisdom_save) like [Tasha's Hideous Laughter](../../spells/level-1/tashas-hideous-laughter.md). This can be very helpful against boss enemies with [Legendary Resistance](../../conditions/legendary-resistance.md) and [Magic Resistance](https://bg3.wiki/wiki/Magic_Resistance).
- The saving throw is hidden and not shown in the combat log.

## Bugs

- Spiteful Thunder requires targets affected by [Reverberation](../../conditions/reverberation.md) to make a save upon receiving *any* type of damage from the wearer, not just [Thunder](../../core-rules/damage-types/thunder.md).

---
id: snowburst
title_en: Snowburst
section: features/passive
source_url: https://bg3.wiki/wiki/Snowburst
source_revision: 433167
source_lastmod: '2026-11-28T13:25:11Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Passive item features
- Passive features
uids:
- MAG_Frost_GenerateSurfaceOnColdDamage_Ring_Passive
properties:
  _: 'Recharge: Per attack'
---

# Snowburst

**Snowburst** is a passive feature that creates ice surfaces wherever the wearer deals cold damage.

## Description

When the wearer deals [Cold](../../core-rules/damage-types/cold.md) damage, they also create a 4.5 m (15 ft) circle of [Ice](../../core-rules/surfaces/ice.md) around the target(s).

## Properties

- **Details**

- Recharge: Per attack

## Technical details

UID

`MAG_Frost_GenerateSurfaceOnColdDamage_Ring_Passive`

Property flags: OncePerAttack

Stats functor context: `OnDamage`

## Area: Ice

**[Ice](../../core-rules/surfaces/ice.md)**Duration: 2 turnsAoE: 2 m (7 ft) Radius Difficult terrain - [movement speed](../../core-rules/resources.md) is halved and creatures may fall Prone. Type: [Surface](../../core-rules/areas.md) Condition: Prone **[Prone](../../conditions/prone.md)**Duration: 1 turn[DEX](../../core-rules/abilities/dexterity.md) [Save](../../core-rules/saving-throws.md) ([Spell save DC](../../core-rules/dice-rolls.md)) • Can't move or take [Actions](../../core-rules/resources.md), [Bonus Actions](../../core-rules/resources.md), or [Reactions](../../core-rules/resources.md), and has [Disadvantage](../../core-rules/advantage.md) on [Strength](../../core-rules/abilities/strength.md) and [Dexterity](../../core-rules/abilities/dexterity.md) [Saving Throws](../../core-rules/saving-throws.md).<br>• Attacks against a Prone creature have [Advantage](../../core-rules/advantage.md) if they're made within 3 m (10 ft) of the creature.<br>• A Prone creature must spend half its [Movement Speed](../../core-rules/resources.md) to stand up.<br>• Falling Prone immediately ends [Concentration](../../core-rules/concentration.md).<br>• If a creatures falls Prone on its turn, the turn immediately ends. Condition: Difficult Terrain **[Difficult Terrain](../../conditions/difficult-terrain.md)**Duration: Whilst on surface • [Movement Speed](../../core-rules/resources.md) halved

## How to learn

Granted by the equipment:

- [Snowburst Ring](../../equipment/rings/snowburst-ring.md)

## Notes

- Snowburst does not work with some spell effects that deal Cold damage after the initial casting, such as [Hunger of Hadar](../../spells/level-3/hunger-of-hadar.md) and the retaliation damage from [Armour of Agathys](../../spells/level-1/armour-of-agathys.md) and [Fire Shield: Chill](../../spells/level-4/fire-shield-chill.md).
- Snowburst does not work with [thrown](../../equipment/weapon-properties/thrown.md) weapons.

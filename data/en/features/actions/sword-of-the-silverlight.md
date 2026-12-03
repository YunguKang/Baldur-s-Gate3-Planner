---
id: sword-of-the-silverlight
title_en: Sword of the Silverlight
section: features/actions
source_url: https://bg3.wiki/wiki/Sword_of_the_Silverlight
source_revision: 407231
source_lastmod: '2026-11-28T13:27:19Z'
retrieved: '2026-12-03'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Class actions
- Actions
- Summoning actions
uids:
- Target_END_AllyAbility_NightsongSummon
properties:
  Cost: Action
  Details: 'Range: 18 m (60 ft)'
---

# Sword of the Silverlight

**Sword of the Silverlight** is a unique class action only available during the [Confront the Elder Brain](../../quests/confront-the-elder-brain.md) quest. It allows the party to summon [Dame Aylin](../../creatures/aylin.md) to aid them in battle.

## Description

Summon Dame Aylin, [Selûne's](../../creatures/selune.md) shining paladin, to join your side in battle.

Dismissed after combat until re-summoned.<br>Can't be summoned again if killed in combat.

## Properties

- **Cost**: [Action](../../core-rules/resources.md)
- **Details**: Range: 18 m (60 ft)

## Technical details

UID

`Target_END_AllyAbility_NightsongSummon`

Spell flags

CannotTargetCharacter, CannotTargetItems, [HasVerbalComponent](../../spells/technical/hasverbalcomponent-spell-flag.md), [IgnoreVisionBlock](../../spells/technical/ignorevisionblock-spell-flag.md), [IsLinkedSpellContainer](../../spells/technical/islinkedspellcontainer-spell-flag.md), Wildshape

## Creature: Dame Aylin

| [STR](../../core-rules/abilities/strength.md) **18** (+4) | [DEX](../../core-rules/abilities/dexterity.md) **10** | [CON](../../core-rules/abilities/constitution.md) **16** (+3) | [INT](../../core-rules/abilities/intelligence.md) **11** | [WIS](../../core-rules/abilities/wisdom.md) **13** (+1) | [CHA](../../core-rules/abilities/charisma.md) **17** (+3) |
|---|---|---|---|---|---|
| Duration | Duration | Duration | Until combat end turns | Until combat end turns | Until combat end turns |
| Hit Points | Hit Points | Hit Points | 85 | 85 | 85 |
| Armour Class | Armour Class | Armour Class | 18 | 18 | 18 |

Dame Aylin is equipped with a [Greatsword +1](../../equipment/weapons/greatsword-plus-1.md), dealing a total of 2d6 + 5 [Slashing](../../core-rules/damage-types/slashing.md) damage. Her great sword has the regular actions: [Main Hand Attack](main-hand-attack.md), [Cleave](cleave.md), [Pommel Strike](pommel-strike.md), [Lacerate](lacerate.md).

- **[Abjure Enemy](abjure-enemy.md) (Action + Channel Oath Charge)**: [Frighten](https://bg3.wiki/wiki/Abjure_Enemy:_Frightened_(condition)) an enemy. They have [Disadvantage](../../core-rules/advantage.md) on [ability checks](../../core-rules/abilities.md) and [Attack Rolls](../../core-rules/attacks.md), and they cannot move.

- **[Fly](fly-class-action.md) (Movement Speed (Half cost))**: Fly to a target position

- **[Lunar Blessing](lunar-blessing.md)**: Surround yourself in a pillar of Selûne's light, inflicting [Moonbeam](https://bg3.wiki/wiki/Moonbeam_(Condition)) on nearby foes. (Recharge: Per combat.)

- **[Lunar Flare](../../spells/level-2/lunar-flare.md) (Action + Level 2 Spell Slot)**: Fire a mote of moonlight that spills roiling [Holy Fire](../../core-rules/surfaces/holy-fire.md) in a 2 m (7 ft) radius where it impacts.

- **[Lunar Smite](../../spells/level-1/lunar-smite.md) (Action + Bonus Action + Level 1 Spell Slot)**: Engulf your weapon in Selûne's light, dealing an additional 1d6 [Radiant](../../core-rules/damage-types/radiant.md) damage and inflicting [Holy Fire](https://bg3.wiki/wiki/Holy_Fire_(Condition)) on a hit.

## How to learn

This spell is a variation of:<br>[Gather Your Allies](gather-your-allies-class-action.md)

Other ways to learn:

- By gaining [Aylin](../../creatures/aylin.md) as an ally, during [Gather Your Allies](../../quests/gather-your-allies-quest.md).

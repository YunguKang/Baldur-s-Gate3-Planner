---
id: black-fist-enforcers
title_en: Black Fist Enforcers
section: features/actions
source_url: https://bg3.wiki/wiki/Black_Fist_Enforcers
source_revision: 448728
source_lastmod: '2026-11-28T13:28:04Z'
retrieved: '2026-12-03'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Class actions
- Actions
- Summoning actions
uids:
- Target_END_AllyAbilities_ZhentarimSummon
properties:
  Cost: Action
  Details: 'Range: 18 m (60 ft)'
---

# Black Fist Enforcers

**Black Fist Enforcers** is a unique class action only available during the [Confront the Elder Brain](../../quests/confront-the-elder-brain.md) quest. It allows the party to summon [Slick Inatra](../../creatures/slick-inatra.md) and [Fishbait Arno](../../creatures/fishbait-arno.md) to aid them in the final battle.

## Description

Summon two elite assassin mercenaries from the Zhentarim's ranks.

Available only in combat.<br>Dismissed after combat until re-summoned.<br>Can't be summoned again if killed in combat.

## Properties

- **Cost**: [Action](../../core-rules/resources.md)
- **Details**: Range: 18 m (60 ft)

## Technical details

UID

`Target_END_AllyAbilities_ZhentarimSummon`

Spell flags

CannotTargetCharacter, CannotTargetItems, [HasVerbalComponent](../../spells/technical/hasverbalcomponent-spell-flag.md), [IgnoreVisionBlock](../../spells/technical/ignorevisionblock-spell-flag.md), [IsLinkedSpellContainer](../../spells/technical/islinkedspellcontainer-spell-flag.md), Wildshape

## Creature: Slick Inatra

| [STR](../../core-rules/abilities/strength.md) **12** (+1) | [DEX](../../core-rules/abilities/dexterity.md) **18** (+4) | [CON](../../core-rules/abilities/constitution.md) **12** (+1) | [INT](../../core-rules/abilities/intelligence.md) **10** | [WIS](../../core-rules/abilities/wisdom.md) **17** (+3) | [CHA](../../core-rules/abilities/charisma.md) **10** |
|---|---|---|---|---|---|
| Duration | Duration | Duration | Until combat end turns | Until combat end turns | Until combat end turns |
| Hit Points | Hit Points | Hit Points | 82 | 82 | 82 |
| Armour Class | Armour Class | Armour Class | 16 | 16 | 16 |

Slick Inatra is [Ranger](../../classes/ranger.md)/[Rogue](../../classes/rogue.md) multiclass with [Sneak Attack (Ranged)](sneak-attack-ranged.md) and [Extra Attack](../passive/extra-attack.md) equipped with a [Longbow +1](../../equipment/weapons/longbow-plus-1.md).

- **[Cunning Action: Dash](cunning-action-dash.md) (Bonus Action)**: Cover more distance this turn: double your [movement speed](../../core-rules/resources.md).

- **[Ensnaring Strike (Ranged)](../../spells/level-1/ensnaring-strike-ranged.md) (Action + Bonus Action + Level 1 Spell Slot)**: Your attack summons thorny vines that possibly [Ensnare](https://bg3.wiki/wiki/Ensnared_(Ensnaring_Strike)_(Condition)) your target.

- **[Sneak Attack (Ranged)](sneak-attack-ranged.md) (Action)**: Deal an extra 1d6 damage to a foe you have [Advantage](../../core-rules/advantage.md) against. (Recharge: Per turn.)

- **[Wolf Companion](wolf-companion.md) (Action)**: Summon a wolf that can inflict devastating wounds and knock down enemies with its [Lunging Bite](lunging-bite.md). (Recharge: [Short rest](../../core-rules/resting.md).)

## Creature: Fishbait Arno

| [STR](../../core-rules/abilities/strength.md) **11** | [DEX](../../core-rules/abilities/dexterity.md) **16** (+3) | [CON](../../core-rules/abilities/constitution.md) **13** (+1) | [INT](../../core-rules/abilities/intelligence.md) **12** (+1) | [WIS](../../core-rules/abilities/wisdom.md) **10** | [CHA](../../core-rules/abilities/charisma.md) **10** |
|---|---|---|---|---|---|
| Duration | Duration | Duration | Until combat end turns | Until combat end turns | Until combat end turns |
| Hit Points | Hit Points | Hit Points | 76 | 76 | 76 |
| Armour Class | Armour Class | Armour Class | 14 | 14 | 14 |
| Movement Speed | Movement Speed | Movement Speed | 7.5 m (25 ft) | 7.5 m (25 ft) | 7.5 m (25 ft) |
| Size | Size | Size | Small | Small | Small |

Fishbait Arno is [Rogue](../../classes/rogue.md) equipped with a [Rapier +1](../../equipment/weapons/rapier-plus-1.md).

- **[Cunning Action: Dash](cunning-action-dash.md) (Bonus Action)**: Cover more distance this turn: double your [movement speed](../../core-rules/resources.md).

- **[Flourish](flourish.md) (Bonus Action)**: Feint an attack to possibly throw your opponent [Off Balance](https://bg3.wiki/wiki/Off_Balance_(Condition)). (Recharge: [Short rest](../../core-rules/resting.md).)

- **[Piercing Strike](piercing-strike.md) (Action)**: Stab an enemy and possibly inflict [Gaping Wounds](https://bg3.wiki/wiki/Gaping_Wounds_(Condition)). (Recharge: [Short rest](../../core-rules/resting.md).)

- **[Sneak Attack (Melee)](sneak-attack-melee.md) (Action)**: Deal an extra 1d6 damage to a foe you have [Advantage](../../core-rules/advantage.md) against. (Recharge: Per turn.)

- **[Weakening Strike](weakening-strike.md) (Action)**: Target an enemy's hands with a non-lethal attack and possibly inflict [Weak Grip](https://bg3.wiki/wiki/Weak_Grip_(Condition)). (Recharge: [Short rest](../../core-rules/resting.md).)

## How to learn

This spell is a variation of:<br>[Gather Your Allies](gather-your-allies-class-action.md)

Other ways to learn:

- By completing the quest [Aid the Underduke](../../quests/aid-the-underduke.md) and siding with the [Zhentarim](../../lore/zhentarim.md) against the Guild, gaining the Zhentarim as an ally during [Gather Your Allies](../../quests/gather-your-allies-quest.md).

## Notes

- Slick Inatra and Fishbait Arno will be replaced by [Gravedigger Karcen](../../creatures/gravedigger-karcen.md) and [Phase](../../creatures/phase.md) if they are killed during the battle for the Guildhall. If they have also died, generic NPCs [Zhent Elf](../../creatures/zhent-elf.md) and [Zhent Half-Elven](../../creatures/zhent-half-elven.md) will in turn be the summoned fallback characters.

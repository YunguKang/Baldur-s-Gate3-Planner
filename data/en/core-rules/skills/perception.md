---
id: perception
title_en: Perception
section: core-rules/skills
source_url: https://bg3.wiki/wiki/Perception
source_revision: 421745
source_lastmod: '2026-11-26T17:47:21Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Skills
---

# Perception

**Perception** is a [Wisdom](../abilities/wisdom.md)-based [Skill](../abilities.md).

The higher a creature's Wisdom Score, the more likely it will succeed on Perception [Checks](../abilities.md) to spot hidden objects or creatures.

> “ Observe your environment. Spot hidden details. „

— In-game skill description

## Proficiency

Characters who are **proficient** in Perception can add their [Proficiency Bonus](../proficiency.md) when making [Ability Checks](../abilities.md).

The following classes can choose to select **Perception** as a proficient skill at Level 1:

- [Barbarian](../../classes/barbarian.md)
- [Bard](../../classes/bard.md)
- [Druid](../../classes/druid.md)
- [Fighter](../../classes/fighter.md)
- [Ranger](../../classes/ranger.md)
- [Rogue](../../classes/rogue.md)

The following [races](../../races/races.md) are proficient in **Perception**:

- [Elf](../../races/elf.md)
- [Drow](../../races/drow.md)

## Uses

### World perception

World or environment perception checks are used to determine whether a player character successfully detects [traps](../trap.md), hidden containers or mechanisms, ambushes, or other details in their environment. These are regular [skill checks](../dice-rolls.md) that are performed automatically when the player character is close enough to the thing that can be detected.

Characters with [Dungeon Delver: Perception](../../features/passive/dungeon-delver-perception.md) from the [Dungeon Delver](../../feats/feats.md) feat have [Advantage](../advantage.md) on these checks.

*Note:* These are sometimes erroneously referred to as passive perception checks, which they typically are in D&D tabletop, but in Baldur's Gate 3 they are instead implemented as automatic rolls. In the game engine, they are referred to as `KnowledgeCheck`.

When a roll of this nature is made, a dice roll audio effect is played and a small indicator in the corner of the screen displays success or failure.

### Passive perception

[Passive checks](../passive-checks.md) are ability or skill checks that don't involve an active d20 roll. Instead, the result is determined directly by a formula. In the case of passive Perception checks:

10 + [Wisdom](../abilities/wisdom.md) modifier + [proficiency bonus](../proficiency.md) (if proficient) + advantage modifier + (any other modifiers)

In Baldur's Gate 3, passive perception is mostly used by non-player creatures to determine the [Difficulty Class](../dice-rolls.md) of the [Stealth](stealth.md) check that a player character needs to make to remain [hidden](../../features/actions/hide.md). The roll made by the player character is listed as a *Hiding Check* in the combat log.

Many creatures also have unlisted flat bonuses to their perception. For example, [owlbears](../../creatures/owlbear.md) have a +5 bonus and [worgs](../../creatures/worg.md) have a +4 bonus. However, since skills are not shown when inspecting an enemy, this information is not readily available in game.

### Stealth perception

When a player character performs a [stealth attack](stealth.md), they roll a Stealth check to remain undetected. Though not shown explicitly, the [Difficulty Class](../dice-rolls.md) of the *Stealth Check* displayed in the combat log is determined by an active Perception check made by the target or a witness. The creature-specific flat bonuses mentioned in the previous section apply.

## Ways to boost or penalize

Raising or lowering [Wisdom](../abilities/wisdom.md) will also boost/penalize the Wisdom modifier (and therefore Perception) by 1 every even number, up or down.

| Name | Bonus or<br> Penalty | Notes |
|---|---|---|
| [Ambusher](../../equipment/weapons/ambusher.md) | Advantage |  |
| [Elixir of Halfling Luck](https://bg3.wiki/wiki/Elixir_of_Halfling_Luck) | Advantage | All ability checks |
| [Elixir of Human Versatility](https://bg3.wiki/wiki/Elixir_of_Human_Versatility) | Proficiency | All skills |
| [Faltering Will](https://bg3.wiki/wiki/Faltering_Will) | Disadvantage | All Wisdom ability checks |
| [Halberd of Vigilance](../../equipment/weapons/halberd-of-vigilance.md) | Advantage |  |
| [Hellrider Longbow](../../equipment/weapons/hellrider-longbow.md) | Advantage |  |
| [Justiciar's Greatshield](https://bg3.wiki/wiki/Justiciar's_Greatshield) | Advantage |  |
| [Mask of Soul Perception](../../equipment/headwear/mask-of-soul-perception.md) | +2 |  |
| [Selûne's Spear of Night](../../equipment/weapons/selunes-spear-of-night.md) | Advantage |  |
| [Sentinel Shield](../../equipment/shields/sentinel-shield.md) | Advantage |  |
| [Shapeshifter's Boon Ring](../../equipment/rings/shapeshifters-boon-ring.md) | +1d4 | All ability checks while shapeshifted/disguised |
| [Spoiled Treacle Tart](https://bg3.wiki/wiki/Spoiled_Treacle_Tart) | Disadvantage | All Intelligence/Wisdom ability checks |
| [Watcher's Shield](https://bg3.wiki/wiki/Watcher's_Shield) | Advantage |  |

| Name | Bonus or<br> Penalty | Notes |
|---|---|---|
| [Ascendant Bite](../../features/actions/ascendant-bite.md) | -1 (target)<br>+1 (user) | All ability checks |
| [Astral Knowledge: Wisdom](https://bg3.wiki/wiki/Astral_Knowledge:_Wisdom) | Proficiency |  |
| [Bardic Inspiration](../../features/actions/bardic-inspiration-class-action.md)<br> [Combat Inspiration](../../features/actions/combat-inspiration.md) | +1d6<br>+1d8<br>+1d10 | Next ability check |
| [Bend Luck: Ability Check Bonus](https://bg3.wiki/wiki/Bend_Luck:_Ability_Check_Bonus) | +1d4 | All ability checks |
| [Bestow Curse: Wisdom Disadvantage](https://bg3.wiki/wiki/Bestow_Curse:_Wisdom_Disadvantage) | Disadvantage | All Wisdom ability checks |
| [Bolstering Magic: Boon](../../features/actions/bolstering-magic-boon.md) | +1d4 | All ability checks |
| [Contagion: Blinding Sickness](https://bg3.wiki/wiki/Contagion:_Blinding_Sickness) | Disadvantage | All Wisdom ability checks |
| [Cosmic Omen: Ability Check](https://bg3.wiki/wiki/Cosmic_Omen:_Ability_Check) | +1d6 | All ability checks |
| [Cutting Words](../../features/passive/cutting-words.md) | -1d6 | All ability checks |
| [Ethel's Insect Plague](https://bg3.wiki/wiki/Ethel's_Insect_Plague) | Disadvantage |  |
| [Guidance](../../spells/level-0/guidance.md) | +1d4 | All ability checks |
| [Hex (Wisdom)](https://bg3.wiki/wiki/Hex_(Wisdom)) | Disadvantage | All Wisdom ability checks |
| [Improved Bardic Inspiration](../../features/actions/improved-bardic-inspiration-class-action.md) | +1d12 | Next ability check |
| [Insect Plague](../../spells/level-5/insect-plague.md) | Disadvantage |  |
| [Knowledge of the Ages: Wisdom](https://bg3.wiki/wiki/Knowledge_of_the_Ages:_Wisdom) | Proficiency |  |
| [Owl's Wisdom](https://bg3.wiki/wiki/Owl's_Wisdom) | Advantage | All Wisdom ability checks |
| [Psychic Rend](https://bg3.wiki/wiki/Psychic_Rend) | Disadvantage | All Intelligence/Wisdom ability checks |
| [Vampire Bite](https://bg3.wiki/wiki/Vampire_Bite) | -1 (target)<br>+1 (user) | All ability checks |

| Name | Bonus or<br> Penalty | Notes |
|---|---|---|
| [Aspect of the Beast: Eagle](../../features/passive/aspect-of-the-beast-eagle.md) | Advantage |  |
| [Aura of Possibility](https://bg3.wiki/wiki/Aura_of_Possibility_(condition)) | +10 | All ability checks |
| [Bliss Spores](https://bg3.wiki/wiki/Bliss_Spores) | +1d6 | All ability checks |
| [Blood-draw Sickness](https://bg3.wiki/wiki/Blood-draw_Sickness) | -1 | All ability checks |
| [Dark One's Own Luck](../../features/passive/dark-ones-own-luck.md) | +1d10 | All ability checks once per short rest |
| [Dungeon Delver: Perception](../../features/passive/dungeon-delver-perception.md) | Advantage |  |
| [Forbidden Knowledge](../../features/passive/forbidden-knowledge.md) | +1 | All Wisdom ability checks |
| [Hands Off, Petal](https://bg3.wiki/wiki/Hands_Off,_Petal) | Disadvantage | All Wisdom ability checks |
| [Jack of All Trades](../../features/passive/jack-of-all-trades.md) | Proficiency bonus/2 | All skills not proficient in |
| [Light Sensitivity](https://bg3.wiki/wiki/Light_Sensitivity) | Disadvantage |  |
| [Paid the Price](../../conditions/paid-the-price.md) | Disadvantage |  |
| [Sunlight Sensitivity](https://bg3.wiki/wiki/Sunlight_Sensitivity) | Disadvantage |  |
| [Whispers of Madness](../../conditions/whispers-of-madness.md) | Disadvantage | All Wisdom ability checks |

---
id: stealth
title_en: Stealth
section: core-rules/skills
source_url: https://bg3.wiki/wiki/Stealth
source_revision: 404014
source_lastmod: '2026-11-29T20:27:22Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Skills
---

# Stealth

**Stealth** is a [Dexterity](../abilities/dexterity.md)-based [Skill](https://bg3.wiki/wiki/Skills).

The higher a creature's Dexterity Score, the more likely they will succeed on Stealth [Checks](https://bg3.wiki/wiki/Checks) to stay hidden from enemies or other NPCs.

> “ Stay out of sight. Melt into the shadows. „

— In-game skill description

## Proficiency

Characters who are **proficient** in Stealth can add their [Proficiency Bonus](https://bg3.wiki/wiki/Proficiency_Bonus) when making [Ability Checks](../abilities.md).

The following [backgrounds](../../backgrounds/backgrounds.md) grant proficiency in **Stealth**:

- [Criminal](../../backgrounds/criminal.md)
- [Urchin](../../backgrounds/urchin.md)

The following [races](../../races/races.md) are proficient in **Stealth**:

- [Wood Elf](https://bg3.wiki/wiki/Wood_Elf)
- [Wood Half-Elf](https://bg3.wiki/wiki/Wood_Half-Elf)

The following [races](../../races/races.md) have [advantage](../advantage.md) in **Stealth**:

- [Lightfoot Halfling](https://bg3.wiki/wiki/Lightfoot_Halfling)
- [Deep Gnome](https://bg3.wiki/wiki/Deep_Gnome)

The following classes can choose to select **Stealth** as a proficient skill at Level 1:

- [Bard](../../classes/bard.md)
- [Monk](../../classes/monk.md)
- [Ranger](../../classes/ranger.md)
- [Rogue](../../classes/rogue.md)

## Uses

### Hiding

Stealth is used to remain undetected while using [Hide](../../features/actions/hide.md) within the line of sight of non-allied creatures. If a hiding character enters a non-allied creature's line of sight and is:

- In a [Clear Area](https://bg3.wiki/wiki/Clear_Area) or within melee range, they are spotted immediately, without a Stealth check.
- [Lightly Obscured](https://bg3.wiki/wiki/Lightly_Obscured), a Stealth check is made every turn, or every 6 seconds outside turn-based mode. The [DC](https://bg3.wiki/wiki/Difficulty_Class) is the other creature's [Passive Perception](https://bg3.wiki/wiki/Passive_Perception).
- [Heavily Obscured](https://bg3.wiki/wiki/Heavily_Obscured), a Stealth check is not made.
- Note: Many creatures have a hidden 2 m (7 ft) [Darkvision](../../features/passive/darkvision.md) passive, and in this range it will be treated as below.

When hiding within the range of a creature's [Darkvision](../../features/passive/darkvision.md) or [Superior Darkvision](../../features/passive/superior-darkvision.md):

- [Lightly Obscured](https://bg3.wiki/wiki/Lightly_Obscured) creatures count as being in a [Clear Area](https://bg3.wiki/wiki/Clear_Area) instead.
- [Heavily Obscured](https://bg3.wiki/wiki/Heavily_Obscured) creatures count as being [Lightly Obscured](https://bg3.wiki/wiki/Lightly_Obscured) instead.
- Creatures within [Fog Cloud](../../spells/level-1/fog-cloud.md) or [Darkness](../../spells/level-2/darkness.md) continue to count as being [Heavily Obscured](https://bg3.wiki/wiki/Heavily_Obscured).

When hiding within the range of a creature's [Devil's Sight](https://bg3.wiki/wiki/Devil's_Sight) or [Born into Darkness](https://bg3.wiki/wiki/Born_into_Darkness):

- Creatures within [Fog Cloud](../../spells/level-1/fog-cloud.md) or [Darkness](../../spells/level-2/darkness.md) count as being [Lightly Obscured](https://bg3.wiki/wiki/Lightly_Obscured) instead.

A character hiding outside all lines of sight is never spotted; Stealth checks are not made until entering the line of sight of a non-allied creature. Rolling a 1 is considered a Critical Failure and causes the character to be spotted immediately.

### Stealth attacks

> Not to be confused with [Sneak Attack](https://bg3.wiki/wiki/Sneak_Attack)

Stealth checks enable a character to remain undetected after making a ranged attack from outside the line of sight of enemies. This does *not* require [Hiding](../../features/actions/hide.md), although doing so provides [Advantage](../advantage.md) on the [attack roll](../attacks.md) and is therefore advisable anyway. Note that attacking immediately ends hiding, so undetected stealth attacks cannot be made while hiding within line of sight.

Once the player character performs the attack, if they are not in the line of sight (aka 'vision cone') of the target or any non-allied creature who could witness the attack, the character then performs a *Stealth Check* as shown in the combat log. This happens regardless of whether the attack hits or misses. The Stealth check has [Disadvantage](https://bg3.wiki/wiki/Disadvantage) by default and can be cancelled by having any source of [Advantage](../advantage.md) on the check.

The [Difficulty Class](https://bg3.wiki/wiki/Difficulty_Class) (DC) is determined by a [Perception](perception.md) check made by the target and / or witnesses, though this roll is not shown in the combat log; its result is merely shown as the DC of the subsequent Stealth check by the attacker. In other words, the attacker's Stealth [contests](https://bg3.wiki/wiki/Contest) the Perception of the target and / or witnesses. Due to a bug, the target of the attack also benefits from [Halfling Luck](https://bg3.wiki/wiki/Halfling_Luck) or [Reliable Talent](https://bg3.wiki/wiki/Reliable_Talent) on their Perception check along with the attacker on their Stealth check. These effects are of benefit to the attacker regardless of the bug due to the ability to avoid critical fails and accumulate more Stealth bonuses than the target's Perception bonuses.

If the check succeeds, the attacker remains undetected and the target begins searching for the source of the attack. For five turns after a successful check, or 30 seconds if not in turn-based mode, the target will have [Advantage](../advantage.md) on any subsequent [Perception](perception.md) checks.

In what may be a bug, failing the check begins combat immediately, even if attacking the target would have otherwise lead to a "you have committed a crime" dialogue instead.

In what is very likely a bug, the raw result (before bonuses) of the Perception roll made by the target or witness often seems to equal the raw result of the subsequent Stealth check made by the attacker. This does not always happen, but happens much more frequently than would be expected by chance alone.

- This counter-stochastic behaviour is difficult to isolate via in-game testing, since the Perception roll is invisible, and its result is only shown with modifiers already applied: as the [Difficulty Class](https://bg3.wiki/wiki/Difficulty_Class) of the *Stealth Check* made by the attacker.
- For example, when attacking [Helsik](https://bg3.wiki/wiki/Helsik) from outside her line of sight, the *Stealth Check* in the combat log will often display a Difficulty Class and raw d20 result (before bonuses) such as: 14 vs. 11, 15 vs. 12, 21 vs. 18, and so on. This is because Helsik has a +3 bonus on Perception rolls from Wisdom, meaning the raw d20 results for her Perception roll and the player's Stealth roll are *actually equal* in these examples.
- At this time, this is presumed to be an intermittent bug which often causes the two d20 rolls to have the same result - a failure in the game's randomization logic.

Lines of sight of non-party creatures can be viewed by holding the **Show Sneak Cones** key; Left Shift by default. They can be manipulated using distractions such as [Minor Illusion](https://bg3.wiki/wiki/Minor_Illusion) or [Meow](https://bg3.wiki/wiki/Meow), which compel a creature to turn towards a specific direction and / or walk to another location, creating an opening for a stealth attack.

### Invisibility

Stealth checks are used to maintain [Greater Invisibility](https://bg3.wiki/wiki/Greater_Invisibility_(condition)) when performing an action while under its effect. The [Difficulty Class](https://bg3.wiki/wiki/Difficulty_Class) (DC) for this kind of check begins at 15, then becomes 17, then increases by 1 for each subsequent check.

- Outside of [Honour](https://bg3.wiki/wiki/Honour) mode, the DC scales *linearly*: DC=15+(number of previous successful Stealth checks)
- In Honour mode, the DC scales *quadratically*: DC=15+(number of previous successful Stealth checks)2

Actions with the [Invisible](https://bg3.wiki/wiki/Invisible_(spell_flag)) flag can be performed without this Stealth check. They also do not increase the Stealth check DC of subsequent actions.

## Ways to boost or penalize

| Name | Bonus or<br> Penalty | Notes |
|---|---|---|
| [Assassin's Shortsword](https://bg3.wiki/wiki/Assassin's_Shortsword) | Advantage |  |
| [Dark Justiciar Half-Plate (Rare)](https://bg3.wiki/wiki/Dark_Justiciar_Half-Plate_(Rare)) | Advantage | (while obscured)[1] |
| [Dark Justiciar Half-Plate (Very Rare)](https://bg3.wiki/wiki/Dark_Justiciar_Half-Plate_(Very_Rare)) | Advantage | (while obscured)[1] |
| [Drow Studded Leather Armour](https://bg3.wiki/wiki/Drow_Studded_Leather_Armour) | +1 |  |
| [Elegant Studded Leather](https://bg3.wiki/wiki/Elegant_Studded_Leather) | Advantage |  |
| [Elixir of Halfling Luck](https://bg3.wiki/wiki/Elixir_of_Halfling_Luck) | Advantage | All ability checks |
| [Elixir of Human Versatility](https://bg3.wiki/wiki/Elixir_of_Human_Versatility) | Proficiency | All skills |
| [Gloomstrand Shield](https://bg3.wiki/wiki/Gloomstrand_Shield) | +1 |  |
| [Hedge Wanderer Armour](https://bg3.wiki/wiki/Hedge_Wanderer_Armour) | +1 | All Dexterity ability checks |
| [Hide Armour +1](https://bg3.wiki/wiki/Hide_Armour_%2B1) | +1 | All Dexterity ability checks |
| [Hide Armour +2](https://bg3.wiki/wiki/Hide_Armour_%2B2) | +1 | All Dexterity ability checks |
| [Leather Armour +1](https://bg3.wiki/wiki/Leather_Armour_%2B1) | +1 | All Dexterity ability checks |
| [Leather Armour +2](https://bg3.wiki/wiki/Leather_Armour_%2B2) | +2 | +1 to other Dexterity ability checks |
| [Penumbral Armour](https://bg3.wiki/wiki/Penumbral_Armour) | +3 | (while obscured) |
| [Resonance Stone](https://bg3.wiki/wiki/Resonance_Stone) | Advantage | All physical ability checks |
| [Ring of Shadows](https://bg3.wiki/wiki/Ring_of_Shadows) | +10 | (via [Pass Without Trace](https://bg3.wiki/wiki/Pass_Without_Trace)) |
| [Scarlet Leather Armour](https://bg3.wiki/wiki/Scarlet_Leather_Armour) | +1 |  |
| [Shadeclinger Armour](https://bg3.wiki/wiki/Shadeclinger_Armour) | +1 |  |
| [Shapeshifter's Boon Ring](https://bg3.wiki/wiki/Shapeshifter's_Boon_Ring) | +1d4 | All ability checks while shapeshifted/disguised |
| [Smuggler's Ring](https://bg3.wiki/wiki/Smuggler's_Ring) | +2 |  |
| [Spidersilk Armour](https://bg3.wiki/wiki/Spidersilk_Armour) | +1 |  |
| [The Graceful Cloth](https://bg3.wiki/wiki/The_Graceful_Cloth) | Advantage | All Dexterity ability checks, +2 Dexterity |
| [Viconia's Priestess Robe](https://bg3.wiki/wiki/Viconia's_Priestess_Robe) | Advantage | (while obscured)[1] |

1. ↑ 1.0 1.1 1.2 These items are described in-game as providing [Advantage](../advantage.md) on stealth checks while the wearer is [Obscured](https://bg3.wiki/wiki/Obscured), but are currently bugged; they always apply their bonus without any obscurity level checks, even if in a [Clear Area](https://bg3.wiki/wiki/Clear_Area)

#### Disadvantage on Skill Checks

With the exception of the following items, all [Heavy Armour](https://bg3.wiki/wiki/Heavy_Armour) and all variations of [Scale Mail](https://bg3.wiki/wiki/Scale_Mail) and [Half Plate Armour](https://bg3.wiki/wiki/Half_Plate_Armour) provide [Disadvantage](https://bg3.wiki/wiki/Disadvantage) on Stealth checks.

- [Armour of Agility](https://bg3.wiki/wiki/Armour_of_Agility)
- [Helldusk Armour](https://bg3.wiki/wiki/Helldusk_Armour)
- [Protective Plate](https://bg3.wiki/wiki/Protective_Plate)
- [Unwanted Masterwork Scalemail](https://bg3.wiki/wiki/Unwanted_Masterwork_Scalemail)
- [Yuan-Ti Scale Mail](https://bg3.wiki/wiki/Yuan-Ti_Scale_Mail)
- [Sharpened Snare Cuirass](https://bg3.wiki/wiki/Sharpened_Snare_Cuirass)

| Name | Bonus or<br> Penalty | Notes |
|---|---|---|
| [Ascendant Bite](https://bg3.wiki/wiki/Ascendant_Bite) | -1 (target)<br>+1 (user) | All ability checks |
| [Aspect of the Wolf](https://bg3.wiki/wiki/Aspect_of_the_Wolf) | +DEX mod | Dexterity modifier of the user |
| [Astral Knowledge: Dexterity](https://bg3.wiki/wiki/Astral_Knowledge:_Dexterity) | Proficiency | All Dexterity skills |
| [Bardic Inspiration](https://bg3.wiki/wiki/Bardic_Inspiration_(class_action))<br> [Combat Inspiration](https://bg3.wiki/wiki/Combat_Inspiration) | +1d6<br>+1d8<br>+1d10 | Next ability check |
| [Bend Luck: Ability Check Bonus](https://bg3.wiki/wiki/Bend_Luck:_Ability_Check_Bonus) | +1d4 | All ability checks |
| [Bend Luck: Ability Check Penalty](https://bg3.wiki/wiki/Bend_Luck:_Ability_Check_Penalty) | -1d4 | All ability checks |
| [Bestow Curse: Dexterity Disadvantage](https://bg3.wiki/wiki/Bestow_Curse:_Dexterity_Disadvantage) | Disadvantage | All Dexterity ability checks |
| [Blessing of the Trickster](https://bg3.wiki/wiki/Blessing_of_the_Trickster) | Advantage |  |
| [Bolstering Magic: Boon](https://bg3.wiki/wiki/Bolstering_Magic:_Boon) | +1d4 | All ability checks |
| [Cat's Grace](https://bg3.wiki/wiki/Cat's_Grace) | Advantage | All Dexterity ability checks |
| [Contagion: Seizure](https://bg3.wiki/wiki/Contagion:_Seizure) | Disadvantage | All Dexterity ability checks |
| [Cosmic Omen: Ability Check](https://bg3.wiki/wiki/Cosmic_Omen:_Ability_Check) | +1d6 | All ability checks |
| [Cutting Words](https://bg3.wiki/wiki/Cutting_Words) | -1d6 | All ability checks |
| [Guidance](../../spells/level-0/guidance.md) | +1d4 | All ability checks |
| [Hex (Dexterity)](https://bg3.wiki/wiki/Hex_(Dexterity)) | Disadvantage | All Dexterity ability checks |
| [Hide in Plain Sight](https://bg3.wiki/wiki/Hide_in_Plain_Sight) | +10 |  |
| [Improved Bardic Inspiration](https://bg3.wiki/wiki/Improved_Bardic_Inspiration_(class_action)) | +1d12 | Next ability check |
| [Knowledge of the Ages: Dexterity](https://bg3.wiki/wiki/Knowledge_of_the_Ages:_Dexterity) | Proficiency | All Dexterity skills |
| [Pass Without Trace](https://bg3.wiki/wiki/Pass_Without_Trace) | +10 |  |
| [Vampire Bite](https://bg3.wiki/wiki/Vampire_Bite) | -1 (target)<br>+1 (user) | All ability checks |

| Name | Bonus or<br> Penalty | Notes |
|---|---|---|
| [Aura of Possibility](https://bg3.wiki/wiki/Aura_of_Possibility_(condition)) | +10 | All ability checks |
| [Bliss Spores](https://bg3.wiki/wiki/Bliss_Spores) | +1d6 | All ability checks |
| [Blood-draw Sickness](https://bg3.wiki/wiki/Blood-draw_Sickness) | -1 | All ability checks |
| [Dark One's Own Luck](https://bg3.wiki/wiki/Dark_One's_Own_Luck) | +1d10 | All ability checks once per short rest |
| [Drunk](https://bg3.wiki/wiki/Drunk) | Disadvantage | All Dexterity ability checks |
| [Jack of All Trades](../../features/passive/jack-of-all-trades.md) | Proficiency bonus/2 | All skills not proficient in |
| [Off Balance](https://bg3.wiki/wiki/Off_Balance) | Disadvantage | All Dexterity ability checks |
| [Remarkable Athlete: Proficiency](https://bg3.wiki/wiki/Remarkable_Athlete:_Proficiency) | Proficiency bonus/2 | All Strength/Dexterity/Constitution skills not proficient in |
| [Shocked](https://bg3.wiki/wiki/Shocked) | Disadvantage | All Dexterity ability checks |
| [Slightly Drunk](https://bg3.wiki/wiki/Slightly_Drunk) | Disadvantage | All Dexterity ability checks |

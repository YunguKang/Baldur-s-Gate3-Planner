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

**Stealth** is a [Dexterity](../abilities/dexterity.md)-based [Skill](../abilities.md).

The higher a creature's Dexterity Score, the more likely they will succeed on Stealth [Checks](../abilities.md) to stay hidden from enemies or other NPCs.

> “ Stay out of sight. Melt into the shadows. „

— In-game skill description

## Proficiency

Characters who are **proficient** in Stealth can add their [Proficiency Bonus](../proficiency.md) when making [Ability Checks](../abilities.md).

The following [backgrounds](../../backgrounds/backgrounds.md) grant proficiency in **Stealth**:

- [Criminal](../../backgrounds/criminal.md)
- [Urchin](../../backgrounds/urchin.md)

The following [races](../../races/races.md) are proficient in **Stealth**:

- [Wood Elf](../../races/elf.md)
- [Wood Half-Elf](../../races/half-elf.md)

The following [races](../../races/races.md) have [advantage](../advantage.md) in **Stealth**:

- [Lightfoot Halfling](../../races/halfling.md)
- [Deep Gnome](../../races/gnome.md)

The following classes can choose to select **Stealth** as a proficient skill at Level 1:

- [Bard](../../classes/bard.md)
- [Monk](../../classes/monk.md)
- [Ranger](../../classes/ranger.md)
- [Rogue](../../classes/rogue.md)

## Uses

### Hiding

Stealth is used to remain undetected while using [Hide](../../features/actions/hide.md) within the line of sight of non-allied creatures. If a hiding character enters a non-allied creature's line of sight and is:

- In a [Clear Area](../../conditions/clear-area.md) or within melee range, they are spotted immediately, without a Stealth check.
- [Lightly Obscured](../../conditions/lightly-obscured.md), a Stealth check is made every turn, or every 6 seconds outside turn-based mode. The [DC](../dice-rolls.md) is the other creature's [Passive Perception](perception.md).
- [Heavily Obscured](../../conditions/heavily-obscured.md), a Stealth check is not made.
- Note: Many creatures have a hidden 2 m (7 ft) [Darkvision](../../features/passive/darkvision.md) passive, and in this range it will be treated as below.

When hiding within the range of a creature's [Darkvision](../../features/passive/darkvision.md) or [Superior Darkvision](../../features/passive/superior-darkvision.md):

- [Lightly Obscured](../../conditions/lightly-obscured.md) creatures count as being in a [Clear Area](../../conditions/clear-area.md) instead.
- [Heavily Obscured](../../conditions/heavily-obscured.md) creatures count as being [Lightly Obscured](../../conditions/lightly-obscured.md) instead.
- Creatures within [Fog Cloud](../../spells/level-1/fog-cloud.md) or [Darkness](../../spells/level-2/darkness.md) continue to count as being [Heavily Obscured](../../conditions/heavily-obscured.md).

When hiding within the range of a creature's [Devil's Sight](../../features/passive/devils-sight.md) or [Born into Darkness](../../features/passive/born-into-darkness.md):

- Creatures within [Fog Cloud](../../spells/level-1/fog-cloud.md) or [Darkness](../../spells/level-2/darkness.md) count as being [Lightly Obscured](../../conditions/lightly-obscured.md) instead.

A character hiding outside all lines of sight is never spotted; Stealth checks are not made until entering the line of sight of a non-allied creature. Rolling a 1 is considered a Critical Failure and causes the character to be spotted immediately.

### Stealth attacks

> Not to be confused with [Sneak Attack](../../disambiguation/sneak-attack-disambiguation.md)

Stealth checks enable a character to remain undetected after making a ranged attack from outside the line of sight of enemies. This does *not* require [Hiding](../../features/actions/hide.md), although doing so provides [Advantage](../advantage.md) on the [attack roll](../attacks.md) and is therefore advisable anyway. Note that attacking immediately ends hiding, so undetected stealth attacks cannot be made while hiding within line of sight.

Once the player character performs the attack, if they are not in the line of sight (aka 'vision cone') of the target or any non-allied creature who could witness the attack, the character then performs a *Stealth Check* as shown in the combat log. This happens regardless of whether the attack hits or misses. The Stealth check has [Disadvantage](../advantage.md) by default and can be cancelled by having any source of [Advantage](../advantage.md) on the check.

The [Difficulty Class](../dice-rolls.md) (DC) is determined by a [Perception](perception.md) check made by the target and / or witnesses, though this roll is not shown in the combat log; its result is merely shown as the DC of the subsequent Stealth check by the attacker. In other words, the attacker's Stealth [contests](../dice-rolls.md) the Perception of the target and / or witnesses. Due to a bug, the target of the attack also benefits from [Halfling Luck](../../features/passive/halfling-luck.md) or [Reliable Talent](../../features/passive/reliable-talent.md) on their Perception check along with the attacker on their Stealth check. These effects are of benefit to the attacker regardless of the bug due to the ability to avoid critical fails and accumulate more Stealth bonuses than the target's Perception bonuses.

If the check succeeds, the attacker remains undetected and the target begins searching for the source of the attack. For five turns after a successful check, or 30 seconds if not in turn-based mode, the target will have [Advantage](../advantage.md) on any subsequent [Perception](perception.md) checks.

In what may be a bug, failing the check begins combat immediately, even if attacking the target would have otherwise lead to a "you have committed a crime" dialogue instead.

In what is very likely a bug, the raw result (before bonuses) of the Perception roll made by the target or witness often seems to equal the raw result of the subsequent Stealth check made by the attacker. This does not always happen, but happens much more frequently than would be expected by chance alone.

- This counter-stochastic behaviour is difficult to isolate via in-game testing, since the Perception roll is invisible, and its result is only shown with modifiers already applied: as the [Difficulty Class](../dice-rolls.md) of the *Stealth Check* made by the attacker.
- For example, when attacking [Helsik](../../creatures/helsik.md) from outside her line of sight, the *Stealth Check* in the combat log will often display a Difficulty Class and raw d20 result (before bonuses) such as: 14 vs. 11, 15 vs. 12, 21 vs. 18, and so on. This is because Helsik has a +3 bonus on Perception rolls from Wisdom, meaning the raw d20 results for her Perception roll and the player's Stealth roll are *actually equal* in these examples.
- At this time, this is presumed to be an intermittent bug which often causes the two d20 rolls to have the same result - a failure in the game's randomization logic.

Lines of sight of non-party creatures can be viewed by holding the **Show Sneak Cones** key; Left Shift by default. They can be manipulated using distractions such as [Minor Illusion](../../spells/level-0/minor-illusion.md) or [Meow](../../features/actions/meow.md), which compel a creature to turn towards a specific direction and / or walk to another location, creating an opening for a stealth attack.

### Invisibility

Stealth checks are used to maintain [Greater Invisibility](../../conditions/greater-invisibility-condition.md) when performing an action while under its effect. The [Difficulty Class](../dice-rolls.md) (DC) for this kind of check begins at 15, then becomes 17, then increases by 1 for each subsequent check.

- Outside of [Honour](../difficulty.md) mode, the DC scales *linearly*: DC=15+(number of previous successful Stealth checks)
- In Honour mode, the DC scales *quadratically*: DC=15+(number of previous successful Stealth checks)2

Actions with the [Invisible](../../spells/technical/invisible-spell-flag.md) flag can be performed without this Stealth check. They also do not increase the Stealth check DC of subsequent actions.

## Ways to boost or penalize

| Name | Bonus or<br> Penalty | Notes |
|---|---|---|
| [Assassin's Shortsword](../../equipment/weapons/assassins-shortsword.md) | Advantage |  |
| [Dark Justiciar Half-Plate (Rare)](../../equipment/armour/dark-justiciar-half-plate-rare.md) | Advantage | (while obscured)[1] |
| [Dark Justiciar Half-Plate (Very Rare)](../../equipment/armour/dark-justiciar-half-plate-very-rare.md) | Advantage | (while obscured)[1] |
| [Drow Studded Leather Armour](../../equipment/armour/drow-studded-leather-armour.md) | +1 |  |
| [Elegant Studded Leather](../../equipment/armour/elegant-studded-leather.md) | Advantage |  |
| [Elixir of Halfling Luck](../../items/consumables/elixir-of-halfling-luck.md) | Advantage | All ability checks |
| [Elixir of Human Versatility](../../items/consumables/elixir-of-human-versatility.md) | Proficiency | All skills |
| [Gloomstrand Shield](../../equipment/shields/gloomstrand-shield.md) | +1 |  |
| [Hedge Wanderer Armour](../../equipment/armour/hedge-wanderer-armour.md) | +1 | All Dexterity ability checks |
| [Hide Armour +1](../../equipment/armour/hide-armour-plus-1.md) | +1 | All Dexterity ability checks |
| [Hide Armour +2](../../equipment/armour/hide-armour-plus-2.md) | +1 | All Dexterity ability checks |
| [Leather Armour +1](../../equipment/armour/leather-armour-plus-1.md) | +1 | All Dexterity ability checks |
| [Leather Armour +2](../../equipment/armour/leather-armour-plus-2.md) | +2 | +1 to other Dexterity ability checks |
| [Penumbral Armour](../../equipment/armour/penumbral-armour.md) | +3 | (while obscured) |
| [Resonance Stone](../../items/other/resonance-stone.md) | Advantage | All physical ability checks |
| [Ring of Shadows](../../equipment/rings/ring-of-shadows.md) | +10 | (via [Pass Without Trace](../../spells/level-2/pass-without-trace.md)) |
| [Scarlet Leather Armour](../../equipment/armour/scarlet-leather-armour.md) | +1 |  |
| [Shadeclinger Armour](../../equipment/armour/shadeclinger-armour.md) | +1 |  |
| [Shapeshifter's Boon Ring](../../equipment/rings/shapeshifters-boon-ring.md) | +1d4 | All ability checks while shapeshifted/disguised |
| [Smuggler's Ring](../../equipment/rings/smugglers-ring.md) | +2 |  |
| [Spidersilk Armour](../../equipment/armour/spidersilk-armour.md) | +1 |  |
| [The Graceful Cloth](../../equipment/armour/the-graceful-cloth.md) | Advantage | All Dexterity ability checks, +2 Dexterity |
| [Viconia's Priestess Robe](../../equipment/armour/viconias-priestess-robe.md) | Advantage | (while obscured)[1] |

1. ↑ 1.0 1.1 1.2 These items are described in-game as providing [Advantage](../advantage.md) on stealth checks while the wearer is [Obscured](../obscurity.md), but are currently bugged; they always apply their bonus without any obscurity level checks, even if in a [Clear Area](../../conditions/clear-area.md)

#### Disadvantage on Skill Checks

With the exception of the following items, all [Heavy Armour](../../equipment/armour/armour.md) and all variations of [Scale Mail](../../equipment/armour/scale-mail.md) and [Half Plate Armour](../../equipment/armour/half-plate-armour.md) provide [Disadvantage](../advantage.md) on Stealth checks.

- [Armour of Agility](../../equipment/armour/armour-of-agility.md)
- [Helldusk Armour](../../equipment/armour/helldusk-armour.md)
- [Protective Plate](../../equipment/armour/protective-plate.md)
- [Unwanted Masterwork Scalemail](../../equipment/armour/unwanted-masterwork-scalemail.md)
- [Yuan-Ti Scale Mail](../../equipment/armour/yuan-ti-scale-mail.md)
- [Sharpened Snare Cuirass](../../equipment/armour/sharpened-snare-cuirass.md)

| Name | Bonus or<br> Penalty | Notes |
|---|---|---|
| [Ascendant Bite](../../features/actions/ascendant-bite.md) | -1 (target)<br>+1 (user) | All ability checks |
| [Aspect of the Wolf](../../features/actions/aspect-of-the-wolf.md) | +DEX mod | Dexterity modifier of the user |
| [Astral Knowledge: Dexterity](../../features/actions/astral-knowledge-dexterity.md) | Proficiency | All Dexterity skills |
| [Bardic Inspiration](../../features/actions/bardic-inspiration-class-action.md)<br> [Combat Inspiration](../../features/actions/combat-inspiration.md) | +1d6<br>+1d8<br>+1d10 | Next ability check |
| [Bend Luck: Ability Check Bonus](../../features/actions/bend-luck-ability-check-bonus.md) | +1d4 | All ability checks |
| [Bend Luck: Ability Check Penalty](../../features/actions/bend-luck-ability-check-penalty.md) | -1d4 | All ability checks |
| [Bestow Curse: Dexterity Disadvantage](../../spells/level-3/bestow-curse-dexterity-disadvantage.md) | Disadvantage | All Dexterity ability checks |
| [Blessing of the Trickster](../../features/actions/blessing-of-the-trickster.md) | Advantage |  |
| [Bolstering Magic: Boon](../../features/actions/bolstering-magic-boon.md) | +1d4 | All ability checks |
| [Cat's Grace](../../spells/level-2/cats-grace.md) | Advantage | All Dexterity ability checks |
| [Contagion: Seizure](../../spells/level-5/contagion-seizure.md) | Disadvantage | All Dexterity ability checks |
| [Cosmic Omen: Ability Check](../../spells/level-0/cosmic-omen-ability-check.md) | +1d6 | All ability checks |
| [Cutting Words](../../features/passive/cutting-words.md) | -1d6 | All ability checks |
| [Guidance](../../spells/level-0/guidance.md) | +1d4 | All ability checks |
| [Hex (Dexterity)](../../spells/level-1/hex-dexterity.md) | Disadvantage | All Dexterity ability checks |
| [Hide in Plain Sight](../../features/actions/hide-in-plain-sight.md) | +10 |  |
| [Improved Bardic Inspiration](../../features/actions/improved-bardic-inspiration-class-action.md) | +1d12 | Next ability check |
| [Knowledge of the Ages: Dexterity](../../features/actions/knowledge-of-the-ages-dexterity.md) | Proficiency | All Dexterity skills |
| [Pass Without Trace](../../spells/level-2/pass-without-trace.md) | +10 |  |
| [Vampire Bite](../../features/actions/vampire-bite.md) | -1 (target)<br>+1 (user) | All ability checks |

| Name | Bonus or<br> Penalty | Notes |
|---|---|---|
| [Aura of Possibility](../../conditions/aura-of-possibility-condition.md) | +10 | All ability checks |
| [Bliss Spores](../../conditions/bliss-spores.md) | +1d6 | All ability checks |
| [Blood-draw Sickness](../../conditions/blood-draw-sickness.md) | -1 | All ability checks |
| [Dark One's Own Luck](../../features/passive/dark-ones-own-luck.md) | +1d10 | All ability checks once per short rest |
| [Drunk](../../conditions/drunk.md) | Disadvantage | All Dexterity ability checks |
| [Jack of All Trades](../../features/passive/jack-of-all-trades.md) | Proficiency bonus/2 | All skills not proficient in |
| [Off Balance](../../conditions/off-balance.md) | Disadvantage | All Dexterity ability checks |
| [Remarkable Athlete: Proficiency](../../features/passive/remarkable-athlete-proficiency.md) | Proficiency bonus/2 | All Strength/Dexterity/Constitution skills not proficient in |
| [Shocked](../../conditions/shocked.md) | Disadvantage | All Dexterity ability checks |
| [Slightly Drunk](../../conditions/slightly-drunk.md) | Disadvantage | All Dexterity ability checks |

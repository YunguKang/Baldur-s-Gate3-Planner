---
id: surprised
title_en: Surprised
section: conditions
source_url: https://bg3.wiki/wiki/Surprised
source_revision: 445480
source_lastmod: '2026-11-28T13:54:32Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Has stack ID
- No status groups
- Has tick type
- No stack type
- No stack priority
- Has status properties
- Gameplay mechanics
- Conditions
uids:
- SURPRISED
- SURPRISED
---

# Surprised

**Surprised**

- Cannot take [Actions](../core-rules/resources.md) or [Reactions](../core-rules/resources.md).

## Technical details

UID

`SURPRISED`

[Stack ID](https://bg3.wiki/wiki/Stack_ID): `SURPRISED`

[Loses duration](../core-rules/conditions.md): end of round

[More properties](https://bg3.wiki/wiki/Status_properties): [OverheadOnTurn](https://bg3.wiki/wiki/Status_properties/OverheadOnTurn)

## Sources of Surprised

Surprised is a special [condition](../core-rules/conditions.md) that can affect [creatures](https://bg3.wiki/wiki/List_of_Creature_Types) during the first round of combat.

## Overview

When one side of a combat encounter is unaware of the other side, they may be *surprised*. A *surprised* creature cannot take any [Actions](../core-rules/resources.md) or [Reactions](https://bg3.wiki/wiki/Reaction) for one combat round. Creatures with the [Alert](https://bg3.wiki/wiki/Alert) feature, the [Feral Instinct](https://bg3.wiki/wiki/Feral_Instinct) feature, or specific items (such as the [Elixir of Vigilance](https://bg3.wiki/wiki/Elixir_of_Vigilance)) cannot be *surprised*.

Certain combat encounters, especially ones that occur after an in-game cutscene, are set to always surprise the party. These can usually be countered by utilizing the aforementioned features or else conditions such as [Invisible](https://bg3.wiki/wiki/Invisible) or hiding in heavily obscured areas with spells such as [Darkness](../spells/level-2/darkness.md) before triggering them.

## How to surprise enemies

The key to surprising enemies is line of sight: they must have a clear line of sight to the character surprising them. If they do not, then they begin searching for that character and are *not* surprised once they find them and begin combat.

This can make it challenging and counter-intuitive to successfully surprise a group of enemies. Precautions such as the following may aid in the process:

1. Use [Hide](../features/actions/hide.md) to put the *entire* party into stealth, including pets.
2. Ungroup the party, including pets, then select one party member as the ambusher and move them into position to trigger the surprise.
3. Keep the other party members and pets some distance away while the ambusher approaches the enemy from outside their vision cones. If they cross a vision cone in a [Clear Area](https://bg3.wiki/wiki/Clear_Area) then they are instantly spotted, but if they are [Lightly Obscured](https://bg3.wiki/wiki/Lightly_Obscured) or [Heavily Obscured](https://bg3.wiki/wiki/Heavily_Obscured) then they must succeed a [Stealth](../core-rules/skills/stealth.md) roll against the enemy's [Perception](../core-rules/skills/perception.md) check. On a successful roll the enemies do not notice the character, but on a failed roll they initiate combat without being surprised.
4. The ambusher *must* initiate combat from within line of sight of the enemy. If they do, then the enemy should be surprised. However, if they are out of line of sight then the enemies begin searching for the party member and are *not* surprised once they find them and begin combat.
5. The way combat is started matters. Here are some key points (but the testing has not been exhaustive):
  1. Melee attacks always work.
  2. Ranged attacks done on melee range always work.
  3. Spell attack rules are either bugged or complicated. Spell attacks work nearly always for melee range and a bit less often for non-melee range. The following examples demonstrate the discrepancies:
    1. [Eldritch Blast](../spells/level-0/eldritch-blast.md) (attack roll) works both for melee and non-melee range.
    2. [Fireball](../spells/level-3/fireball.md) (Dexterity save) works for melee but not for non-melee range.
    3. [Fear](https://bg3.wiki/wiki/Fear) (Wisdom save) works both for melee and non-melee range.
    4. [Magic Missile](../spells/level-1/magic-missile.md) (no attack roll) works neither for melee nor for non-melee range.
    5. [Witch Bolt](https://bg3.wiki/wiki/Witch_Bolt) (attack roll) works for melee but not for non-melee range.
  4. If the attack type (melee, ranged, spell) works, it does not matter whether it hits or misses.
  5. [Grenades](../items/consumables/grenades.md) do not work, even if you hit the enemy directly.
  6. For [Ambushing](https://bg3.wiki/wiki/Ambushing) enemies, every type of attack, even grenades, work, as long as enemies have not spotted the party. This is true even if having failed the [Perception](../core-rules/skills/perception.md) check and attack the currently empty location where the enemy will turn out to be.
6. Once the enemy is surprised, the rest of the party can be moved into position to join the fight. They are drawn into the fight once they either enter an enemy's vision cone or attack them.

If a character's Stealth is high enough then enemies sometimes fail to notice them even as their allies are being attacked and killed from a distance. This can even work with Area of Effect spells such as [Fireball](../spells/level-3/fireball.md) as long as the party member casting it remains hidden. The enemies run around in a desperate search for the party member but cannot find them. This can be accomplished with a high [Dexterity](../core-rules/abilities/dexterity.md) score, [Proficiency](../core-rules/proficiency.md) and [Expertise](https://bg3.wiki/wiki/Expertise) in stealth, [Advantage](../core-rules/advantage.md) in dexterity or stealth checks, and certain spells and abilities such as [Pass Without Trace](https://bg3.wiki/wiki/Pass_Without_Trace).

### Triggering Surprised from Invisibility

The most reliable way to surprise an enemy is to become Invisible and attack them. This invisibility can come from any source (e.g., [Potion of Invisibility](https://bg3.wiki/wiki/Potion_of_Invisibility), [Invisibility](https://bg3.wiki/wiki/Invisibility_(spell)), [Greater Invisibility](https://bg3.wiki/wiki/Greater_Invisibility), or [Shadow of Menzoberranzan](https://bg3.wiki/wiki/Shadow_of_Menzoberranzan)). The [Quasit](https://bg3.wiki/wiki/Quasit) and [Imp](https://bg3.wiki/wiki/Imp) pets also work, as does [Wild Shape: Panther](https://bg3.wiki/wiki/Wild_Shape:_Panther).

## List of encounters with surprised participants

### Act 1

- Sneaking into the [Overgrown Ruins Refectory](https://bg3.wiki/wiki/Overgrown_Ruins#Refectory) leaves [Andorn](https://bg3.wiki/wiki/Andorn) surprised.
- Approaching [Nadira](https://bg3.wiki/wiki/Nadira) surprises the [Bugbear Assassin](https://bg3.wiki/wiki/Bugbear_Assassin) trying to ambush her.
- Interacting with certain caskets in the cave inside the [Apothecary's Cellar](https://bg3.wiki/wiki/Apothecary's_Cellar) causes an [Agile Guardian](https://bg3.wiki/wiki/Agile_Guardian) to burst out and surprise the party.
- Attacking the bloated [hyenas](https://bg3.wiki/wiki/Hyena) along the [Risen Road](https://bg3.wiki/wiki/Risen_Road) leaves them surprised.
- In the [Underdark](https://bg3.wiki/wiki/Underdark), approaching the [Petrified Battlefield](https://bg3.wiki/wiki/Underdark#Petrified_Battlefield) initiates combat with a [Spectator](https://bg3.wiki/wiki/Spectator), triggering a cutscene which leaves the party members surprised.
- Approaching the [Underdark Beach](https://bg3.wiki/wiki/Underdark#Beach) triggers a conversation with a Duergar. If attacked immediately, all the Duergar at the beach are left surprised. If [Gekh Coal](https://bg3.wiki/wiki/Gekh_Coal) is called and he turns hostile, the party members are surprised instead.
- In [Grymforge](https://bg3.wiki/wiki/Grymforge), attacking the three [Mimics](https://bg3.wiki/wiki/Mimic) always surprises the party members when interacting with them in their disguised form. Attacking them from range starts the battle without being surprised.
- [Magma Mephits](https://bg3.wiki/wiki/Magma_Mephit) surprise the party members if they approach the mithral vein closest to the [Adamantine Forge](https://bg3.wiki/wiki/Adamantine_Forge_(location)).

### Act 2

- In the [Shadow-Cursed Lands](https://bg3.wiki/wiki/Shadow-Cursed_Lands), three separate encounters with [Blights](https://bg3.wiki/wiki/Blight_(race)) can surprise the party members if they get too close to them.
- In [Moonrise Towers](https://bg3.wiki/wiki/Moonrise_Towers), attacking the [Mimic](https://bg3.wiki/wiki/Mimic) always surprise the party members when interacting with them in their disguised form. Attacking them from range starts the battle without being surprised.
- The [meazels](https://bg3.wiki/wiki/Meazel) encountered in the [Ruined Battlefield](https://bg3.wiki/wiki/Ruined_Battlefield) at X: -43 Y: 7 surprise the party if a DC 18 Perception check is not passed.

### Act 3

- At the end of "[Dribbles](https://bg3.wiki/wiki/Dribbles)'" performance at the [Circus of the Last Days](https://bg3.wiki/wiki/Circus_of_the_Last_Days), the party members are left surprised unless the ambush is noticed through passive [Perception](../core-rules/skills/perception.md) checks, in which case the ambushers are surprised instead.
- In [Entharl's basement](https://bg3.wiki/wiki/Danthelon's_Dancing_Axe), for [The High Harper](https://bg3.wiki/wiki/The_High_Harper) quest, a group of [doppelgangers](https://bg3.wiki/wiki/Doppelganger) posing as Harpers can be spoken to. A combination of dialogue checks and choices can lead to either the party members or the ambushers being surprised.

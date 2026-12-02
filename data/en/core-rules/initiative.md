---
id: initiative
title_en: Initiative
section: core-rules
source_url: https://bg3.wiki/wiki/Initiative
source_revision: 438198
source_lastmod: '2026-11-16T22:35:39Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Gameplay mechanics
---

# Initiative

**Initiative** determines the order of turns during combat.

## Rolling Initiative

When combat begins, every participating combatant rolls D4 + [Dexterity Modifier](abilities/dexterity.md) to determine their position in the initiative order. Participants act in order from highest to lowest Initiative. If two participants roll the same Initiative result, the one with a higher [Dexterity](abilities/dexterity.md) Score goes first, though characters controlled by the same player with the same Initiative effectively act simultaneously: they can use their collective actions, movement and other turn-based resources in any order they choose.

### Joining combat late

Joining combat after it has already started changes the way participants are inserted into the initiative order, and determines if the participant must wait for the current round to end before taking their turn.

#### Joining during the first round of combat

Joining during the first round of combat guarantees that the joining character can take their full turn. Their portrait is not greyed out.

Participants who join during the first round of combat can only be slotted into the initiative order of participants who have yet to take their turn. Any participant who has taken their turn (including passing in the case of a surprise round) is always ahead in initiative order, regardless of the initiative roll of the late joining participant.

Example: A party member attacks a group of four enemies, and rolls middle of the pack for initiative order. The first two enemies take their turn. Then, the rest of the party members join combat. They roll initiative but are, at most, slotted in near their teammate. They cannot be placed ahead of enemies that already took their turn, no matter how high the initiative roll.

#### Joining after the first round of combat

Joining after the first round of combat causes joining participants to automatically skip their turn. The character portraits of any characters who join are greyed out with an hourglass on it, as if they had ended their turn.

Participants who join after the first round of combat can be placed anywhere in the initiative order, including the first slot.

## Initiative bonuses

Many class features, [feats](../feats/feats.md), magic items and consumables can improve a character’s initiative by granting additional bonuses to the roll. Many of these are also used by [NPCs](non-player-characters.md). Unlike in tabletop rules, it is *not* considered a Dexterity check, and so initiative is not affected by features or effects like [Jack of All Trades](../features/passive/jack-of-all-trades.md) or [Enhance Ability: Cat's Grace (condition)](../conditions/cats-grace-condition.md).

| Source | Value | Type | Subtype | Other |
|---|---|---|---|---|
| [Alert](../features/passive/alert.md) | +5 | Feat | - | Cannot be Surprised |
| [Elixir of Vigilance](../items/consumables/elixir-of-vigilance.md) | +5 | Consumable | Elixir | Cannot be Surprised |
| [Feral Instinct](../features/passive/feral-instinct.md) | +3 | Feature | - | Cannot be Surprised |
| [Dread Ambusher](../features/passive/dread-ambusher.md) | +3 | Feature | - |  |
| [Hellrider Longbow](../equipment/weapons/hellrider-longbow.md) | +3 | Weapon | Longbow |  |
| [Sentinel Shield](../equipment/shields/sentinel-shield.md) | +3 | Shield | - |  |
| [Rakish Audacity](../features/passive/rakish-audacity.md) | +2-4 | Feature | - |  |
| [Assassin of Bhaal Cowl](../equipment/headwear/assassin-of-bhaal-cowl.md) | +2 | Headwear | - |  |
| [Mask of Soul Perception](../equipment/headwear/mask-of-soul-perception.md) | +2 | Headwear | - |  |
| [Soulbreaker Greatsword](../equipment/weapons/soulbreaker-greatsword.md) | +2 | Weapon | Greatsword |  |
| [Bhaalist Armour](../equipment/armour/bhaalist-armour.md) | +2 | Armour | Light Armour |  |
| [Elegant Studded Leather](../equipment/armour/elegant-studded-leather.md) | +2 | Armour | Light Armour |  |
| [Elven Chain](../equipment/armour/elven-chain.md) | +2 | Armour | Medium Armour |  |
| [Flame Enamelled Armour](../equipment/armour/flame-enamelled-armour.md) | +2 | Armour | Medium Armour |  |
| [Ambusher](../equipment/weapons/ambusher.md) | +1 | Weapon | Shortsword |  |
| [Bow of Awareness](../equipment/weapons/bow-of-awareness.md) | +1 | Weapon | Shortbow |  |
| [Fistbreaker Helm](../equipment/headwear/fistbreaker-helm.md) | +1 | Headwear | - |  |
| [Halberd of Vigilance](../equipment/weapons/halberd-of-vigilance.md) | +1 | Weapon | Halberd |  |
| [Stalker Gloves](../equipment/handwear/stalker-gloves.md) | +1 | Handwear | - |  |
| [Studded Leather Armour +2](../equipment/armour/studded-leather-armour-plus-2.md) | +1 | Armour | Light Armour |  |
| [Hide Armour +2](../equipment/armour/hide-armour-plus-2.md) | +1 | Armour | Medium Armour |  |
| [Scale Mail +2](../equipment/armour/scale-mail-plus-2.md) | +1 | Armour | Medium Armour |  |
| [Yuan-Ti Scale Mail](../equipment/armour/yuan-ti-scale-mail.md) | +1 | Armour | Medium Armour |  |

[Rakish Audacity](../features/passive/rakish-audacity.md) bonus increases to +3 and +4 at rogue levels 5 and 10, respectively.

[Surprised](../conditions/surprised.md) is a special [condition](conditions.md) that can affect [creatures](../lists/list-of-creature-types.md) during the first round of combat.

## Overview

When one side of a combat encounter is unaware of the other side, they may be *surprised*. A *surprised* creature cannot take any [Actions](resources.md) or [Reactions](resources.md) for one combat round. Creatures with the [Alert](../features/passive/alert.md) feature, the [Feral Instinct](../features/passive/feral-instinct.md) feature, or specific items (such as the [Elixir of Vigilance](../items/consumables/elixir-of-vigilance.md)) cannot be *surprised*.

Certain combat encounters, especially ones that occur after an in-game cutscene, are set to always surprise the party. These can usually be countered by utilizing the aforementioned features or else conditions such as [Invisible](../conditions/invisible.md) or hiding in heavily obscured areas with spells such as [Darkness](../spells/level-2/darkness.md) before triggering them.

## How to surprise enemies

The key to surprising enemies is line of sight: they must have a clear line of sight to the character surprising them. If they do not, then they begin searching for that character and are *not* surprised once they find them and begin combat.

This can make it challenging and counter-intuitive to successfully surprise a group of enemies. Precautions such as the following may aid in the process:

1. Use [Hide](../features/actions/hide.md) to put the *entire* party into stealth, including pets.
2. Ungroup the party, including pets, then select one party member as the ambusher and move them into position to trigger the surprise.
3. Keep the other party members and pets some distance away while the ambusher approaches the enemy from outside their vision cones. If they cross a vision cone in a [Clear Area](../conditions/clear-area.md) then they are instantly spotted, but if they are [Lightly Obscured](../conditions/lightly-obscured.md) or [Heavily Obscured](../conditions/heavily-obscured.md) then they must succeed a [Stealth](skills/stealth.md) roll against the enemy's [Perception](skills/perception.md) check. On a successful roll the enemies do not notice the character, but on a failed roll they initiate combat without being surprised.
4. The ambusher *must* initiate combat from within line of sight of the enemy. If they do, then the enemy should be surprised. However, if they are out of line of sight then the enemies begin searching for the party member and are *not* surprised once they find them and begin combat.
5. The way combat is started matters. Here are some key points (but the testing has not been exhaustive):
  1. Melee attacks always work.
  2. Ranged attacks done on melee range always work.
  3. Spell attack rules are either bugged or complicated. Spell attacks work nearly always for melee range and a bit less often for non-melee range. The following examples demonstrate the discrepancies:
    1. [Eldritch Blast](../spells/level-0/eldritch-blast.md) (attack roll) works both for melee and non-melee range.
    2. [Fireball](../spells/level-3/fireball.md) (Dexterity save) works for melee but not for non-melee range.
    3. [Fear](../spells/level-3/fear.md) (Wisdom save) works both for melee and non-melee range.
    4. [Magic Missile](../spells/level-1/magic-missile.md) (no attack roll) works neither for melee nor for non-melee range.
    5. [Witch Bolt](../spells/level-1/witch-bolt.md) (attack roll) works for melee but not for non-melee range.
  4. If the attack type (melee, ranged, spell) works, it does not matter whether it hits or misses.
  5. [Grenades](../items/consumables/grenades.md) do not work, even if you hit the enemy directly.
  6. For [Ambushing](../conditions/ambushing.md) enemies, every type of attack, even grenades, work, as long as enemies have not spotted the party. This is true even if having failed the [Perception](skills/perception.md) check and attack the currently empty location where the enemy will turn out to be.
6. Once the enemy is surprised, the rest of the party can be moved into position to join the fight. They are drawn into the fight once they either enter an enemy's vision cone or attack them.

If a character's Stealth is high enough then enemies sometimes fail to notice them even as their allies are being attacked and killed from a distance. This can even work with Area of Effect spells such as [Fireball](../spells/level-3/fireball.md) as long as the party member casting it remains hidden. The enemies run around in a desperate search for the party member but cannot find them. This can be accomplished with a high [Dexterity](abilities/dexterity.md) score, [Proficiency](proficiency.md) and [Expertise](proficiency.md) in stealth, [Advantage](advantage.md) in dexterity or stealth checks, and certain spells and abilities such as [Pass Without Trace](../spells/level-2/pass-without-trace.md).

### Triggering Surprised from Invisibility

The most reliable way to surprise an enemy is to become Invisible and attack them. This invisibility can come from any source (e.g., [Potion of Invisibility](../items/consumables/potion-of-invisibility.md), [Invisibility](../spells/level-2/invisibility-spell.md), [Greater Invisibility](../spells/level-4/greater-invisibility.md), or [Shadow of Menzoberranzan](../equipment/headwear/shadow-of-menzoberranzan.md)). The [Quasit](../creatures/quasit.md) and [Imp](../races/imp.md) pets also work, as does [Wild Shape: Panther](../features/actions/wild-shape-panther.md).

## List of encounters with surprised participants

### Act 1

- Sneaking into the [Overgrown Ruins Refectory](../locations/overgrown-ruins.md) leaves [Andorn](../creatures/andorn.md) surprised.
- Approaching [Nadira](../creatures/nadira.md) surprises the [Bugbear Assassin](../creatures/bugbear-assassin.md) trying to ambush her.
- Interacting with certain caskets in the cave inside the [Apothecary's Cellar](../locations/apothecarys-cellar.md) causes an [Agile Guardian](../creatures/agile-guardian.md) to burst out and surprise the party.
- Attacking the bloated [hyenas](../races/hyena.md) along the [Risen Road](../locations/the-risen-road.md) leaves them surprised.
- In the [Underdark](../locations/underdark.md), approaching the [Petrified Battlefield](../locations/underdark.md) initiates combat with a [Spectator](../creatures/spectator.md), triggering a cutscene which leaves the party members surprised.
- Approaching the [Underdark Beach](../locations/underdark.md) triggers a conversation with a Duergar. If attacked immediately, all the Duergar at the beach are left surprised. If [Gekh Coal](../creatures/gekh-coal.md) is called and he turns hostile, the party members are surprised instead.
- In [Grymforge](../locations/grymforge.md), attacking the three [Mimics](../creatures/mimic.md) always surprises the party members when interacting with them in their disguised form. Attacking them from range starts the battle without being surprised.
- [Magma Mephits](../creatures/magma-mephit.md) surprise the party members if they approach the mithral vein closest to the [Adamantine Forge](../locations/adamantine-forge-location.md).

### Act 2

- In the [Shadow-Cursed Lands](../locations/shadow-cursed-lands.md), three separate encounters with [Blights](../creatures/blight-race.md) can surprise the party members if they get too close to them.
- In [Moonrise Towers](../locations/moonrise-towers.md), attacking the [Mimic](../creatures/mimic.md) always surprise the party members when interacting with them in their disguised form. Attacking them from range starts the battle without being surprised.
- The [meazels](../races/meazel.md) encountered in the [Ruined Battlefield](../locations/ruined-battlefield.md) at X: -43 Y: 7 surprise the party if a DC 18 Perception check is not passed.

### Act 3

- At the end of "[Dribbles](../creatures/dribbles.md)'" performance at the [Circus of the Last Days](../locations/circus-of-the-last-days.md), the party members are left surprised unless the ambush is noticed through passive [Perception](skills/perception.md) checks, in which case the ambushers are surprised instead.
- In [Entharl's basement](../locations/danthelons-dancing-axe.md), for [The High Harper](../quests/the-high-harper.md) quest, a group of [doppelgangers](../races/doppelganger.md) posing as Harpers can be spoken to. A combination of dialogue checks and choices can lead to either the party members or the ambushers being surprised.

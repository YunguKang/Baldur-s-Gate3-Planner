---
id: accursed-spectre-reaction
title_en: Accursed Spectre (reaction)
section: features/actions
source_url: https://bg3.wiki/wiki/Accursed_Spectre_(reaction)
source_revision: 448455
source_lastmod: '2026-11-24T05:42:48Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Reactions
- Patch 8 content
uids:
- Interrupt_AccursedSpecter
properties:
  Cost: Reaction
---

# Accursed Spectre (reaction)

> See also: [Accursed Spectre (passive feature)](https://bg3.wiki/wiki/Accursed_Spectre_(passive_feature))

**Accursed Spectre** is a reaction granted to [The Hexblade](https://bg3.wiki/wiki/The_Hexblade) warlocks that allows them to raise a spectre from a fallen enemy cursed by [Hexblade's Curse](https://bg3.wiki/wiki/Hexblade%27s_Curse_(condition)).

## Description

Raise an Accursed Spectre from the soul of a fallen [cursed](https://bg3.wiki/wiki/Hexblade%27s_Curse_(condition)) target to fight by your side. The size of the fallen creature will determine whether you raise a [Feeble Spectre](https://bg3.wiki/wiki/Feeble_Spectre), [Mundane Spectre](https://bg3.wiki/wiki/Mundane_Spectre), or [Primordial Spectre](https://bg3.wiki/wiki/Primordial_Spectre).

Doesn't work with [constructs](https://bg3.wiki/wiki/Constructs), [elementals](https://bg3.wiki/wiki/Elemental), [oozes](https://bg3.wiki/wiki/Ooze), [plants](https://bg3.wiki/wiki/Plant), or [undead](https://bg3.wiki/wiki/Undead).

## Properties

- **Cost**: [Reaction](https://bg3.wiki/wiki/Resources#Reaction)

## Technical details

UID

`Interrupt_AccursedSpecter`

Interrupt Contexts

`OnCastHit`

Enable Contexts

`OnStatusApplied`

## Creature: Feeble Spectre

| [STR](https://bg3.wiki/wiki/Strength) **11** | [DEX](https://bg3.wiki/wiki/Dexterity) **14** (+2) | [CON](https://bg3.wiki/wiki/Constitution) **11** | [INT](https://bg3.wiki/wiki/Intelligence) **10** | [WIS](https://bg3.wiki/wiki/Wisdom) **10** | [CHA](https://bg3.wiki/wiki/Charisma) **11** |
|---|---|---|---|---|---|
| Duration | Duration | Duration | 10 turns turns | 10 turns turns | 10 turns turns |
| Hit Points | Hit Points | Hit Points | 17 | 17 | 17 |
| Armour Class | Armour Class | Armour Class | 12 | 12 | 12 |
| Size | Size | Size | Tiny | Tiny | Tiny |

Summoned when used on a [Tiny](https://bg3.wiki/wiki/Tiny) or [Small](https://bg3.wiki/wiki/Small) size corpse.

- **[Pluck Soul](https://bg3.wiki/wiki/Pluck_Soul) (Action)**: Pull your warlock's enemy towards you up to 5 m (17 ft).

- **[Right Behind You](https://bg3.wiki/wiki/Right_Behind_You) (Reaction)**: Materialise next to your summoner's victim.

## Creature: Mundane Spectre

| [STR](https://bg3.wiki/wiki/Strength) **13** (+1) | [DEX](https://bg3.wiki/wiki/Dexterity) **14** (+2) | [CON](https://bg3.wiki/wiki/Constitution) **11** | [INT](https://bg3.wiki/wiki/Intelligence) **10** | [WIS](https://bg3.wiki/wiki/Wisdom) **10** | [CHA](https://bg3.wiki/wiki/Charisma) **11** |
|---|---|---|---|---|---|
| Duration | Duration | Duration | 10 turns turns | 10 turns turns | 10 turns turns |
| Hit Points | Hit Points | Hit Points | 31 | 31 | 31 |
| Armour Class | Armour Class | Armour Class | 14 | 14 | 14 |
| Size | Size | Size | Tiny | Tiny | Tiny |

Summoned when used on a [Medium](https://bg3.wiki/wiki/Medium) size corpse.

- **[Devour Soul](https://bg3.wiki/wiki/Devour_Soul) (Action)**: Consume the soul of your warlock's enemy while healing the warlock for half the damage.

- **[Pluck Soul](https://bg3.wiki/wiki/Pluck_Soul) (Action)**: Pull your warlock's enemy towards you up to 5 m (17 ft).

- **[Right Behind You](https://bg3.wiki/wiki/Right_Behind_You) (Reaction)**: Materialise next to your summoner's victim.

## Creature: Primordial Spectre

| [STR](https://bg3.wiki/wiki/Strength) **16** (+3) | [DEX](https://bg3.wiki/wiki/Dexterity) **14** (+2) | [CON](https://bg3.wiki/wiki/Constitution) **11** | [INT](https://bg3.wiki/wiki/Intelligence) **10** | [WIS](https://bg3.wiki/wiki/Wisdom) **10** | [CHA](https://bg3.wiki/wiki/Charisma) **11** |
|---|---|---|---|---|---|
| Duration | Duration | Duration | 10 turns turns | 10 turns turns | 10 turns turns |
| Hit Points | Hit Points | Hit Points | 48 | 48 | 48 |
| Armour Class | Armour Class | Armour Class | 12 | 12 | 12 |
| Size | Size | Size | Tiny | Tiny | Tiny |

Summoned when used on a [Large](https://bg3.wiki/wiki/Large), [Huge](https://bg3.wiki/wiki/Huge), or [Gargantuan](https://bg3.wiki/wiki/Gargantuan) size corpse.

- **[Devour Soul](https://bg3.wiki/wiki/Devour_Soul) (Action)**: Consume the soul of your warlock's enemy while healing the warlock for half the damage.

- **[Seize Soul](https://bg3.wiki/wiki/Seize_Soul) (Action)**: Pull your warlock's enemy towards you up to 10 m / 33 ft.

- **[Reap Soul](https://bg3.wiki/wiki/Reap_Soul) (Action)**: Unsheathe a set of hexed sickles and rip your warlock's enemy to shreds.

- **[Right Behind You](https://bg3.wiki/wiki/Right_Behind_You) (Reaction)**: Materialise next to your summoner's victim.

## How to learn

Granted by features:

- [Accursed Spectre](https://bg3.wiki/wiki/Accursed_Spectre_(passive_feature))

## Notes

- It is not stated anywhere, but spectres get [temporary hit points](https://bg3.wiki/wiki/Temporary_Hit_Points) equal to half the summoners level and deal bonus damage equal to the summoner's Charisma modifier.
- This feature cannot be used on summoned creatures, either allied or enemy.
- It also cannot be used on any creature with an effect like [Death Ward](https://bg3.wiki/wiki/Death_Ward_(condition)) which revives the creature after dropping to 0 hit points. This is true even after the condition is expended.
- Accursed Spectres are not traditional summons; they cannot be directly controlled by the player and they are immobile. However, they can teleport to creatures hit by the warlock's [Hexed Weapon](https://bg3.wiki/wiki/Hexed_Weapon) and take an immediately attack through their [Right Behind You](https://bg3.wiki/wiki/Right_Behind_You) reaction. This allows for a degree of indirect control over the spectre.
- Multiple spectres can be summoned simultaneously. Unlike most other summoning abilities, conjuring a new spectre does not unsummon the existing one.
- Spectres are immune to the [Madness](https://bg3.wiki/wiki/Madness) effect from the [Abyss Beckoners](https://bg3.wiki/wiki/Abyss_Beckoners) gloves.

## Bugs

- The description does not state it, but this cannot be used on [undead](https://bg3.wiki/wiki/Undead).
- Creatures killed by [Cull the Weak](https://bg3.wiki/wiki/Cull_the_Weak) will not trigger this reaction.
- The `CharacterStats` for this summoned creature does not correctly have the proper `DifficultyStatuses` set, and as a result the creature loses 30% HP from the [Explorer difficulty](https://bg3.wiki/wiki/Difficulty#Explorer_mode) modifier as if it were a hostile NPC.
- This reaction cannot be used while affected by [Starry Form](https://bg3.wiki/wiki/Starry_Form) or when [Disguised](https://bg3.wiki/wiki/Disguise_Self).

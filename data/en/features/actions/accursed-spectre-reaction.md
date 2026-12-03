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

> See also: [Accursed Spectre (passive feature)](../passive/accursed-spectre-passive-feature.md)

**Accursed Spectre** is a reaction granted to [The Hexblade](../../classes/subclasses/the-hexblade.md) warlocks that allows them to raise a spectre from a fallen enemy cursed by [Hexblade's Curse](../../conditions/hexblades-curse-condition.md).

## Description

Raise an Accursed Spectre from the soul of a fallen [cursed](../../conditions/hexblades-curse-condition.md) target to fight by your side. The size of the fallen creature will determine whether you raise a [Feeble Spectre](../../creatures/feeble-spectre.md), [Mundane Spectre](../../creatures/mundane-spectre.md), or [Primordial Spectre](../../creatures/primordial-spectre.md).

Doesn't work with [constructs](https://bg3.wiki/wiki/Constructs), [elementals](../../races/elemental.md), [oozes](../../creatures/ooze.md), [plants](../../races/plant.md), or [undead](../../races/undead.md).

## Properties

- **Cost**: [Reaction](../../core-rules/resources.md)

## Technical details

UID

`Interrupt_AccursedSpecter`

Interrupt Contexts

`OnCastHit`

Enable Contexts

`OnStatusApplied`

## Creature: Feeble Spectre

| [STR](../../core-rules/abilities/strength.md) **11** | [DEX](../../core-rules/abilities/dexterity.md) **14** (+2) | [CON](../../core-rules/abilities/constitution.md) **11** | [INT](../../core-rules/abilities/intelligence.md) **10** | [WIS](../../core-rules/abilities/wisdom.md) **10** | [CHA](../../core-rules/abilities/charisma.md) **11** |
|---|---|---|---|---|---|
| Duration | Duration | Duration | 10 turns turns | 10 turns turns | 10 turns turns |
| Hit Points | Hit Points | Hit Points | 17 | 17 | 17 |
| Armour Class | Armour Class | Armour Class | 12 | 12 | 12 |
| Size | Size | Size | Tiny | Tiny | Tiny |

Summoned when used on a [Tiny](https://bg3.wiki/wiki/Tiny) or [Small](../../core-rules/creature-size.md) size corpse.

- **[Pluck Soul](pluck-soul.md) (Action)**: Pull your warlock's enemy towards you up to 5 m (17 ft).

- **[Right Behind You](right-behind-you.md) (Reaction)**: Materialise next to your summoner's victim.

## Creature: Mundane Spectre

| [STR](../../core-rules/abilities/strength.md) **13** (+1) | [DEX](../../core-rules/abilities/dexterity.md) **14** (+2) | [CON](../../core-rules/abilities/constitution.md) **11** | [INT](../../core-rules/abilities/intelligence.md) **10** | [WIS](../../core-rules/abilities/wisdom.md) **10** | [CHA](../../core-rules/abilities/charisma.md) **11** |
|---|---|---|---|---|---|
| Duration | Duration | Duration | 10 turns turns | 10 turns turns | 10 turns turns |
| Hit Points | Hit Points | Hit Points | 31 | 31 | 31 |
| Armour Class | Armour Class | Armour Class | 14 | 14 | 14 |
| Size | Size | Size | Tiny | Tiny | Tiny |

Summoned when used on a [Medium](../../core-rules/creature-size.md) size corpse.

- **[Devour Soul](devour-soul.md) (Action)**: Consume the soul of your warlock's enemy while healing the warlock for half the damage.

- **[Pluck Soul](pluck-soul.md) (Action)**: Pull your warlock's enemy towards you up to 5 m (17 ft).

- **[Right Behind You](right-behind-you.md) (Reaction)**: Materialise next to your summoner's victim.

## Creature: Primordial Spectre

| [STR](../../core-rules/abilities/strength.md) **16** (+3) | [DEX](../../core-rules/abilities/dexterity.md) **14** (+2) | [CON](../../core-rules/abilities/constitution.md) **11** | [INT](../../core-rules/abilities/intelligence.md) **10** | [WIS](../../core-rules/abilities/wisdom.md) **10** | [CHA](../../core-rules/abilities/charisma.md) **11** |
|---|---|---|---|---|---|
| Duration | Duration | Duration | 10 turns turns | 10 turns turns | 10 turns turns |
| Hit Points | Hit Points | Hit Points | 48 | 48 | 48 |
| Armour Class | Armour Class | Armour Class | 12 | 12 | 12 |
| Size | Size | Size | Tiny | Tiny | Tiny |

Summoned when used on a [Large](https://bg3.wiki/wiki/Large), [Huge](https://bg3.wiki/wiki/Huge), or [Gargantuan](https://bg3.wiki/wiki/Gargantuan) size corpse.

- **[Devour Soul](devour-soul.md) (Action)**: Consume the soul of your warlock's enemy while healing the warlock for half the damage.

- **[Seize Soul](seize-soul.md) (Action)**: Pull your warlock's enemy towards you up to 10 m / 33 ft.

- **[Reap Soul](reap-soul.md) (Action)**: Unsheathe a set of hexed sickles and rip your warlock's enemy to shreds.

- **[Right Behind You](right-behind-you.md) (Reaction)**: Materialise next to your summoner's victim.

## How to learn

Granted by features:

- [Accursed Spectre](../passive/accursed-spectre-passive-feature.md)

## Notes

- It is not stated anywhere, but spectres get [temporary hit points](../../core-rules/hit-points.md) equal to half the summoners level and deal bonus damage equal to the summoner's Charisma modifier.
- This feature cannot be used on summoned creatures, either allied or enemy.
- It also cannot be used on any creature with an effect like [Death Ward](../../conditions/death-ward-condition.md) which revives the creature after dropping to 0 hit points. This is true even after the condition is expended.
- Accursed Spectres are not traditional summons; they cannot be directly controlled by the player and they are immobile. However, they can teleport to creatures hit by the warlock's [Hexed Weapon](../../conditions/hexed-weapon.md) and take an immediately attack through their [Right Behind You](right-behind-you.md) reaction. This allows for a degree of indirect control over the spectre.
- Multiple spectres can be summoned simultaneously. Unlike most other summoning abilities, conjuring a new spectre does not unsummon the existing one.
- Spectres are immune to the [Madness](../../conditions/madness.md) effect from the [Abyss Beckoners](../../equipment/handwear/abyss-beckoners.md) gloves.

## Bugs

- The description does not state it, but this cannot be used on [undead](../../races/undead.md).
- Creatures killed by [Cull the Weak](../illithid-powers/cull-the-weak.md) will not trigger this reaction.
- The `CharacterStats` for this summoned creature does not correctly have the proper `DifficultyStatuses` set, and as a result the creature loses 30% HP from the [Explorer difficulty](../../core-rules/difficulty.md) modifier as if it were a hostile NPC.
- This reaction cannot be used while affected by [Starry Form](../passive/starry-form.md) or when [Disguised](../../spells/level-1/disguise-self.md).

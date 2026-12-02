---
id: mage-hand
title_en: Mage Hand
section: spells/level-0
source_url: https://bg3.wiki/wiki/Mage_Hand
source_revision: 414581
source_lastmod: '2026-11-28T13:21:47Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Spells
- Cantrips
- Conjuration spells
- Actions
- Bugs
- Summoning actions
uids:
- Target_MageHand
properties:
  Cost: Action
  Details:
  - 'Range: 18 m (60 ft)'
  - 'Recharge: Short rest'
---

# Mage Hand

**Mage Hand** is a [cantrip (Conjuration)](../spells.md). It conjures a spectral hand that can interact with objects.

## Description

Create a spectral hand that can manipulate and interact with objects.

## Properties

- **Cost**: [Action](../../core-rules/resources.md)
- **Details**
  - Range: 18 m (60 ft)
  - Recharge: [Short rest](../../core-rules/resting.md)

## Technical details

UID

`Target_MageHand`

Spell flags

CannotTargetCharacter, CannotTargetItems, [HasHighGroundRangeExtension](https://bg3.wiki/wiki/HasHighGroundRangeExtension_(spell_flag)), [HasSomaticComponent](https://bg3.wiki/wiki/HasSomaticComponent_(spell_flag)), [HasVerbalComponent](https://bg3.wiki/wiki/HasVerbalComponent_(spell_flag)), [IsSpell](https://bg3.wiki/wiki/IsSpell_(spell_flag))

## Creature: Mage Hand (creature)

| [STR](../../core-rules/abilities/strength.md) **10** | [DEX](../../core-rules/abilities/dexterity.md) **10** | [CON](../../core-rules/abilities/constitution.md) **3** (-4) | [INT](../../core-rules/abilities/intelligence.md) **2** (-4) | [WIS](../../core-rules/abilities/wisdom.md) **1** (-5) | [CHA](../../core-rules/abilities/charisma.md) **1** (-5) |
|---|---|---|---|---|---|
| Duration | Duration | Duration | 10 turns | 10 turns | 10 turns |
| Hit Points | Hit Points | Hit Points | 3 | 3 | 3 |
| Armour Class | Armour Class | Armour Class | 5 | 5 | 5 |
| Size | Size | Size | Tiny | Tiny | Tiny |

- **[Shove](../../features/actions/shove.md) (Bonus Action)**: Try to push your target away. Your chances depend on your [Athletics](../../core-rules/skills/athletics.md), and are higher if you're hidden or invisible.

- **[Throw](../../features/actions/throw.md) (Action)**: Throw a character or item from the world or your inventory.

## How to learn

Classes:

- Class level 1: [Bard](../../classes/bard.md), [Sorcerer](../../classes/sorcerer.md), [Warlock](../../classes/warlock.md), and [Wizard](../../classes/wizard.md)
- Class level 3: [Arcane Trickster](../../classes/subclasses/arcane-trickster.md), [Eldritch Knight](../../classes/subclasses/eldritch-knight.md), and [Swarmkeeper](../../classes/subclasses/swarmkeeper.md)

Races:

- Character level 1: [High Elf](../../races/elf.md), [High Half-Elf](../../races/half-elf.md), and [Mephistopheles Tiefling](../../races/tiefling.md)

(*Character level* is the sum of all class levels for a multi-classed character.)

Granted by feats: [Magic Initiate: Bard](../../features/passive/magic-initiate-bard.md), [Magic Initiate: Sorcerer](../../features/passive/magic-initiate-sorcerer.md), [Magic Initiate: Warlock](../../features/passive/magic-initiate-warlock.md), and [Magic Initiate: Wizard](../../features/passive/magic-initiate-wizard.md)

Granted by items:

- [Djinni Ring](../../equipment/rings/djinni-ring.md)

Other ways to learn:

- There are no scrolls available for [wizards](../../classes/wizard.md) to [transcribe](../../core-rules/transcribing-scrolls.md) to their spellbooks.

## Notes

- This is the only *cantrip* with a limitation on how often it can be cast (once per short rest). This is somewhat in contradiction with the basic concept of cantrips. While [Find Familiar](../level-1/find-familiar.md) can also only be cast once per short rest, it is a spell, not a cantrip.
- [Githyanki](../../races/githyanki.md) and [Arcane Tricksters](../../classes/subclasses/arcane-trickster.md) can cast a special version of Mage Hand that is invisible.
  - The Githyanki version is obtained via a racial ability called [Githyanki Psionics: Mage Hand](githyanki-psionics-mage-hand.md) but can only be cast once per [Long Rest](../../core-rules/resting.md).
  - With the [Mage Hand Legerdemain](../../features/passive/mage-hand-legerdemain.md) feature of Arcane Tricksters, the Hand is invisible and the summon duration is extended to be permanent (as shown above, it is normally 10 turns).
  - Although this ability is generally restricted to a single use per short rest, an [Arcane Trickster](../../classes/subclasses/arcane-trickster.md) can gain a second casting by acquiring the Mage Hand cantrip through an external source, such as the [Magic Initiate](../../feats/feats.md) feat or by multiclassing into another spellcasting class. Any version of the cantrip cast by an Arcane Trickster benefits from Legerdemain enhancements, including permanency and invisibility. However, this redundancy can only be achieved once; the game's interface prevents selecting the same cantrip a third time through subsequent feats or classes. The specific order in which these versions are learned – whether from the subclass or the external source – does not change the outcome.
- [Hr'a'cknir Bracers](https://bg3.wiki/wiki/Hr'a'cknir_Bracers) allow the wearer to cast Mage Hand as a [Bonus Action](../../core-rules/resources.md).
- If the Hand throws a weapon marked as a [Homing Weapon](../../features/passive/homing-weapon.md) from the ground, the weapon is instantly equipped to the caster of the Hand upon its return, unequipping previous equipment. If the Hand throws a returning weapon from its own inventory, it is equipped to the Hand (except Comeback Handaxe, which returns to inventory).
- Mage hand can be used to effect in tandem with [Spiked Bulbs](https://bg3.wiki/wiki/Spiked_Bulb) and [BOOOAL's Benediction](../../conditions/boooals-benediction.md) to give [Advantage](../../core-rules/advantage.md) in combat while not using valuable action resources of party members.
- Mage Hand has two incantations: **Veni Et Iuva Me**, Latin for *"come and help me"*, and **Voco**, Latin for *"I call/summon"*.

## Bugs

- Mage Hand has [Opportunity Attack](../../features/passive/opportunity-attack.md) but cannot use it as it lacks a [Reaction](../../core-rules/resources.md).

---
id: summon-quothe-the-raven
title_en: Summon Quothe the Raven
section: spells/level-3
source_url: https://bg3.wiki/wiki/Summon_Quothe_the_Raven
source_revision: 438786
source_lastmod: '2026-11-28T13:25:02Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Spells
- Level 3 Spells
- Conjuration spells
- Actions
- Bugs
- Summoning actions
uids:
- Target_MAG_FindFamiliar_Raven
properties:
  Cost: Action
  Details:
  - 'Range: 18 m (60 ft)'
  - 'Recharge: Short rest'
---

# Summon Quothe the Raven

> See also [Find Familiar: Raven](https://bg3.wiki/wiki/Find_Familiar:_Raven)

**Summon Quothe the Raven** is a [level 3 conjuration spell](../spells.md). It summons the raven Quothe.

## Description

Summon a raven familiar that can Blind enemies with its beak.

When a hostile creature kills the raven familiar, they must succeed a Dexterity [Saving Throw](../../core-rules/saving-throws.md) or become [Ensnared](https://bg3.wiki/wiki/Ensnared).

## Properties

- **Cost**: [Action](../../core-rules/resources.md)
- **Details**
  - Range: 18 m (60 ft)
  - Recharge: [Short rest](../../core-rules/resting.md)

## At higher levels

Casting this spell at a higher level grants no additional benefit.

## Technical details

UID

`Target_MAG_FindFamiliar_Raven`

Spell flags

CannotTargetCharacter, CannotTargetItems, [HasHighGroundRangeExtension](https://bg3.wiki/wiki/HasHighGroundRangeExtension_(spell_flag)), [HasSomaticComponent](https://bg3.wiki/wiki/HasSomaticComponent_(spell_flag)), [HasVerbalComponent](https://bg3.wiki/wiki/HasVerbalComponent_(spell_flag)), [IsSpell](https://bg3.wiki/wiki/IsSpell_(spell_flag))

## Creature: Quothe

| [STR](../../core-rules/abilities/strength.md) **2** (-4) | [DEX](../../core-rules/abilities/dexterity.md) **14** (+2) | [CON](../../core-rules/abilities/constitution.md) **8** (-1) | [INT](../../core-rules/abilities/intelligence.md) **2** (-4) | [WIS](../../core-rules/abilities/wisdom.md) **12** (+1) | [CHA](../../core-rules/abilities/charisma.md) **6** (-2) |
|---|---|---|---|---|---|
| Duration | Duration | Duration | Permanent | Permanent | Permanent |
| Hit Points | Hit Points | Hit Points | 1 | 1 | 1 |
| Armour Class | Armour Class | Armour Class | 12 | 12 | 12 |
| Size | Size | Size | Tiny | Tiny | Tiny |

- **[Beak Attack](https://bg3.wiki/wiki/Beak_Attack_(Raven_Familiar)) (Action)**: Peck at a target.

- **[Fly](../../features/actions/fly-class-action.md) (Movement Speed (Half cost))**: Fly to a target position

- **[Rend Vision](https://bg3.wiki/wiki/Rend_Vision_(Raven_Familiar)) (Action)**: Attack a creature's eyes and [Blind](../../conditions/blinded.md) it.

## How to learn

Granted by items:

- [Raven Gloves](https://bg3.wiki/wiki/Raven_Gloves)

## Notes

- The raven is unsummoned if the Raven Gloves are unequipped.
- This spell counts as a level 3 [Find Familiar: Raven](https://bg3.wiki/wiki/Find_Familiar:_Raven), which means:
  - The wearer cannot use this at the same time as an any variant of [Find Familiar](../level-1/find-familiar.md).
  - The summoned raven has 1 HP and 12 AC like the level 1 version.
- The raven's name is a [cultural reference](https://bg3.wiki/wiki/Cultural_references#Edgar_Allan_Poe) to the famous refrain: "Quoth the Raven, 'Nevermore.'" from Edgar Allen Poe's poem "The Raven". It may also be a reference to the raven named Quoth in the [Discworld](https://bg3.wiki/wiki/Cultural_References#Discworld) novels of Terry Pratchett, himself a reference to Poe's poem.

## Bugs

- Due to a coding error, a hostile creature can never become ensnared from killing the summoned raven.
- The summoned raven innately has [Deepened Pact: Extra Attack](https://bg3.wiki/wiki/Deepened_Pact:_Extra_Attack) (as if it was summoned by a warlock with [Pact of the Chain](../../features/passive/pact-of-the-chain.md)), but due to a coding error it only lasts for the raven's first turn.

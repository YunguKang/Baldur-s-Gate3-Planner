---
id: flesh-to-gold
title_en: Flesh to Gold
section: spells/level-6
source_url: https://bg3.wiki/wiki/Flesh_to_Gold
source_revision: 442893
source_lastmod: '2026-11-28T13:24:21Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Spells
- Level 6 Spells
- Transmutation spells
- Constitution saving throws
- Actions
- Bugs
uids:
- Target_TWN_Tollhouse_FleshToGold
properties:
  Cost: Action + Level 6 Spell Slot
  Details:
  - CON Save
  - 'Range: 18 m (60 ft)'
  - Concentration
---

# Flesh to Gold

> See also: [Flesh to Stone](flesh-to-stone.md)

**Flesh to Gold** is a [level 6 transmutation spell](../spells.md). It restrains a target and turns it into gold after 3 turns.

## Description

[Restrain](../../conditions/restrained.md) a target and, after 3 rounds, the target becomes inactive solid gold until the spell ends.

The target will [Petrify](../../conditions/petrified.md) if it does not succeed its [Saving Throw](../../core-rules/saving-throws.md) within 3 turns.*[See Notes]*

## Properties

- **Cost**: [Action](../../core-rules/resources.md) + [Level 6 Spell Slot](../spells.md)
- **Details**
  - [CON](../../core-rules/abilities/constitution.md) [Save](../../core-rules/saving-throws.md)
  - Range: 18 m (60 ft)
  - [Concentration](../../core-rules/concentration.md)

## At higher levels

Casting this spell at a higher level grants no additional benefit.

## Technical details

UID

`Target_TWN_Tollhouse_FleshToGold`

Spell flags

[HasSomaticComponent](https://bg3.wiki/wiki/HasSomaticComponent_(spell_flag)), [HasVerbalComponent](https://bg3.wiki/wiki/HasVerbalComponent_(spell_flag)), [IsConcentration](https://bg3.wiki/wiki/IsConcentration_(spell_flag)), [IsHarmful](https://bg3.wiki/wiki/IsHarmful_(spell_flag)), [IsSpell](https://bg3.wiki/wiki/IsSpell_(spell_flag))

## Condition: Flesh to Gold: Stage 1

**[Flesh to Gold: Stage 1](https://bg3.wiki/wiki/Flesh_to_Gold:_Stage_1)**

Duration: 3 turns

[CON](../../core-rules/abilities/constitution.md) [Save](../../core-rules/saving-throws.md) ([Spell save DC](../../core-rules/dice-rolls.md))

- Affected entity cannot move as its body begins to turn to gold over the course of 3 turns.
- [Attack Rolls](../../core-rules/attacks.md) against it have [Advantage](../../core-rules/advantage.md), while the entity's Attack Rolls and Dexterity [Saving Throws](../../core-rules/saving-throws.md) have [Disadvantage](../../core-rules/advantage.md).

## How to learn

Granted by items:

- [Signed Trade Visa](https://bg3.wiki/wiki/Signed_Trade_Visa)

## Notes

- This spell can only be cast once by consuming the [Signed Trade Visa](https://bg3.wiki/wiki/Signed_Trade_Visa). Using it might bring unexpected (run-ending) consequences if certain characters cannot die. This spell cannot be copied to a [Wizard's](../../classes/wizard.md) spellbook. However, [Flesh to Stone](flesh-to-stone.md), a functionally identical spell, can be learned by level 11 [Wizards](../../classes/wizard.md) and [Warlocks](../../classes/warlock.md).
- As with all scrolls, using this spell does not consume a spell slot when cast, only the scroll itself and an [Action](../../core-rules/resources.md).
- The target must fail *four* [Saving Throws](../../core-rules/saving-throws.md) in total in order to turn to gold. Each turn the target fails a saving throw, it progresses to a new stage of the **Flesh to Gold** debuff, all of which are identical in effect to [Restrained](../../conditions/restrained.md):
  - [Flesh to Gold: Stage 1](https://bg3.wiki/wiki/Flesh_to_Gold:_Stage_1): Affected entity cannot move as its body begins to turn to gold over the course of 3 turns.
  - [Flesh to Gold: Stage 2](https://bg3.wiki/wiki/Flesh_to_Gold:_Stage_2): Affected entity cannot move as its body is turning to gold.
  - [Flesh to Gold: Stage 3](https://bg3.wiki/wiki/Flesh_to_Gold:_Stage_3): Affected entity cannot move as its body enters the final stage of goldification.
  - On the fourth turn, the target becomes [Turned to Gold](https://bg3.wiki/wiki/Turned_to_Gold).

## Bugs

- Despite the description stating the effect lasts 'until the spell ends,' petrification from this spell is indeed permanent until the target is cured by [Basilisk Oil](../../items/consumables/basilisk-oil.md) or a spell such as [Greater Restoration](../level-5/greater-restoration.md).
- Flesh to Gold incorrectly uses the icon from Flesh to Stone, which it uses as a parent spell.
- Despite requiring Concentration to cast, Flesh to Gold's concentration immediately ends once the target has progressed to Flesh to Gold: Stage 2 and is no longer required afterwards.
- Through use of a `khn` function named `HasFleshToSToneCheck()`, Flesh to Stone and Flesh to Gold should be uncastable on a target which is already afflicted with either of these two spells. However, this function only includes checks for the Flesh to Stone conditions, and as such Flesh to Stone is castable on a creature already afflicted with Flesh to Gold.

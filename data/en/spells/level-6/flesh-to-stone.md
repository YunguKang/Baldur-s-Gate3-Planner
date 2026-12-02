---
id: flesh-to-stone
title_en: Flesh to Stone
section: spells/level-6
source_url: https://bg3.wiki/wiki/Flesh_to_Stone
source_revision: 442886
source_lastmod: '2026-11-28T13:24:36Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Spells
- Level 6 Spells
- Transmutation spells
- Spells that can be transcribed
- Constitution saving throws
- Actions
- Bugs
uids:
- Target_FleshToStone
properties:
  Cost: Action + Level 6 Spell Slot
  Details:
  - CON Save (Spell save DC)
  - 'Range: 18 m (60 ft)'
  - Concentration
---

# Flesh to Stone

> See also: [Flesh to Gold](flesh-to-gold.md)

**Flesh to Stone** is a [level 6 transmutation spell](../spells.md). It allows the caster to Atrophy a foe, [Restraining](https://bg3.wiki/wiki/Flesh_to_Stone:_Restrained_Stage_1) them until they temporarily turn to stone.

## Description

Atrophy a foe, [Restraining](https://bg3.wiki/wiki/Flesh_to_Stone:_Restrained_Stage_1) them until they temporarily turn to stone.

The target will [Petrify](../../conditions/petrified.md) if it does not succeed its [Saving Throw](../../core-rules/saving-throws.md) within 3 turns.*[See Notes]*

## Properties

- **Cost**: [Action](../../core-rules/resources.md) + [Level 6 Spell Slot](../spells.md)
- **Details**
  - [CON](../../core-rules/abilities/constitution.md) [Save](../../core-rules/saving-throws.md) ([Spell save DC](../../core-rules/dice-rolls.md))
  - Range: 18 m (60 ft)
  - [Concentration](../../core-rules/concentration.md)

## At higher levels

Casting this spell at a higher level grants no additional benefit.

## Technical details

UID

`Target_FleshToStone`

Spell flags

[HasSomaticComponent](https://bg3.wiki/wiki/HasSomaticComponent_(spell_flag)), [HasVerbalComponent](https://bg3.wiki/wiki/HasVerbalComponent_(spell_flag)), [IsConcentration](https://bg3.wiki/wiki/IsConcentration_(spell_flag)), [IsHarmful](https://bg3.wiki/wiki/IsHarmful_(spell_flag)), [IsSpell](https://bg3.wiki/wiki/IsSpell_(spell_flag))

## Condition: Flesh to Stone: Restrained Stage 1

**[Flesh to Stone: Restrained Stage 1](https://bg3.wiki/wiki/Flesh_to_Stone:_Restrained_Stage_1)**

Duration: 3 turns

[CON](../../core-rules/abilities/constitution.md) [Save](../../core-rules/saving-throws.md) ([Spell save DC](../../core-rules/dice-rolls.md))

- Affected entity cannot move as its body begins to petrify over the course of 3 turns.
- [Attack Rolls](../../core-rules/attacks.md) against it have [Advantage](../../core-rules/advantage.md), while the entity's Attack Rolls and Dexterity [Saving Throws](../../core-rules/saving-throws.md) have [Disadvantage](../../core-rules/advantage.md).

## How to learn

Classes:

- Class level 11: [Wizard](../../classes/wizard.md) and [Warlock](../../classes/warlock.md)

Other ways to learn:

- [Wizards](../../classes/wizard.md) with a [Level 6 Spell Slot](../spells.md) can [transcribe](../../core-rules/transcribing-scrolls.md) a [Scroll of Flesh to Stone](https://bg3.wiki/wiki/Scroll_of_Flesh_to_Stone) to their spellbooks.

## Notes

- The target must fail *four* [Saving Throws](../../core-rules/saving-throws.md) in total in order to turn to stone. Each turn the target fails a saving throw, it progresses to a new stage of the **Flesh to Stone** debuff, all of which are identical in effect to [Restrained](../../conditions/restrained.md):
  - **[Flesh to Stone: Restrained Stage 1](https://bg3.wiki/wiki/Flesh_to_Stone:_Restrained_Stage_1):** Affected entity cannot move as its body begins to petrify over the course of 3 turns.
  - **[Flesh to Stone: Restrained Stage 2](https://bg3.wiki/wiki/Flesh_to_Stone:_Restrained_Stage_2):** Affected entity cannot move as its body progresses toward petrification.
  - **[Flesh to Stone: Restrained Stage 3](https://bg3.wiki/wiki/Flesh_to_Stone:_Restrained_Stage_3):** Affected entity cannot move as its body enters the final bone-stiffening stages of petrification.
  - On the fourth turn, the target becomes [Petrified](../../conditions/petrified.md).
- This spell can be cast on a creature without provoking hostilities during the four petrification saving throws. However, once the creature has turned to stone or succeeded a saving throw, its nearby allies turn hostile and / or a guard response is provoked.

## Bugs

- Despite the description stating the effect is 'temporary,' petrification from this spell is indeed permanent until the target is cured by [Basilisk Oil](../../items/consumables/basilisk-oil.md) or a spell such as [Greater Restoration](../level-5/greater-restoration.md).
- Through use of a `khn` function named `HasFleshToSToneCheck()`, **Flesh to Stone** and [Flesh to Gold](flesh-to-gold.md) should not be castable on a target which is already afflicted with either of these two spells. However, this function only includes checks for the Flesh to Stone conditions, and as such Flesh to Stone can be cast on a creature already afflicted with Flesh to Gold.

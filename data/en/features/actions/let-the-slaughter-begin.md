---
id: let-the-slaughter-begin
title_en: Let the Slaughter Begin
section: features/actions
source_url: https://bg3.wiki/wiki/Let_the_Slaughter_Begin
source_revision: 448644
source_lastmod: '2026-11-24T18:56:04Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Class actions
- Constitution saving throws
- Actions
- Bugs
- Slayer actions
properties:
  Cost: Action
  Details:
  - CON Save (Spell save DC)
  - 'Range: Self'
  - 'AoE: 12 m (40 ft) Radius'
  - 'Targets: All enemies in range'
---

# Let the Slaughter Begin

**Let the Slaughter Begin** is a special class action available to the [Slayer](../../creatures/slayer.md) which brands nearby creatures, dazing them. Killing marked creatures grants the Slayer a stacking bonus to [Armour Class](../../core-rules/armour-class.md).

## Description

Brand nearby creatures with a sinister mark so that their deaths make you harder to kill.

Marked targets are [Dazed](../../conditions/dazed.md), and when they die, you gain +1 bonus to [Armour Class](../../core-rules/armour-class.md).*[See: Bugs]*

## Properties

- **Cost**: [Action](../../core-rules/resources.md)
- **Details**
  - [CON](../../core-rules/abilities/constitution.md) [Save](../../core-rules/saving-throws.md) ([Spell save DC](../../core-rules/dice-rolls.md))
  - Range: Self
  - AoE: 12 m (40 ft) Radius
  - Targets: All enemies in range

## Condition: Bhaal's Murderous Mark

**[Bhaal's Murderous Mark](../../conditions/bhaals-murderous-mark.md)**

Duration: 4 turns

- Affected entity's death grants a +1 [Armour Class](../../core-rules/armour-class.md) bonus to the Slayer.

## Condition: Dazed

**[Dazed](../../conditions/dazed.md)**

Duration: 1 turn

- Has [Disadvantage](../../core-rules/advantage.md) on [Wisdom](../../core-rules/abilities/wisdom.md) [Saving Throws](../../core-rules/saving-throws.md), can't take [Reactions](../../core-rules/resources.md), and loses the [Dexterity](../../core-rules/abilities/dexterity.md) bonus to their [Armour Class](../../core-rules/armour-class.md).
- Removed if an ally [Helps](help.md) this creature.

## Condition: Bhaal's Boon

**[Bhaal's Boon](../../conditions/bhaals-boon.md)**

Duration: 1 turn

- Bhaal revels in the affected entity's gift for murder, granting it a +1 bonus to [Armour Class](../../core-rules/armour-class.md) per marked kill.
- 1 point of this bonus Armour Class is lost each time the Slayer avoids an attack.*[[See: Bugs](../../conditions/bhaals-boon.md)]*

## How to learn

Used by creatures: [Slayer](../../creatures/slayer.md)

## Notes

- Allies in range are [Marked](../../conditions/bhaals-murderous-mark.md), but not [Dazed](../../conditions/dazed.md).

## Bugs

- The [spell save DC](../../core-rules/dice-rolls.md) of the Slayer's actions uses the [spellcasting ability](../../spells/spells.md) of the last class you took a *first* level in, but with the Slayer's ability scores. This results in a very low DC due to the Slayer's low mental ability scores. In particular, Fighters, Rogues, Wizards, Clerics, Druids, Monks, and Rangers have a +0 spellcasting modifier from Intelligence or Wisdom in Slayer form, while Barbarians, Bards, Paladins, Sorcerers, and Warlocks have a -1 spellcasting modifier from Charisma while in Slayer form.

- Stacks of [Bhaal's Boon](../../conditions/bhaals-boon.md) granted by killing marked targets are lost in far more circumstances than they should be. This makes it essentially impossible to accumulate stacks of this condition as they are usually removed as soon as they are added.
  - Whenever a condition of any type is removed from the Slayer, the number of stacks will decrement. Many features involve hidden technical conditions that are applied and removed frequently. In particular, every attack made with [Extra Attack](../passive/extra-attack.md) involves applying and removing hidden technical conditions which track the extra attacks. As a result, simply attacking causes the stacks to decrement, often immediately after acquiring the first stack.

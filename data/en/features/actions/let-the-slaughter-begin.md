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

**Let the Slaughter Begin** is a special class action available to the [Slayer](https://bg3.wiki/wiki/Slayer) which brands nearby creatures, dazing them. Killing marked creatures grants the Slayer a stacking bonus to [Armour Class](https://bg3.wiki/wiki/Armour_Class).

## Description

Brand nearby creatures with a sinister mark so that their deaths make you harder to kill.

Marked targets are [Dazed](https://bg3.wiki/wiki/Dazed), and when they die, you gain +1 bonus to [Armour Class](https://bg3.wiki/wiki/Armour_Class).*[See: Bugs]*

## Properties

- **Cost**: [Action](https://bg3.wiki/wiki/Resources#Action)
- **Details**
  - [CON](https://bg3.wiki/wiki/Constitution) [Save](https://bg3.wiki/wiki/Saving_throws) ([Spell save DC](https://bg3.wiki/wiki/Dice_rolls#Spell_save_DC))
  - Range: Self
  - AoE: 12 m (40 ft) Radius
  - Targets: All enemies in range

## Condition: Bhaal's Murderous Mark

**[Bhaal's Murderous Mark](https://bg3.wiki/wiki/Bhaal%27s_Murderous_Mark)**

Duration: 4 turns

- Affected entity's death grants a +1 [Armour Class](https://bg3.wiki/wiki/Armour_Class) bonus to the Slayer.

## Condition: Dazed

**[Dazed](https://bg3.wiki/wiki/Dazed)**

Duration: 1 turn

- Has [Disadvantage](https://bg3.wiki/wiki/Disadvantage) on [Wisdom](https://bg3.wiki/wiki/Wisdom) [Saving Throws](https://bg3.wiki/wiki/Saving_Throw), can't take [Reactions](https://bg3.wiki/wiki/Resources#Reaction), and loses the [Dexterity](https://bg3.wiki/wiki/Dexterity) bonus to their [Armour Class](https://bg3.wiki/wiki/Armour_Class).
- Removed if an ally [Helps](https://bg3.wiki/wiki/Help) this creature.

## Condition: Bhaal's Boon

**[Bhaal's Boon](https://bg3.wiki/wiki/Bhaal%27s_Boon)**

Duration: 1 turn

- Bhaal revels in the affected entity's gift for murder, granting it a +1 bonus to [Armour Class](https://bg3.wiki/wiki/Armour_Class) per marked kill.
- 1 point of this bonus Armour Class is lost each time the Slayer avoids an attack.*[[See: Bugs](https://bg3.wiki/wiki/Bhaal%27s_Boon#Bugs)]*

## How to learn

Used by creatures: [Slayer](https://bg3.wiki/wiki/Slayer)

## Notes

- Allies in range are [Marked](https://bg3.wiki/wiki/Bhaal%27s_Murderous_Mark), but not [Dazed](https://bg3.wiki/wiki/Dazed).

## Bugs

- The [spell save DC](https://bg3.wiki/wiki/Spell_save_DC) of the Slayer's actions uses the [spellcasting ability](https://bg3.wiki/wiki/Spells#Spellcasting_ability) of the last class you took a *first* level in, but with the Slayer's ability scores. This results in a very low DC due to the Slayer's low mental ability scores. In particular, Fighters, Rogues, Wizards, Clerics, Druids, Monks, and Rangers have a +0 spellcasting modifier from Intelligence or Wisdom in Slayer form, while Barbarians, Bards, Paladins, Sorcerers, and Warlocks have a -1 spellcasting modifier from Charisma while in Slayer form.

- Stacks of [Bhaal's Boon](https://bg3.wiki/wiki/Bhaal%27s_Boon) granted by killing marked targets are lost in far more circumstances than they should be. This makes it essentially impossible to accumulate stacks of this condition as they are usually removed as soon as they are added.
  - Whenever a condition of any type is removed from the Slayer, the number of stacks will decrement. Many features involve hidden technical conditions that are applied and removed frequently. In particular, every attack made with [Extra Attack](https://bg3.wiki/wiki/Extra_Attack) involves applying and removing hidden technical conditions which track the extra attacks. As a result, simply attacking causes the stacks to decrement, often immediately after acquiring the first stack.

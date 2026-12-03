---
id: reduce
title_en: Reduce
section: spells/level-2
source_url: https://bg3.wiki/wiki/Reduce
source_revision: 445132
source_lastmod: '2026-11-28T13:23:16Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Spells
- Level 2 Spells
- Transmutation spells
- Constitution saving throws
- Actions
uids:
- Target_Reduce
properties:
  Cost: Action + Level 2 Spell Slot
  Details:
  - CON Save
  - 'Range: 9 m (30 ft)'
  - Concentration
---

# Reduce

> See also: [Reduce (duergar)](reduce-duergar.md)

**Reduce** is a [level 2 transmutation spell](../spells.md). This spell allows spellcasters to decrease a creature's body size. Affected creatures deal less damage with their weapons and have [Disadvantage](../../core-rules/advantage.md) on [Strength](../../core-rules/abilities/strength.md) [Checks](../../core-rules/abilities.md) and [Saving Throws](../../core-rules/saving-throws.md).

## Description

Make a creature smaller.

Its weapons deal **1d4** less damage (minimum of 1 damage). It has [Disadvantage](../../core-rules/advantage.md) on [Strength](../../core-rules/abilities/strength.md) [Checks](../../core-rules/abilities.md) and [Saving Throws](../../core-rules/saving-throws.md).

## Properties

- **Cost**: [Action](../../core-rules/resources.md) + [Level 2 Spell Slot](../spells.md)
- **Details**
  - [CON](../../core-rules/abilities/constitution.md) [Save](../../core-rules/saving-throws.md)
  - Range: 9 m (30 ft)
  - [Concentration](../../core-rules/concentration.md)

## At higher levels

Casting this spell at a higher level grants no additional benefit.

## Technical details

UID

`Target_Reduce`

Spell flags

[HasSomaticComponent](../technical/hassomaticcomponent-spell-flag.md), [HasVerbalComponent](../technical/hasverbalcomponent-spell-flag.md), [IsConcentration](../technical/isconcentration-spell-flag.md), [IsLinkedSpellContainer](../technical/islinkedspellcontainer-spell-flag.md), [IsSpell](../technical/isspell-spell-flag.md)

## Condition: Reduced

**[Reduced](../../conditions/reduced.md)**

Duration: 10 turns

[CON](../../core-rules/abilities/constitution.md) [Save](../../core-rules/saving-throws.md) ([Spell save DC](../../core-rules/dice-rolls.md))

- [Size](../../core-rules/creature-size.md) is reduced.
- Weapon attacks deal **1d4** less damage, and the affected entity has [Disadvantage](../../core-rules/advantage.md) on [Strength](../../core-rules/abilities/strength.md) [Checks](../../core-rules/abilities.md) and [Saving Throws](../../core-rules/saving-throws.md).
- [Carrying capacity](../../core-rules/carrying-capacity.md) is also reduced by 25%.

## How to learn

This spell is a variation of:<br>[Enlarge/Reduce](enlarge-reduce.md)

## Notes

- The [Constitution](../../core-rules/abilities/constitution.md) [Saving Throw](../../core-rules/saving-throws.md) only applies when the spell is cast on a non-party member.
- Reduce decreases the target creature's [size](https://bg3.wiki/wiki/Creature_Size) to the next smaller category. For example, a [Medium](../../core-rules/creature-size.md) creature becomes [Small](../../core-rules/creature-size.md). This also reduces the scale of the creature's model by 33%.
- Reduce also decreases the weight of the target creature to original weight / 2.35. If the new weight is above the maximum weight of the new size category (e.g. 40 kg if decreased to [Small](../../core-rules/creature-size.md)), the weight is set to the maximum value for that category. See [Creature Size](https://bg3.wiki/wiki/Creature_Size) for more information.
- Reduced creatures have significantly more limited [Shove](../../features/actions/shove.md) weight limit. Refer to [max shove weight](../../features/actions/shove.md) for details.
- On the other hand, Reduce does not affect the weight of objects that can be [Thrown](../../features/actions/throw.md) or wielded as a [Improvised Melee Weapon](../../features/actions/improvised-melee-weapon.md) by the Reduced creature. However, it does make the Reduced creature itself easier to throw or used as an improvised weapon.
- The change in size from the spell stacks with the change in size from [Disguise Self](../level-1/disguise-self.md), making it possible to become a tiny creature (small race + Reduce). As a tiny creature it is possible to go through even the smallest of passageways such as pipes or jumping through the bars of a fence, something even the small races can't do.
- The incantations for Reduce are *Minimus* ("Smaller") and *Diminue* ("Diminish").

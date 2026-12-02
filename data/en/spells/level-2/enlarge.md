---
id: enlarge
title_en: Enlarge
section: spells/level-2
source_url: https://bg3.wiki/wiki/Enlarge
source_revision: 445134
source_lastmod: '2026-11-28T13:23:16Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Spells
- Level 2 Spells
- Transmutation spells
- Actions
- Bugs
uids:
- Target_Enlarge
properties:
  Cost: Action + Level 2 Spell Slot
  Details:
  - 'Range: 9 m (30 ft)'
  - Concentration
---

# Enlarge

> See also: [Enlarge (duergar)](../level-0/enlarge-duergar.md)

**Enlarge** is a [level 2 transmutation spell](../spells.md). This spell allows spellcasters to increase a creature's body size. Affected creatures deal more damage with their weapons and gain [Advantage](../../core-rules/advantage.md) on [Strength](../../core-rules/abilities/strength.md) [Checks](../../core-rules/abilities.md) and [Saving Throws](../../core-rules/saving-throws.md).

## Description

Make a creature larger.

Its weapons deal an extra **1d4** damage. It has [Advantage](../../core-rules/advantage.md) on [Strength](../../core-rules/abilities/strength.md) [Checks](../../core-rules/abilities.md) and [Saving Throws](../../core-rules/saving-throws.md).

## Properties

- **Cost**: [Action](../../core-rules/resources.md) + [Level 2 Spell Slot](../spells.md)
- **Details**
  - Range: 9 m (30 ft)
  - [Concentration](../../core-rules/concentration.md)

## At higher levels

Casting this spell at a higher level grants no additional benefit.

## Technical details

UID

`Target_Enlarge`

Spell flags

[HasSomaticComponent](https://bg3.wiki/wiki/HasSomaticComponent_(spell_flag)), [HasVerbalComponent](https://bg3.wiki/wiki/HasVerbalComponent_(spell_flag)), [IsConcentration](https://bg3.wiki/wiki/IsConcentration_(spell_flag)), [IsLinkedSpellContainer](https://bg3.wiki/wiki/IsLinkedSpellContainer_(spell_flag)), [IsSpell](https://bg3.wiki/wiki/IsSpell_(spell_flag))

## Condition: Enlarged

**[Enlarged](https://bg3.wiki/wiki/Enlarged)**

Duration: 10 turns

[CON](../../core-rules/abilities/constitution.md) [Save](../../core-rules/saving-throws.md) ([Spell save DC](../../core-rules/dice-rolls.md))

- [Size](../../core-rules/creature-size.md) is increased.
- Weapon attacks deal **1d4** more damage. Has [Advantage](../../core-rules/advantage.md) on [Strength](../../core-rules/abilities/strength.md) [Checks](../../core-rules/abilities.md) and [Saving Throws](../../core-rules/saving-throws.md).

## How to learn

This spell is a variation of:<br>[Enlarge/Reduce](enlarge-reduce.md)

## Notes

- The [Constitution](../../core-rules/abilities/constitution.md) [Saving Throw](../../core-rules/saving-throws.md) only applies when the spell is cast on a non-party member.
- When [duergar](../../races/dwarf.md) cast this spell as a racial ability, it can only be cast once per [Long Rest](../../core-rules/resting.md) but notably does not require [Concentration](../../core-rules/concentration.md) as of [Patch 3](../../meta/patch-notes.md).
- Enlarge increases the target creature's [size](https://bg3.wiki/wiki/Creature_Size) to the next higher category. For example, a [Medium](../../core-rules/creature-size.md) creature becomes [Large](https://bg3.wiki/wiki/Large). This also increases the scale of the creature's model by 33%.
- Enlarged creatures can [Shove](../../features/actions/shove.md) significantly heavier objects. Refer to [max shove weight](../../features/actions/shove.md) for details.
- On the other hand, Enlarge does not affect the weight of objects that can be [Thrown](../../features/actions/throw.md) or wielded as a [Improvised Melee Weapon](../../features/actions/improvised-melee-weapon.md).
- Enlarge also increases the weight of the target creature to 2.35 × original weight. If the new weight is below the minimum weight of the new size category (e.g. 200 kg if increased to [Large](https://bg3.wiki/wiki/Large)), the weight is set to the minimum value for that category. See [Creature Size](https://bg3.wiki/wiki/Creature_Size) for more information.
- The incantations for Enlarge are *Gigans* ("Giant") and *Extende* ("Extend").

## Bugs

- Despite not being mentioned in the condition description, unarmed attacks, but not those made while transformed by Wild Shape, are affected by Enlarge.

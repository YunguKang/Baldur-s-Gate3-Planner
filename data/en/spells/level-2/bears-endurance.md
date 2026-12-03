---
id: bears-endurance
title_en: Bear's Endurance
section: spells/level-2
source_url: https://bg3.wiki/wiki/Bear's_Endurance
source_revision: 393711
source_lastmod: '2026-11-28T13:23:16Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Spells
- Level 2 Spells
- Transmutation spells
- Spells that gain benefits at higher levels
- Actions
- Bugs
uids:
- Target_EnhanceAbility_BearsEndurance
properties:
  Cost: Action + Level 2 Spell Slot
  Details:
  - 'Melee: 1.5 m (5 ft)'
  - Concentration
---

# Bear's Endurance

**Bear's Endurance** is a [level 2 transmutation spell](../spells.md). It allows spellcasters to bestow upon a creature the fortitude of a bear. Affected creatures gain [Temporary Hit Points](../../core-rules/hit-points.md) and [Advantage](../../core-rules/advantage.md) on [Constitution](../../core-rules/abilities/constitution.md) [Checks](../../core-rules/abilities.md).

## Description

Creature gains [Advantage](../../core-rules/advantage.md) on [Constitution](../../core-rules/abilities/constitution.md) [Checks](../../core-rules/abilities.md) and gains 7 [Temporary Hit Points](../../core-rules/hit-points.md).

Can only have temporary hit points from one source.

## Properties

- **Cost**: [Action](../../core-rules/resources.md) + [Level 2 Spell Slot](../spells.md)
- **Details**
  - Melee: 1.5 m (5 ft)
  - [Concentration](../../core-rules/concentration.md)

## At higher levels

[Upcasting](../../core-rules/upcasting.md): When this Spell is cast at 3rd level or higher, you can target an additional creature for each spell slot level above 2nd.

## Technical details

UID

`Target_EnhanceAbility_BearsEndurance`

Spell flags

[HasSomaticComponent](../technical/hassomaticcomponent-spell-flag.md), [HasVerbalComponent](../technical/hasverbalcomponent-spell-flag.md), [IgnorePreviouslyPickedEntities](../technical/ignorepreviouslypickedentities-spell-flag.md), [IsConcentration](../technical/isconcentration-spell-flag.md), [IsLinkedSpellContainer](../technical/islinkedspellcontainer-spell-flag.md), [IsMelee](../technical/ismelee-spell-flag.md), [IsSpell](../technical/isspell-spell-flag.md)

## Condition: Bear's Endurance

**[Bear's Endurance](../../conditions/bears-endurance-condition.md)**

Duration: Until [long rest](../../core-rules/resting.md)

- Has [Advantage](../../core-rules/advantage.md) on [Constitution](../../core-rules/abilities/constitution.md) [Checks](../../core-rules/abilities.md).
- Gain 7 [Temporary Hit Points](../../core-rules/hit-points.md).

## How to learn

This spell is a variation of:<br>[Enhance Ability](enhance-ability.md)

## Bugs

- The temporary hit points lack a `StackPriority` and as such are overridden by any other source of temporary hit points, even if the new source is of a lesser value.

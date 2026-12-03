---
id: contagion-flesh-rot
title_en: 'Contagion: Flesh Rot'
section: spells/level-5
source_url: https://bg3.wiki/wiki/Contagion:_Flesh_Rot
source_revision: 442477
source_lastmod: '2026-11-28T13:24:36Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Spells
- Level 5 Spells
- Necromancy spells
- Melee spell attacks
- Actions
uids:
- Target_Contagion_FleshRot
properties:
  Cost: Action + Level 5 Spell Slot
  Details:
  - Melee Spell Attack Roll
  - 'Melee: 1.5 m (5 ft)'
---

# Contagion: Flesh Rot

**Contagion: Flesh Rot** is a [level 5 necromancy spell](../spells.md). This spell is a variation of the Level 5 Necromancy Spell, [Contagion](contagion.md). It allows spellcasters to Poison an enemy, with the possibility of the affliction progressing into a Disease which saps target's Charisma.

## Description

The target receives [Disadvantage](../../core-rules/advantage.md) on Charisma [Ability Checks](../../core-rules/abilities.md), and is afflicted with [Vulnerability](../../core-rules/resistances.md) to all damage.

The creature begins to mortify, becoming a festering flesh sack propped up by bones, impairing its [Charisma](../../core-rules/abilities/charisma.md).

## Properties

- **Cost**: [Action](../../core-rules/resources.md) + [Level 5 Spell Slot](../spells.md)
- **Details**
  - Melee Spell [Attack Roll](../../core-rules/attacks.md)
  - Melee: 1.5 m (5 ft)

## At higher levels

Casting this spell at a higher level grants no additional benefit.

## Technical details

UID

`Target_Contagion_FleshRot`

Spell flags

[HasSomaticComponent](../technical/hassomaticcomponent-spell-flag.md), [HasVerbalComponent](../technical/hasverbalcomponent-spell-flag.md), [IsHarmful](../technical/isharmful-spell-flag.md), [IsMelee](../technical/ismelee-spell-flag.md), [IsSpell](../technical/isspell-spell-flag.md)

## Condition: Contagion Poisoned: Stage 1 (Flesh Rot)

**[Contagion Poisoned: Stage 1](../../conditions/contagion-poisoned-stage-1-flesh-rot.md)**

Duration: 3 turns

- Has [Disadvantage](../../core-rules/advantage.md) on [Attack Rolls](../../core-rules/attacks.md) and [Checks](../../core-rules/abilities.md).
- Each turn, it must succeed on a [Saving Throw](../../core-rules/saving-throws.md), or the poison will advance in stage. On 3 successes, it recovers. On 3 failures, it contracts the disease corresponding to the variant of the spell [Contagion](contagion.md) that was cast.

## How to learn

This spell is a variation of:<br>[Contagion](contagion.md)

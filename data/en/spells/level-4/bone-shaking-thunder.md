---
id: bone-shaking-thunder
title_en: Bone-shaking Thunder
section: spells/level-4
source_url: https://bg3.wiki/wiki/Bone-shaking_Thunder
source_revision: 386079
source_lastmod: '2026-11-28T13:23:58Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Spells that last until long rest
- Spells
- Level 4 Spells
- Evocation spells
- Actions
- Bugs
- Unique Spells
uids:
- Shout_MAG_TheChromatic_ThunderAttunement
properties:
  Cost: Action
  Details:
  - 'Range: Self'
  - 'Recharge: Short rest'
---

# Bone-shaking Thunder

**Bone-shaking Thunder** is a [level 4 evocation spell](../spells.md). It is a variant of [Kereska's Favour](kereskas-favour.md) that allows its caster to imbue themselves with the power of thunder and unlock resistances and spells associated with it. It is granted by [Markoheshkir](../../equipment/weapons/markoheshkir.md).

## Description

Embrace Kereska's thunder to gain [resistance](../../core-rules/resistances.md) to [Thunder](../../core-rules/damage-types/thunder.md) damage. Your thunder spells deal additional [Thunder](../../core-rules/damage-types/thunder.md) damage equal to your [proficiency bonus](../../core-rules/proficiency.md).

When you deal spell damage, inflict 2 turns*[See Notes]* of [Reverberation](../../conditions/reverberation.md) upon the target. While attuned to Kereska's thunder you can cast [Shatter](../level-2/shatter.md) and [Destructive Wave](../level-5/destructive-wave.md) once each per [short rest](../../core-rules/resting.md).

- **[Shatter](../level-2/shatter.md) (Action)**: Cast as a level 5 spell (Recharge: [Short rest](../../core-rules/resting.md).)

- **[Destructive Wave](../level-5/destructive-wave.md) (Action)**: Cast as a level 5 spell (Recharge: [Short rest](../../core-rules/resting.md).)

## Properties

- **Cost**: [Action](../../core-rules/resources.md)
- **Details**
  - Range: Self
  - Recharge: [Short rest](../../core-rules/resting.md)

## At higher levels

Casting this spell at a higher level grants no additional benefit.

## Technical details

UID

`Shout_MAG_TheChromatic_ThunderAttunement`

Spell flags

[HasSomaticComponent](../technical/hassomaticcomponent-spell-flag.md), [HasVerbalComponent](../technical/hasverbalcomponent-spell-flag.md), [IsSpell](../technical/isspell-spell-flag.md)

## Condition: Rumbling with Kereska's Thunder

**[Rumbling with Kereska's Thunder](../../conditions/rumbling-with-kereskas-thunder.md)**

Duration: Until [long rest](../../core-rules/resting.md)

- Affected entity has [resistance](../../core-rules/resistances.md) to [Thunder](../../core-rules/damage-types/thunder.md) damage.
- Its thunder spells deal additional damage equal to its [proficiency bonus](../../core-rules/proficiency.md).
- When it deals spell damage, it inflicts 2 turns of [Reverberation](../../conditions/reverberation.md) upon the target.
- While attuned to Kereska's thunder, it can cast [Shatter](../level-2/shatter.md) and [Destructive Wave](../level-5/destructive-wave.md) at 5th level once per short rest.

## How to learn

Granted by items:

- [Markoheshkir](../../equipment/weapons/markoheshkir.md)

This spell is a variation of:<br>[Kereska's Favour](kereskas-favour.md)

## Notes

- The in-game tooltip says this effect inflicts 1 turn of Reverberation, but it actually inflicts 2 turns.
- Applying Reverberation can only occur once per attack. A spell hitting multiple targets like [Shatter](../level-2/shatter.md) will only apply the condition to a single target.

## Bugs

- The version of Destructive Wave granted by this condition still displays the individual variant spells ([Destructive Wave: Necrotic](../level-5/destructive-wave-necrotic.md)/ [Destructive Wave: Radiant](../level-5/destructive-wave-radiant.md)) as costing a [Level 5 Spell Slot](../spells.md). Though no actual spell slot cost is incurred by the caster, these variants will still activate effects which trigger when spending spell slots.

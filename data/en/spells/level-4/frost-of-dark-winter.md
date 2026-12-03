---
id: frost-of-dark-winter
title_en: Frost of Dark Winter
section: spells/level-4
source_url: https://bg3.wiki/wiki/Frost_of_Dark_Winter
source_revision: 426457
source_lastmod: '2026-11-28T13:23:58Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Spells that last until long rest
- Spells
- Level 4 Spells
- Evocation spells
- Actions
- Unique Spells
uids:
- Shout_MAG_TheChromatic_ColdAttunement
properties:
  Cost: Action
  Details:
  - 'Range: Self'
  - 'Recharge: Short rest'
---

# Frost of Dark Winter

**Frost of Dark Winter** is a [level 4 evocation spell](../spells.md). It is a variant of [Kereska's Favour](kereskas-favour.md) that allows its caster to imbue themselves with the power of ice and unlock resistances and spells associated with it. It is granted by [Markoheshkir](../../equipment/weapons/markoheshkir.md).

## Description

Embrace Kereska's ice to gain [resistance](../../core-rules/resistances.md) to [Cold](../../core-rules/damage-types/cold.md) damage. Your cold spells deal additional [Cold](../../core-rules/damage-types/cold.md) damage equal to your [proficiency bonus](../../core-rules/proficiency.md).

When you deal spell damage, inflict 2 turns*[See Notes]* of [Frost](../../conditions/encrusted-with-frost.md) upon the target. While attuned to Kereska's ice you can cast [Cone of Cold](../level-5/cone-of-cold.md) and [Ice Storm](ice-storm.md) each once each per [short rest](../../core-rules/resting.md).

- **[Cone of Cold](../level-5/cone-of-cold.md) (Action)**: Cast as a level 5 spell (Recharge: [Short rest](../../core-rules/resting.md).)

- **[Ice Storm](ice-storm.md) (Action)**: Cast as a level 4 spell (Recharge: [Short rest](../../core-rules/resting.md).)

## Properties

- **Cost**: [Action](../../core-rules/resources.md)
- **Details**
  - Range: Self
  - Recharge: [Short rest](../../core-rules/resting.md)

## At higher levels

Casting this spell at a higher level grants no additional benefit.

## Technical details

UID

`Shout_MAG_TheChromatic_ColdAttunement`

Spell flags

[HasSomaticComponent](../technical/hassomaticcomponent-spell-flag.md), [HasVerbalComponent](../technical/hasverbalcomponent-spell-flag.md), [IsSpell](../technical/isspell-spell-flag.md)

## Condition: Conduit of Kereska's Ice

**[Conduit of Kereska's Ice](../../conditions/conduit-of-kereskas-ice.md)**

Duration: Until [long rest](../../core-rules/resting.md)

- Affected entity has [resistance](../../core-rules/resistances.md) to [Cold](../../core-rules/damage-types/cold.md) damage.
- Its cold spells deal additional damage equal to its [proficiency bonus](../../core-rules/proficiency.md).
- When it deals spell damage, it inflicts 2 turns of [Encrusted with Frost](../../conditions/encrusted-with-frost.md) upon the target.
- While attuned to Kereska's ice, it can cast [Cone of Cold](../level-5/cone-of-cold.md) at 5th level and [Ice Storm](ice-storm.md) at 4th level once per short rest.

## How to learn

Granted by items:

- [Markoheshkir](../../equipment/weapons/markoheshkir.md)

This spell is a variation of:<br>[Kereska's Favour](kereskas-favour.md)

## Notes

- The in-game tooltip says this effect inflicts 1 turn of Encrusted with Frost, but it actually inflicts 2 turns.
- Applying Encrusted with Frost can only occur once per attack. A spell hitting multiple targets like [Cone of Cold](../level-5/cone-of-cold.md) will only apply the condition to a single target.

---
id: bolts-of-doom
title_en: Bolts of Doom
section: spells/level-4
source_url: https://bg3.wiki/wiki/Bolts_of_Doom
source_revision: 448518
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
- Shout_MAG_TheChromatic_LightningAttunement
properties:
  Cost: Action
  Details:
  - 'Range: Self'
  - 'Recharge: Short rest'
---

# Bolts of Doom

**Bolts of Doom** is a [level 4 evocation spell](../spells.md). It is a variant of [Kereska's Favour](kereskas-favour.md) that allows its caster to imbue themselves with the power of lightning and unlock resistances and spells associated with it. It is granted by [Markoheshkir](../../equipment/weapons/markoheshkir.md).

## Description

Embrace Kereska's lightning bolts to gain [resistance](../../core-rules/resistances.md) to [Lightning](../../core-rules/damage-types/lightning.md) damage. Your lightning spells deal additional [Lightning](../../core-rules/damage-types/lightning.md) damage equal to your [proficiency bonus](../../core-rules/proficiency.md).

When you deal spell damage, gain 2*[See Notes]* [Lightning Charges](../../conditions/lightning-charges.md). While attuned to Kereska's lightning you can cast [Chain Lightning](../level-6/chain-lightning.md) and [Lightning Bolt](../level-3/lightning-bolt.md) once each per [short rest](../../core-rules/resting.md).

- **[Chain Lightning](../level-6/chain-lightning.md) (Action)**: Cast as a level 6 spell (Recharge: [Short rest](../../core-rules/resting.md).)

- **[Lightning Bolt](../level-3/lightning-bolt.md) (Action)**: Cast as a level 3 spell (Recharge: [Short rest](../../core-rules/resting.md).)

## Properties

- **Cost**: [Action](../../core-rules/resources.md)
- **Details**
  - Range: Self
  - Recharge: [Short rest](../../core-rules/resting.md)

## At higher levels

Casting this spell at a higher level grants no additional benefit.

## Technical details

UID

`Shout_MAG_TheChromatic_LightningAttunement`

Spell flags

[HasSomaticComponent](../technical/hassomaticcomponent-spell-flag.md), [HasVerbalComponent](../technical/hasverbalcomponent-spell-flag.md), [IsSpell](../technical/isspell-spell-flag.md)

## Condition: Crackling with Kereska's Lightning

**[Crackling with Kereska's Lightning](../../conditions/crackling-with-kereskas-lightning.md)**

Duration: Until [long rest](../../core-rules/resting.md)

- Affected entity has [resistance](../../core-rules/resistances.md) to [Lightning](../../core-rules/damage-types/lightning.md) damage.
- Its lightning spells deal additional damage equal to its [proficiency bonus](../../core-rules/proficiency.md).
- When it deals spell damage, it gains 2 [Lightning Charges](../../conditions/lightning-charges.md).
- While attuned to Kereska's lightning, it can cast [Chain Lightning](../level-6/chain-lightning.md) at 6th level and [Lightning Bolt](../level-3/lightning-bolt.md) at 3rd level once per short rest.

## How to learn

Granted by items:

- [Markoheshkir](../../equipment/weapons/markoheshkir.md)

This spell is a variation of:<br>[Kereska's Favour](kereskas-favour.md)

## Notes

- The version of Chain Lightning granted by this spell can still be used with [Metamagic: Twinned Spell](../../features/passive/metamagic-twinned-spell.md) even though the normal version no longer can.
- The in-game tooltip says this effect grants 1 Lightning Charge, but it actually grants 2.
- This is the only variant of [Kereska's Favour](kereskas-favour.md) that grants a 6th level spell. All other spells granted are cast at 5th level at most.

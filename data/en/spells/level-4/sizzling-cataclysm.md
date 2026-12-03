---
id: sizzling-cataclysm
title_en: Sizzling Cataclysm
section: spells/level-4
source_url: https://bg3.wiki/wiki/Sizzling_Cataclysm
source_revision: 445731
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
- Shout_MAG_TheChromatic_AcidAttunement
properties:
  Cost: Action
  Details:
  - 'Range: Self'
  - 'Recharge: Short rest'
---

# Sizzling Cataclysm

**Sizzling Cataclysm** is a [level 4 evocation spell](../spells.md). It is a variant of [Kereska's Favour](kereskas-favour.md) that allows its caster to imbue themselves with the power of acid and unlock resistances and spells associated with it. It is granted by [Markoheshkir](../../equipment/weapons/markoheshkir.md).

## Description

Embrace Kereska's acid to gain [resistance](../../core-rules/resistances.md) to [Acid](../../core-rules/damage-types/acid.md) damage. Your acid spells deal additional [Acid](../../core-rules/damage-types/acid.md) damage equal to your [proficiency bonus](../../core-rules/proficiency.md).

When you deal spell damage, possibly inflict 3*[See Notes]* turns of [Noxious Fumes](../../conditions/noxious-fumes-acid-condition.md) upon the target. While attuned to Kereska's acid you can cast [Melf's Acid Arrow](../level-2/melfs-acid-arrow.md) and [Hunger of Hadar](../level-3/hunger-of-hadar.md) once each per [short rest](../../core-rules/resting.md).

- **[Melf's Acid Arrow](../level-2/melfs-acid-arrow.md) (Action)**: Cast as a level 5 spell (Recharge: [Short rest](../../core-rules/resting.md).)

- **[Hunger of Hadar](../level-3/hunger-of-hadar.md) (Action)**: Cast as a level 5 spell (Recharge: [Short rest](../../core-rules/resting.md).)

## Properties

- **Cost**: [Action](../../core-rules/resources.md)
- **Details**
  - Range: Self
  - Recharge: [Short rest](../../core-rules/resting.md)

Can cast [Melf's Acid Arrow](../level-2/melfs-acid-arrow.md) and [Hunger of Hadar](../level-3/hunger-of-hadar.md) once each per [Short Rest](../../core-rules/resting.md).

## At higher levels

Casting this spell at a higher level grants no additional benefit.

## Technical details

UID

`Shout_MAG_TheChromatic_AcidAttunement`

Spell flags

[HasSomaticComponent](../technical/hassomaticcomponent-spell-flag.md), [HasVerbalComponent](../technical/hasverbalcomponent-spell-flag.md), [IsSpell](../technical/isspell-spell-flag.md)

## Condition: Adrip with Kereska's Acid

**[Adrip with Kereska's Acid](../../conditions/adrip-with-kereskas-acid.md)**

Duration: Until [long rest](../../core-rules/resting.md)

- Affected entity has [resistance](../../core-rules/resistances.md) to [Acid](../../core-rules/damage-types/acid.md) damage.
- Its acid spells deal additional damage equal to its [proficiency bonus](../../core-rules/proficiency.md).
- When it deals spell damage, it possibly inflict 3 turns of [Noxious Fumes](../../conditions/noxious-fumes-acid-condition.md) upon the target.
- While attuned to Kereska's acid it can cast [Melf's Acid Arrow](../level-2/melfs-acid-arrow.md) and [Hunger of Hadar](../level-3/hunger-of-hadar.md) at 5th level once per short rest.

## How to learn

Granted by items:

- [Markoheshkir](../../equipment/weapons/markoheshkir.md)

This spell is a variation of:<br>[Kereska's Favour](kereskas-favour.md)

## Notes

- The in-game tooltip for this spell says its effect inflicts Noxious Fumes for 1 turn, but it actually inflicts it for 3 turns. It also requires a [DC](../../core-rules/dice-rolls.md) 13 [Dexterity](../../core-rules/abilities/dexterity.md) [Saving Throw](../../core-rules/saving-throws.md) to apply the condition.
- Possibly applying Noxious Fumes can only occur once per attack. A spell hitting multiple targets will still only make a single saving throw for one of the targets to apply the condition.
- This is the only variant of [Kereska's Favour](kereskas-favour.md) that requires a saving throw to inflict its condition. The ice, thunder, and poison variants all apply their respective conditions without a saving throw.
- The version of [Melf's Acid Arrow](../level-2/melfs-acid-arrow.md) granted by this spell matches the damage of a level 5 upcasted version (7d4 [Acid](../../core-rules/damage-types/acid.md) + 5d4 [Acid](../../core-rules/damage-types/acid.md) delayed), but it only counts as a level 2 spell.

---
id: deadlier-than-arsenic
title_en: Deadlier than Arsenic
section: spells/level-4
source_url: https://bg3.wiki/wiki/Deadlier_than_Arsenic
source_revision: 343542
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
- Shout_MAG_TheChromatic_PoisonAttunement
properties:
  Cost: Action
  Details:
  - 'Range: Self'
  - 'Recharge: Short rest'
---

# Deadlier than Arsenic

**Deadlier than Arsenic** is a [level 4 evocation spell](../spells.md). It is a variant of [Kereska's Favour](kereskas-favour.md) that allows its caster to imbue themselves with the power of poison and unlock resistances and spells associated with it. It is granted by [Markoheshkir](../../equipment/weapons/markoheshkir.md).

## Description

Embrace Kereska's poison to gain [resistance](../../core-rules/resistances.md) to [Poison](../../core-rules/damage-types/poison.md) damage. Your poison spells deal additional [Poison](../../core-rules/damage-types/poison.md) damage equal to your [proficiency bonus](../../core-rules/proficiency.md).

When you deal spell damage, inflict 2 turns*[See Notes]* of [Poisoned](../../conditions/poisoned.md) upon the target. While attuned to Kereska's poison you can cast [Cloudkill](../level-5/cloudkill.md) and [Ray of Sickness](../level-1/ray-of-sickness.md) once each per [short rest](../../core-rules/resting.md).

- **[Cloudkill](../level-5/cloudkill.md) (Action)**: Cast as a level 5 spell (Recharge: [Short rest](../../core-rules/resting.md).)

- **[Ray of Sickness](../level-1/ray-of-sickness.md) (Action)**: Cast as a level 5 spell (Recharge: [Short rest](../../core-rules/resting.md).)

## Properties

- **Cost**: [Action](../../core-rules/resources.md)
- **Details**
  - Range: Self
  - Recharge: [Short rest](../../core-rules/resting.md)

## At higher levels

Casting this spell at a higher level grants no additional benefit.

## Technical details

UID

`Shout_MAG_TheChromatic_PoisonAttunement`

Spell flags

[HasSomaticComponent](../technical/hassomaticcomponent-spell-flag.md), [HasVerbalComponent](../technical/hasverbalcomponent-spell-flag.md), [IsSpell](../technical/isspell-spell-flag.md)

## Condition: Vessel for Kereska's Poison

**[Vessel for Kereska's Poison](../../conditions/vessel-for-kereskas-poison.md)**

Duration: Until [long rest](../../core-rules/resting.md)

- Affected entity has [resistance](../../core-rules/resistances.md) to [Poison](../../core-rules/damage-types/poison.md) damage.
- Its poison spells deal additional damage equal to its [proficiency bonus](../../core-rules/proficiency.md).
- When it deals spell damage, it inflicts 2 turns of [Poisoned](../../conditions/poisoned.md) upon the target.
- While attuned to Kereska's poison, it can cast [Cloudkill](../level-5/cloudkill.md) and [Ray of Sickness](../level-1/ray-of-sickness.md) at 5th level once per short rest.

## How to learn

Granted by items:

- [Markoheshkir](../../equipment/weapons/markoheshkir.md)

This spell is a variation of:<br>[Kereska's Favour](kereskas-favour.md)

## Notes

- The in-game tooltip says this effect inflicts Poisoned for 1 turn, but it actually inflicts it for 2 turns.
- Applying Poisoned can only occur once per attack. A spell hitting multiple targets like [Cloudkill](../level-5/cloudkill.md) will only apply the condition to a single target.
- The version of [Ray of Sickness](../level-1/ray-of-sickness.md) granted by this spell matches the damage of a level 5 upcasted version (6d8 [Poison](../../core-rules/damage-types/poison.md)), but it only counts as a level 1 spell.

---
id: cloudkill
title_en: Cloudkill
section: spells/level-5
source_url: https://bg3.wiki/wiki/Cloudkill
source_revision: 411701
source_lastmod: '2026-11-28T13:23:53Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Spells
- Level 5 Spells
- Conjuration spells
- Spells that gain benefits at higher levels
- Spells that can be transcribed
- Actions
- Sources of Poison damage
- Bugs
- Recastable spells
uids:
- Target_Cloudkill
properties:
  Cost: Action + Level 5 Spell Slot
  'Damage: 5~40': 5d8 Poison (Constitution Saving Throw to halve)
  Details:
  - 'Range: 18 m (60 ft)'
  - 'Creates Area: Cloudkill'
  - Concentration
---

# Cloudkill

**Cloudkill** is a [level 5 conjuration spell](../spells.md). It conjures a moveable cloud which damages and obscures everything it envelops.

## Description

Craft a large cloud that inflicts 5d8 [Poison](../../core-rules/damage-types/poison.md) damage per turn. You can reposition the cloud every turn.

The cloud Heavily Obscures everything within it.

## Properties

- **Cost**: [Action](../../core-rules/resources.md) + [Level 5 Spell Slot](../spells.md)
- **Damage: 5~40**: 5d8 [Poison](../../core-rules/damage-types/poison.md) ([Constitution](../../core-rules/abilities/constitution.md) [Saving Throw](../../core-rules/saving-throws.md) to halve)
- **Details**
  - Range: 18 m (60 ft)
  - Creates Area: Cloudkill
  - [Concentration](../../core-rules/concentration.md)

## At higher levels

[Upcasting](../../core-rules/upcasting.md): Casting this spell at a higher level deals an extra 1d8 [Poison](../../core-rules/damage-types/poison.md) damage for each spell slot level above 5th.

## Technical details

UID

`Target_Cloudkill`

Spell flags

[HasHighGroundRangeExtension](https://bg3.wiki/wiki/HasHighGroundRangeExtension_(spell_flag)), [HasSomaticComponent](https://bg3.wiki/wiki/HasSomaticComponent_(spell_flag)), [HasVerbalComponent](https://bg3.wiki/wiki/HasVerbalComponent_(spell_flag)), [IsConcentration](https://bg3.wiki/wiki/IsConcentration_(spell_flag)), [IsHarmful](https://bg3.wiki/wiki/IsHarmful_(spell_flag)), [IsSpell](https://bg3.wiki/wiki/IsSpell_(spell_flag)), [RangeIgnoreVerticalThreshold](https://bg3.wiki/wiki/RangeIgnoreVerticalThreshold_(spell_flag))

## Area: Cloudkill

**[Cloudkill](https://bg3.wiki/wiki/Cloudkill_(cloud))**Duration: 10 turnsAoE: 6 m (20 ft) Radius Creatures who remain in the cloud take heavy poison damage. The cloud also heavily obscures what's in it. Type: [Cloud](../../core-rules/areas.md) Condition: Cloudkill **[Cloudkill](https://bg3.wiki/wiki/Cloudkill_(condition))**Duration: Whilst on surface • While it remains in the cloud, affected entity takes 5d8 [Poison](../../core-rules/damage-types/poison.md) damage every turn.

## How to learn

Classes:

- Class level 9: [Sorcerer](../../classes/sorcerer.md), [Wizard](../../classes/wizard.md), [Circle of the Spores](../../classes/subclasses/circle-of-the-spores.md) (Circle Spell), [Circle of the Land](../../classes/subclasses/circle-of-the-land.md) (Swamp and Underdark), and [Death Domain](../../classes/subclasses/death-domain.md) (Domain Spell)

Granted by items:

- [Markoheshkir](../../equipment/weapons/markoheshkir.md) (Recharge: [Short rest](../../core-rules/resting.md))

Other ways to learn:

- [Wizards](../../classes/wizard.md) with a [Level 5 Spell Slot](../spells.md) can [transcribe](../../core-rules/transcribing-scrolls.md) a [Scroll of Cloudkill](https://bg3.wiki/wiki/Scroll_of_Cloudkill) to their spellbooks.

## Notes

- Characters under the effects of [Thoroughly Stuffed](../../conditions/thoroughly-stuffed.md), [Poison Resistance](https://bg3.wiki/wiki/Poison_Resistance), [Nature's Ward](../../features/passive/natures-ward.md), or [Purity of Body](../../features/passive/purity-of-body.md) are immune to this spell's damage.
- **Cloudkill** can be recast without spending another spell slot, as long as [Concentration](../../core-rules/concentration.md) is not broken, effectively 'moving' the cloud area. This recast is treated as a *granted* spell, which uses the spellcasting modifier of the most recently acquired spellcasting class rather than the modifier used for the initial casting of Cloudkill. This can result in an unexpectedly low spell save DC.
- When recast, Cloudkill has a shorter range of 9 m (30 ft).

## Bugs

- If upcast to level 6, Cloudkill creates an invisible cloud due to the surface lacking an attached particle effect.
  - NPCs will not automatically leave this cloud, as its surface ID is missing from character `PathInfluence`.
- The cloud lasts for 10 turns starting from the last time it was recast instead of starting from the initial cast. This often leads to a situation where the caster no longer has the ability to recast Cloudkill, but both the Concentration effect and the cloud persist for longer than they would otherwise be expected to.

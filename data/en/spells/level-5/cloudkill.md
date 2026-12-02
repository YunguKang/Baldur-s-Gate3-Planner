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

**Cloudkill** is a [level 5 conjuration spell](https://bg3.wiki/wiki/Spells). It conjures a moveable cloud which damages and obscures everything it envelops.

## Description

Craft a large cloud that inflicts 5d8 [Poison](https://bg3.wiki/wiki/Poison) damage per turn. You can reposition the cloud every turn.

The cloud Heavily Obscures everything within it.

## Properties

- **Cost**: [Action](https://bg3.wiki/wiki/Resources#Action) + [Level 5 Spell Slot](https://bg3.wiki/wiki/Spells#Spell_slots)
- **Damage: 5~40**: 5d8 [Poison](https://bg3.wiki/wiki/Poison) ([Constitution](https://bg3.wiki/wiki/Constitution) [Saving Throw](https://bg3.wiki/wiki/Saving_Throw) to halve)
- **Details**
  - Range: 18 m (60 ft)
  - Creates Area: Cloudkill
  - [Concentration](https://bg3.wiki/wiki/Concentration)

## At higher levels

[Upcasting](https://bg3.wiki/wiki/Upcasting): Casting this spell at a higher level deals an extra 1d8 [Poison](https://bg3.wiki/wiki/Poison) damage for each spell slot level above 5th.

## Technical details

UID

`Target_Cloudkill`

Spell flags

[HasHighGroundRangeExtension](https://bg3.wiki/wiki/HasHighGroundRangeExtension_(spell_flag)), [HasSomaticComponent](https://bg3.wiki/wiki/HasSomaticComponent_(spell_flag)), [HasVerbalComponent](https://bg3.wiki/wiki/HasVerbalComponent_(spell_flag)), [IsConcentration](https://bg3.wiki/wiki/IsConcentration_(spell_flag)), [IsHarmful](https://bg3.wiki/wiki/IsHarmful_(spell_flag)), [IsSpell](https://bg3.wiki/wiki/IsSpell_(spell_flag)), [RangeIgnoreVerticalThreshold](https://bg3.wiki/wiki/RangeIgnoreVerticalThreshold_(spell_flag))

## Area: Cloudkill

**[Cloudkill](https://bg3.wiki/wiki/Cloudkill_(cloud))**Duration: 10 turnsAoE: 6 m (20 ft) Radius Creatures who remain in the cloud take heavy poison damage. The cloud also heavily obscures what's in it. Type: [Cloud](https://bg3.wiki/wiki/Area#Cloud) Condition: Cloudkill **[Cloudkill](https://bg3.wiki/wiki/Cloudkill_(condition))**Duration: Whilst on surface • While it remains in the cloud, affected entity takes 5d8 [Poison](https://bg3.wiki/wiki/Poison) damage every turn.

## How to learn

Classes:

- Class level 9: [Sorcerer](https://bg3.wiki/wiki/Sorcerer), [Wizard](https://bg3.wiki/wiki/Wizard), [Circle of the Spores](https://bg3.wiki/wiki/Circle_of_the_Spores) (Circle Spell), [Circle of the Land](https://bg3.wiki/wiki/Circle_of_the_Land) (Swamp and Underdark), and [Death Domain](https://bg3.wiki/wiki/Death_Domain) (Domain Spell)

Granted by items:

- [Markoheshkir](https://bg3.wiki/wiki/Markoheshkir) (Recharge: [Short rest](https://bg3.wiki/wiki/Short_rest))

Other ways to learn:

- [Wizards](https://bg3.wiki/wiki/Wizard) with a [Level 5 Spell Slot](https://bg3.wiki/wiki/Spells#Spell_slots) can [transcribe](https://bg3.wiki/wiki/Transcribing_scrolls) a [Scroll of Cloudkill](https://bg3.wiki/wiki/Scroll_of_Cloudkill) to their spellbooks.

## Notes

- Characters under the effects of [Thoroughly Stuffed](https://bg3.wiki/wiki/Thoroughly_Stuffed), [Poison Resistance](https://bg3.wiki/wiki/Poison_Resistance), [Nature's Ward](https://bg3.wiki/wiki/Nature%27s_Ward), or [Purity of Body](https://bg3.wiki/wiki/Purity_of_Body) are immune to this spell's damage.
- **Cloudkill** can be recast without spending another spell slot, as long as [Concentration](https://bg3.wiki/wiki/Concentration) is not broken, effectively 'moving' the cloud area. This recast is treated as a *granted* spell, which uses the spellcasting modifier of the most recently acquired spellcasting class rather than the modifier used for the initial casting of Cloudkill. This can result in an unexpectedly low spell save DC.
- When recast, Cloudkill has a shorter range of 9 m (30 ft).

## Bugs

- If upcast to level 6, Cloudkill creates an invisible cloud due to the surface lacking an attached particle effect.
  - NPCs will not automatically leave this cloud, as its surface ID is missing from character `PathInfluence`.
- The cloud lasts for 10 turns starting from the last time it was recast instead of starting from the initial cast. This often leads to a situation where the caster no longer has the ability to recast Cloudkill, but both the Concentration effect and the cloud persist for longer than they would otherwise be expected to.

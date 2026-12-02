---
id: bolstering-magic-level-1-spell-slot
title_en: 'Bolstering Magic: Level 1 Spell Slot'
section: features/actions
source_url: https://bg3.wiki/wiki/Bolstering_Magic:_Level_1_Spell_Slot
source_revision: 439215
source_lastmod: '2026-11-28T13:25:08Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Class actions
- Actions
- Bugs
- Resource replenishing actions
uids:
- Target_BolsteringMagic_SpellSlot1
properties:
  Cost: Action
  Details:
  - 'Melee: 1.5 m (5 ft)'
  - 'Recharge: Long rest'
---

# Bolstering Magic: Level 1 Spell Slot

**Bolstering Magic: Level 1 Spell Slot** is a [Wild Magic barbarian](https://bg3.wiki/wiki/Wild_Magic_(barbarian_subclass)) class action. This ability recovers a level 1 [spell slot](https://bg3.wiki/wiki/Spell_slot) for you or an ally, once per long rest.

## Description

You or an ally recover a [Level 1 Spell Slot](https://bg3.wiki/wiki/Spells#Spell_slots).

## Properties

- **Cost**: [Action](https://bg3.wiki/wiki/Resources#Action)
- **Details**
  - Melee: 1.5 m (5 ft)
  - Recharge: [Long rest](https://bg3.wiki/wiki/Long_rest)

## Technical details

UID

`Target_BolsteringMagic_SpellSlot1`

Spell flags

[HasSomaticComponent](https://bg3.wiki/wiki/HasSomaticComponent_(spell_flag)), [IsMelee](https://bg3.wiki/wiki/IsMelee_(spell_flag))

## How to learn

Classes:

- Class level 6: [Wild Magic (barbarian subclass)](https://bg3.wiki/wiki/Wild_Magic_(barbarian_subclass))

## Notes

- If the target has both level 1 Warlock spell slots and normal level 1 spell slots, this action will prioritise restoring the normal spell slot first. It will not restore both simultaneously.

## Bugs

- This ability cannot restore spell slots to a [druid](https://bg3.wiki/wiki/Druid) because that class is erroneously not given the technical passive `UnlockedSpellSlotLevel1`. The absence of this passive feature has no other impact on the druid's spellcasting ability, however. This only applies to first level slots so [Bolstering Magic: Level 2 Spell Slot](https://bg3.wiki/wiki/Bolstering_Magic:_Level_2_Spell_Slot) and [Bolstering Magic: Level 3 Spell Slot](https://bg3.wiki/wiki/Bolstering_Magic:_Level_3_Spell_Slot) should work properly.

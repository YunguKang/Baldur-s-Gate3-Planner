---
id: create-or-destroy-water
title_en: Create or Destroy Water
section: spells/level-1
source_url: https://bg3.wiki/wiki/Create_or_Destroy_Water
source_revision: 380463
source_lastmod: '2026-11-28T13:21:54Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Spells
- Level 1 Spells
- Transmutation spells
- Spells that gain benefits at higher levels
- Actions
uids:
- Target_CreateDestroyWater
properties:
  Cost: Action + Level 1 Spell Slot
  Details:
  - 'Range: 9 m (30 ft)'
  - 'AoE: 4 m (13 ft) Radius'
---

# Create or Destroy Water

**Create or Destroy Water** is a [level 1 transmutation spell](../spells.md). It allows spellcasters to conjure or destroy an area of water (or water-like surfaces).

## Description

Choose to call forth rain or destroy a water-based surface.

## Properties

- **Cost**: [Action](../../core-rules/resources.md) + [Level 1 Spell Slot](../spells.md)
- **Details**
  - Range: 9 m (30 ft)
  - AoE: 4 m (13 ft) Radius

## At higher levels

[Upcasting](../../core-rules/upcasting.md): When the spell is cast a 2nd Level or higher, the area in which the caster can create or destroy water increases by 2 m (7 ft) for each spell slot level above 1st.

## Technical details

UID

`Target_CreateDestroyWater`

Spell flags

[HasSomaticComponent](https://bg3.wiki/wiki/HasSomaticComponent_(spell_flag)), [HasVerbalComponent](https://bg3.wiki/wiki/HasVerbalComponent_(spell_flag)), [IsLinkedSpellContainer](https://bg3.wiki/wiki/IsLinkedSpellContainer_(spell_flag)), [IsSpell](https://bg3.wiki/wiki/IsSpell_(spell_flag))

## Variants

- [Create Water](create-water.md)
- [Destroy Water](https://bg3.wiki/wiki/Destroy_Water)

## How to learn

Classes:

- Class level 1: [Cleric](../../classes/cleric.md) and [Druid](../../classes/druid.md)
- Class level 2: [Conjuration School](../../classes/subclasses/conjuration-school.md) ([Minor Conjuration](../../features/actions/minor-conjuration-create-water.md))
- Class level 6: [Storm Sorcery](../../classes/subclasses/storm-sorcery.md) (Storm Spell)

Granted by feats: [Magic Initiate: Cleric](../../features/passive/magic-initiate-cleric.md) and [Magic Initiate: Druid](../../features/passive/magic-initiate-druid.md)

Granted by items:

- [Rain Dancer](../../equipment/weapons/rain-dancer.md) (Recharge: [Short rest](../../core-rules/resting.md))
- [Wavemother's Robe](../../equipment/armour/wavemothers-robe.md) (Recharge: [Short rest](../../core-rules/resting.md))

## Notes

- Create water applies the [Wet](../../conditions/wet.md) condition: Vulnerability to [Cold](../../core-rules/damage-types/cold.md) and [Lightning](../../core-rules/damage-types/lightning.md) damage (double damage).
- Lightning Spells cast on water causes the [Shocked](../../conditions/shocked.md) condition: Removing their reaction and having a chance to stun.
- Electrified Water + a Fire Spell causes [Electrified Steam](https://bg3.wiki/wiki/Electrified_Steam), which resets the Shocked and Wet conditions.
- A Cold spell freezes the water/mist and creates an [Ice](../../core-rules/surfaces/ice.md) surface, causing Difficult Terrain (half Movement Speed) and may cause creatures in the area to fall [Prone](../../conditions/prone.md) unless succeeding a DEX Save. (e.g. Create Water + [Glyph of Warding](../level-3/glyph-of-warding.md)).
- [Conjuration School](../../classes/subclasses/conjuration-school.md) [Wizards](../../classes/wizard.md) only receive the [Create Water](create-water.md) variant of the spell, which can only be cast once per [Short Rest](../../core-rules/resting.md) and does not consume a spell slot.
- [Rain Dancer](../../equipment/weapons/rain-dancer.md) only grants the [Create Water](create-water.md) variant of the spell.
- A character can only have *one* version of Create or Destroy Water at a time, even if gained from multiple sources.
- A hidden character that is out-of-combat can cast the [Create Water](create-water.md) version of this spell on in-combat characters without using an action. While casting the spell unhides them and likely forces them into combat, the character who created this water will still have an action to use in the first turn of combat, as though they had not cast a spell. This is true even in [Honour](../../core-rules/difficulty.md) Mode.
- The incantations for Create Water are **Pluo** (*"Rain"*) and **Aqua pura** (*"Pure water"*). The incantations for Destroy Water are **Aresce** (*"Become dry"*) and **Ares decimos** (*"Ten times drier"*).

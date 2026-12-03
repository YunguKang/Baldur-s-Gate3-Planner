---
id: fog-cloud
title_en: Fog Cloud
section: spells/level-1
source_url: https://bg3.wiki/wiki/Fog_Cloud
source_revision: 414609
source_lastmod: '2026-11-28T13:21:57Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Spells
- Level 1 Spells
- Conjuration spells
- Spells that gain benefits at higher levels
- Spells that can be transcribed
- Actions
- Bugs
uids:
- Target_FogCloud
properties:
  Cost: Action + Level 1 Spell Slot
  Details:
  - 'Range: 18 m (60 ft)'
  - 'AoE: 4.5 m (15 ft) Radius'
  - 'Creates Area: Fog'
  - Concentration
---

# Fog Cloud

**Fog Cloud** is a [level 1 conjuration spell](../spells.md). It allows spellcasters to summon a sphere of [Fog](../../core-rules/surfaces/fog.md) on an area in range and heavily obscure the area. Creatures within the area are Blinded.

## Description

Create a cloud of dense fog to [Heavily Obscure](../../conditions/heavily-obscured.md) and [Blind](../../conditions/blinded.md) creatures within.

## Properties

- **Cost**: [Action](../../core-rules/resources.md) + [Level 1 Spell Slot](../spells.md)
- **Details**
  - Range: 18 m (60 ft)
  - AoE: 4.5 m (15 ft) Radius
  - Creates Area: Fog
  - [Concentration](../../core-rules/concentration.md)

## At higher levels

[Upcasting](../../core-rules/upcasting.md): When this spell is cast at 2nd level or higher, its area of effect increases by 2 m (7 ft) for each spell slot level above 1st.

## Technical details

UID

`Target_FogCloud`

Spell flags

[HasHighGroundRangeExtension](../technical/hashighgroundrangeextension-spell-flag.md), [HasSomaticComponent](../technical/hassomaticcomponent-spell-flag.md), [HasVerbalComponent](../technical/hasverbalcomponent-spell-flag.md), [IsConcentration](../technical/isconcentration-spell-flag.md), [IsSpell](../technical/isspell-spell-flag.md), [RangeIgnoreVerticalThreshold](../technical/rangeignoreverticalthreshold-spell-flag.md)

## Area: Fog

**[Fog](../../core-rules/surfaces/fog.md)**Duration: 10 turnsAoE: 4.5 m (15 ft) Radius Heavily Obscures and Blinds creatures within. Type: [Cloud](../../core-rules/areas.md) Condition: Blinded **[Blinded](../../conditions/blinded.md)**Duration: Whilst on surface • Has [Disadvantage](../../core-rules/advantage.md) on [Attack Rolls](../../core-rules/attacks.md). Range of attacks and spells reduced to 3 m (10 ft).<br>• Attack Rolls against Blinded creatures have [Advantage](../../core-rules/advantage.md).

## How to learn

Classes:

- Class level 1: [Druid](../../classes/druid.md), [Sorcerer](../../classes/sorcerer.md), [Wizard](../../classes/wizard.md), [Tempest Domain](../../classes/subclasses/tempest-domain.md) (Domain Spell), and [Draconic Bloodline](../../classes/subclasses/draconic-bloodline.md) (Bronze/Lightning Ancestry)
- Class level 2: [Ranger](../../classes/ranger.md)
- Class level 3: [Arcane Trickster](../../classes/subclasses/arcane-trickster.md) and [Eldritch Knight](../../classes/subclasses/eldritch-knight.md)

Granted by features:

- [Magic Initiate: Druid](../../features/passive/magic-initiate-druid.md)
- [Magic Initiate: Sorcerer](../../features/passive/magic-initiate-sorcerer.md)
- [Magic Initiate: Wizard](../../features/passive/magic-initiate-wizard.md)

Granted by items:

- [Hammergrim Mist Amulet](../../equipment/amulets/hammergrim-mist-amulet.md)

Other ways to learn:

- [Wizards](../../classes/wizard.md) can [transcribe](../../core-rules/transcribing-scrolls.md) a [Scroll of Fog Cloud](../../items/consumables/scroll-of-fog-cloud.md) to their spellbooks.

## Notes

- The incantation for Fog Cloud is **Voco Nubes**, Latin for *"I call/summon smoke"*.

## Bugs

- The radius of Fog Cloud does not consistently increase by 2 m (7 ft) for each spell slot level cast above the 1st. Instead, the following occurs:
  - AoE: 4.5 m (15 ft) Radius using a [Level 1 Spell Slot](../spells.md) (wrongly displayed as AoE: 4.0 m (13 ft) Radius)
  - AoE: 6 m (20 ft) Radius using a [Level 2 Spell Slot](../spells.md)
  - AoE: 8 m (27 ft) Radius using a [Level 3 Spell Slot](../spells.md)
  - AoE: 10 m (33 ft) Radius using a [Level 4 Spell Slot](../spells.md)
  - AoE: 10.5 m (35 ft) Radius using a [Level 5 Spell Slot](../spells.md) (wrongly displayed as AoE: 12.0 m (40 ft) Radius)
  - AoE: 12 m (40 ft) Radius using a [Level 6 Spell Slot](../spells.md) (wrongly displayed as AoE: 14.0 m (47 ft) Radius)

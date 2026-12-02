---
id: sleet-storm
title_en: Sleet Storm
section: spells/level-3
source_url: https://bg3.wiki/wiki/Sleet_Storm
source_revision: 439857
source_lastmod: '2026-11-28T13:23:21Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Spells
- Level 3 Spells
- Conjuration spells
- Spells that can be transcribed
- Constitution saving throws
- Actions
uids:
- Target_SleetStorm
properties:
  Cost: Action + Level 3 Spell Slot
  Details:
  - CON Save
  - 'Range: 18 m (60 ft)'
  - 'Creates Area: Sleet Storm'
  - Concentration
---

# Sleet Storm

**Sleet Storm** is a [level 3 conjuration spell](../spells.md). It allows spellcasters to call forth a storm that douses fire, creates an icy surface, and disrupts the [concentration](../../core-rules/concentration.md) of spellcasters.

## Description

Call forth a storm that douses fire, creates an [Ice](../../core-rules/surfaces/ice.md) surface, and forces spellcasters to succeed at a [Concentration](../../core-rules/concentration.md) [Saving Throw](../../core-rules/saving-throws.md) in order to maintain Concentration.

Ice is a surface that is considered [Difficult Terrain](../../conditions/difficult-terrain.md). Creatures moving through it have their [Movement Speed](../../core-rules/resources.md) halved, and will fall [Prone](../../conditions/prone.md) on a failed [Dexterity](../../core-rules/abilities/dexterity.md) [Saving Throw](../../core-rules/saving-throws.md).

## Properties

- **Cost**: [Action](../../core-rules/resources.md) + [Level 3 Spell Slot](../spells.md)
- **Details**
  - [CON](../../core-rules/abilities/constitution.md) [Save](../../core-rules/saving-throws.md)
  - Range: 18 m (60 ft)
  - Creates Area: Sleet Storm
  - [Concentration](../../core-rules/concentration.md)

## At higher levels

Casting this spell at a higher level grants no additional benefit.

## Technical details

UID

`Target_SleetStorm`

Spell flags

[HasSomaticComponent](https://bg3.wiki/wiki/HasSomaticComponent_(spell_flag)), [HasVerbalComponent](https://bg3.wiki/wiki/HasVerbalComponent_(spell_flag)), [IsConcentration](https://bg3.wiki/wiki/IsConcentration_(spell_flag)), [IsSpell](https://bg3.wiki/wiki/IsSpell_(spell_flag))

## Area: Sleet Storm

**[Sleet Storm](https://bg3.wiki/wiki/Sleet_Storm_(area))**Duration: 10 turnsAoE: 9 m (30 ft) Radius A magical storm of snow, hail, and rain. Type: [Summoned](../../core-rules/areas.md)

## How to learn

Classes:

- Class level 5: [Druid](../../classes/druid.md), [Sorcerer](../../classes/sorcerer.md), [Wizard](../../classes/wizard.md), [Nature Domain](../../classes/subclasses/nature-domain.md) (Domain Spell), [Tempest Domain](../../classes/subclasses/tempest-domain.md) (Domain Spell), and [Circle of the Land](../../classes/subclasses/circle-of-the-land.md) (Arctic or Coast)
- Class level 6: [Storm Sorcery](../../classes/subclasses/storm-sorcery.md) and [College of Lore](../../classes/subclasses/college-of-lore.md) (via [Magical Secrets](../../features/other/magical-secrets.md))
- Class level 10: [Bard](../../classes/bard.md) (via [Magical Secrets](../../features/other/magical-secrets.md))

Other ways to learn:

- [Wizards](../../classes/wizard.md) with a [Level 3 Spell Slot](../spells.md) can [transcribe](../../core-rules/transcribing-scrolls.md) a [Scroll of Sleet Storm](https://bg3.wiki/wiki/Scroll_of_Sleet_Storm) to their spellbooks.

## Notes

- Any [Fire](../../core-rules/damage-types/fire.md) damage dealt to creatures on the surface melts the [Ice](../../core-rules/surfaces/ice.md) into [Water](../../core-rules/surfaces/water-surface.md). If the caster continues to concentrate, the ice surface forms again after the caster's turn and before the turn of the following creature in turn order.
- The DC of the saving throw to break Concentration uses the spellcasting modifier of the most recently acquired spellcasting class rather than the spellcasting modifier that was used for the initial casting of Sleet Storm.
- The incantation for Sleet Storm is **Impero Tibi**, Latin for *"I command you"*.
- Casting Sleet Storm does not break [Sanctuary](https://bg3.wiki/wiki/Sanctuary_(condition)).

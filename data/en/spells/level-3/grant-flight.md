---
id: grant-flight
title_en: Grant Flight
section: spells/level-3
source_url: https://bg3.wiki/wiki/Grant_Flight
source_revision: 419086
source_lastmod: '2026-11-28T13:24:18Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Spells
- Level 3 Spells
- Transmutation spells
- Spells that gain benefits at higher levels
- Spells that can be transcribed
- Actions
- Bugs
uids:
- Target_Fly
properties:
  Cost: Action + Level 3 Spell Slot
  Details:
  - 'Melee: 1.5 m (5 ft)'
  - Concentration
---

# Grant Flight

> See also: [Fly (disambiguation)](https://bg3.wiki/wiki/Fly_(disambiguation))

**Grant Flight** is a [level 3 transmutation spell](../spells.md). It allows spellcasters to grant a creature they touch the ability to fly.

## Description

Bestow the ability to [Fly](https://bg3.wiki/wiki/Flight) upon yourself or an ally.

## Properties

- **Cost**: [Action](../../core-rules/resources.md) + [Level 3 Spell Slot](../spells.md)
- **Details**
  - Melee: 1.5 m (5 ft)
  - [Concentration](../../core-rules/concentration.md)

## At higher levels

[Upcasting](../../core-rules/upcasting.md): Affects an additional target for each spell slot level above 3rd.

## Technical details

UID

`Target_Fly`

Spell flags

[HasSomaticComponent](https://bg3.wiki/wiki/HasSomaticComponent_(spell_flag)), [HasVerbalComponent](https://bg3.wiki/wiki/HasVerbalComponent_(spell_flag)), [IsConcentration](https://bg3.wiki/wiki/IsConcentration_(spell_flag)), [IsMelee](https://bg3.wiki/wiki/IsMelee_(spell_flag)), [IsSpell](https://bg3.wiki/wiki/IsSpell_(spell_flag))

## Condition: Flight

**[Flight](https://bg3.wiki/wiki/Flight)**

Duration: 10 turns

- Fly up to target position, up to 18 m (60 ft) each turn using your [Movement Speed](../../core-rules/resources.md).

## How to learn

Classes:

- Class level 5: [Sorcerer](../../classes/sorcerer.md), [Warlock](../../classes/warlock.md), [Wizard](../../classes/wizard.md), and [Circle of the Land](../../classes/subclasses/circle-of-the-land.md) (Mountain)
- Class level 6: [College of Lore](../../classes/subclasses/college-of-lore.md) (via [Magical Secrets](../../features/other/magical-secrets.md))
- Class level 10: [Bard](../../classes/bard.md) (via [Magical Secrets](../../features/other/magical-secrets.md))

Other ways to learn:

- [Wizards](../../classes/wizard.md) with a [Level 3 Spell Slot](../spells.md) can [transcribe](../../core-rules/transcribing-scrolls.md) a [Scroll of Fly](https://bg3.wiki/wiki/Scroll_of_Fly) to their spellbooks.

## Notes

- This spell has been renamed from **Fly**, the tabletop version's name, to distinguish it from the [Fly](../../disambiguation/fly.md) action that naturally flying creatures have.
- Affected creatures do not have true flight, and instead have to land at the end of each movement.
- The incantation for Grant Flight is **Tibi Do Penna**, Latin for *"I give you (a) feather"*.

## Bugs

- Upcast versions of this spell gain the ability to target multiple creatures, but as the spell lacks the SpellFlag `IgnorePreviouslyPickedEntities` the same creature can be selected multiple times for no additional effect.

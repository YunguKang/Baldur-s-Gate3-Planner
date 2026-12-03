---
id: seeming
title_en: Seeming
section: spells/level-5
source_url: https://bg3.wiki/wiki/Seeming
source_revision: 415267
source_lastmod: '2026-11-28T13:23:53Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Spells that last until long rest
- Spells
- Level 5 Spells
- Illusion spells
- Spells that can be transcribed
- Actions
- Bugs
uids:
- Target_Seeming
properties:
  Cost: Action + Level 5 Spell Slot
  Details:
  - 'Range: 18 m (60 ft)'
  - 'Targets: 4 party members'
---

# Seeming

**Seeming** is a [level 5 illusion spell](../spells.md). It allows spellcasters to disguise their allies.

## Description

Disguise up to 4 members of your adventuring party.

## Properties

- **Cost**: [Action](../../core-rules/resources.md) + [Level 5 Spell Slot](../spells.md)
- **Details**
  - Range: 18 m (60 ft)
  - Targets: 4 party members

## At higher levels

Casting this spell at a higher level grants no additional benefit.

## Technical details

UID

`Target_Seeming`

Spell flags

CannotTargetItems, [HasSomaticComponent](../technical/hassomaticcomponent-spell-flag.md), [HasVerbalComponent](../technical/hasverbalcomponent-spell-flag.md), [IsSpell](../technical/isspell-spell-flag.md)

## Grants:

- [Adjust Seeming](../../features/actions/adjust-seeming.md)
- [Dispel Disguise](../../features/actions/dispel-disguise.md)

## Condition: Seeming

**[Seeming](../../conditions/seeming-condition.md)**

Duration: Until [long rest](../../core-rules/resting.md)

- Appearance is entirely changed.

## How to learn

Classes:

- Class level 9: [Bard](../../classes/bard.md), [Sorcerer](../../classes/sorcerer.md), [Wizard](../../classes/wizard.md), [The Archfey](../../classes/subclasses/the-archfey.md), and [Trickery Domain](../../classes/subclasses/trickery-domain.md) (Domain Spell)

Other ways to learn:

- [Wizards](../../classes/wizard.md) with a [Level 5 Spell Slot](../spells.md) can [transcribe](../../core-rules/transcribing-scrolls.md) a [Scroll of Seeming](../../items/consumables/scroll-of-seeming.md) to their spellbooks.

## Notes

- Initial disguises are chosen at random.
- Each affected party member may then choose a new disguise a single time as an [Action](../../core-rules/resources.md).
- Disguises last until dispelled as an Action using [Dispel Disguise](../../features/actions/dispel-disguise.md).
- The disguise can be changed by using [Adjust Seeming](../../features/actions/adjust-seeming.md).
- A separate [Attitude](../../core-rules/attitude.md) score is used (and permanently maintained) with [merchants](../../core-rules/traders.md) while disguised.
- This spell may select the same creature multiple times for no additional effect.

## Bugs

- Due to a coding error, if Masc Githyanki or Masc Dwarf are randomly chosen it will cause the spell to fail.
- Due to a coding error, some reactions that would normally be blocked when [Blinded](../../conditions/technical/blinded-status-group.md) are still usable while a character is in a disguise:

- [Bulwark Rebuke](../../features/passive/rebuke-of-the-mighty.md)
- [Charm](../../features/passive/charm.md)
- [Deflect Missiles: Redirect](../../features/passive/deflect-missiles.md)
- [Fungal Infestation](../../features/actions/fungal-infestation-reaction.md)
- [Giant Killer](../../features/passive/giant-killer.md)
- [Greater Kushigo Counter](../../features/passive/greater-kushigo-counter.md)
- [Hellish Rebuke](../level-1/hellish-rebuke.md)
- [Kushigo Counter](../../features/passive/kushigo-counter.md)
- [Misty Escape](../../features/passive/misty-escape.md)
- [Polearm Master: Opportunity Attack](../../features/passive/polearm-master-opportunity-attack.md)
- [Riposte](../../features/passive/riposte-passive-feature.md)
- [Sentinel](../../features/passive/sentinel-vengeance.md)
- [Shield Blow](../../features/passive/shield-bash.md)
- [Storm's Fury](../../features/passive/storms-fury-passive-feature.md)
- [True Strike Riposte](../../features/passive/true-strike-riposte.md)
- [War Caster: Opportunity Spell](../../features/passive/war-caster-opportunity-spell.md)
- [Wrath of the Storm: Lightning](../../features/passive/wrath-of-the-storm.md)
- [Wrath of the Storm: Thunder](../../features/passive/wrath-of-the-storm.md)

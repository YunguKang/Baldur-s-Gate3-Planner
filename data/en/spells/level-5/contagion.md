---
id: contagion
title_en: Contagion
section: spells/level-5
source_url: https://bg3.wiki/wiki/Contagion
source_revision: 442467
source_lastmod: '2026-11-28T13:24:19Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Spells
- Level 5 Spells
- Necromancy spells
- Melee spell attacks
- Actions
uids:
- Target_Contagion
properties:
  Cost: Action + Level 5 Spell Slot
  Details:
  - Melee Spell Attack Roll
  - 'Melee: 1.5 m (5 ft)'
---

# Contagion

**Contagion** is a [level 5 necromancy spell](../spells.md). It allows spellcasters to infect their target with an affliction of their choosing, potentially resulting in the target contracting a disease.

## Description

Poison a target and possibly afflict them with a disease of your choice.

Once infected, the target will roll a [Constitution](../../core-rules/abilities/constitution.md) [Saving Throw](../../core-rules/saving-throws.md) each turn. If it accumulates 3 successes, it recovers. If it accumulates 3 failures, it contracts the disease chosen by the spellcaster.

## Properties

- **Cost**: [Action](../../core-rules/resources.md) + [Level 5 Spell Slot](../spells.md)
- **Details**
  - Melee Spell [Attack Roll](../../core-rules/attacks.md)
  - Melee: 1.5 m (5 ft)

## At higher levels

Casting this spell at a higher level grants no additional benefit.

## Technical details

UID

`Target_Contagion`

Spell flags

[HasSomaticComponent](../technical/hassomaticcomponent-spell-flag.md), [HasVerbalComponent](../technical/hasverbalcomponent-spell-flag.md), [IsHarmful](../technical/isharmful-spell-flag.md), [IsLinkedSpellContainer](../technical/islinkedspellcontainer-spell-flag.md), [IsMelee](../technical/ismelee-spell-flag.md), [IsSpell](../technical/isspell-spell-flag.md)

## Variants

- [Contagion: Filth Fever](contagion-filth-fever.md)
- [Contagion: Flesh Rot](contagion-flesh-rot.md)
- [Contagion: Slimy Doom](contagion-slimy-doom.md)
- [Contagion: Seizure](contagion-seizure.md)
- [Contagion: Mindfire](contagion-mindfire.md)
- [Contagion: Blinding Sickness](contagion-blinding-sickness.md)

## How to learn

Classes:

- Class level 9: [Cleric](../../classes/cleric.md), [Druid](../../classes/druid.md), [Circle of the Spores](../../classes/subclasses/circle-of-the-spores.md) (Circle Spell), [Circle of the Land](../../classes/subclasses/circle-of-the-land.md) (Arctic/Forest/Underdark), and [Death Domain](../../classes/subclasses/death-domain.md) (Domain Spell)
- Class level 10: [Bard](../../classes/bard.md) (via [Magical Secrets](../../features/other/magical-secrets.md))

## Notes

- After this spell hits, the target is only affected by the less potent Contagion Poisoned condition until it fails 3 saving throws. Then the selected variant of disease sets in and persists after a long rest, essentially forever. To remove this, heal the target with [Lesser Restoration](../level-2/lesser-restoration.md) or a [similar effect](../../conditions/technical/diseased-status-group.md).
- Casting Contagion outside of battle on any NPC is not considered an aggressive action.
  - However, missing the attack roll when casting the spell *is* considered aggressive and might turn NPCs hostile.
  - After contracting [Contagion: Mindfire](contagion-mindfire.md), NPCs turn [Hostile](../../core-rules/hostile.md) to everyone permanently which may be undesirable for key quest NPCs.
- The conditions inflicted by the different variants of the spell do not share [stack IDs](../../core-rules/conditions.md). This means a target can be affected by multiple distinct contagions at the same time.

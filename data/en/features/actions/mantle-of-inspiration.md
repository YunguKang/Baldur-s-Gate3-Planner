---
id: mantle-of-inspiration
title_en: Mantle of Inspiration
section: features/actions
source_url: https://bg3.wiki/wiki/Mantle_of_Inspiration
source_revision: 420783
source_lastmod: '2026-11-28T13:28:46Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Class actions
- Bonus actions
- Bardic Inspiration actions
- Patch 8 content
uids:
- Target_MantleOfInspiration
- Target_MantleOfInspiration_2
- Target_MantleOfInspiration_3
properties:
  Cost: Bonus Action + Bardic Inspiration
  Details:
  - 'Range: 9 m (30 ft)'
  - 'Targets: 2 allies'
---

# Mantle of Inspiration

**Mantle of Inspiration** is a [College of Glamour](../../classes/subclasses/college-of-glamour.md) bard class action that protects allies with a mantle that charms enemies that hit them.

## Description

Imbue 2 allies with your vigour and grant them 5 [temporary hit points](../../core-rules/hit-points.md). If they're hit with a melee attack, the attacker becomes [Charmed](../../conditions/charmed.md).

## Properties

- **Cost**: [Bonus Action](../../core-rules/resources.md) + [Bardic Inspiration](../other/bardic-inspiration-resource.md)
- **Details**
  - Range: 9 m (30 ft)
  - Targets: 2 allies

## At higher levels

- At level 6, Mantle of Inspiration can target 3 allies for 8 [temporary hit points](../../core-rules/hit-points.md).
- At level 10, Mantle of Inspiration can target 4 allies for 11 [temporary hit points](../../core-rules/hit-points.md).

## Technical details

UIDs

`Target_MantleOfInspiration`

`Target_MantleOfInspiration_2`

`Target_MantleOfInspiration_3`

Spell flags

[HasSomaticComponent](../../spells/technical/hassomaticcomponent-spell-flag.md), [HasVerbalComponent](../../spells/technical/hasverbalcomponent-spell-flag.md), [IgnorePreviouslyPickedEntities](../../spells/technical/ignorepreviouslypickedentities-spell-flag.md)

## Condition: Mantle of Inspiration

**[Mantle of Inspiration](../../conditions/mantle-of-inspiration-condition.md)**

Duration: Until [long rest](../../core-rules/resting.md)

- Imbued with bardic vigour and granted 5 [temporary hit points](../../core-rules/hit-points.md). If hit with a melee attack, the attacker becomes [Charmed](../../conditions/charmed.md).

## Condition: Charmed

**[Charmed](../../conditions/charmed.md)**

Duration: 1 turn

- Cannot attack the spellcaster. The spellcaster has [Advantage](../../core-rules/advantage.md) on [Charisma](../../core-rules/abilities/charisma.md) [Checks](../../core-rules/abilities.md) in dialogue.

## How to learn

Classes:

- Class level 3: [College of Glamour](../../classes/subclasses/college-of-glamour.md)

## Notes

- The charm effect does not protect against various [Multiattack](../../disambiguation/multiattack.md) abilities. It charms the attacker after the first hit of the multiattack but this does not prevent the subsequent attacks in the sequence. It works properly against enemies making multiple separate attacks through [Extra Attack](../passive/extra-attack.md) or similar effects.
- The healing effect of the [Cap of Curing](../../equipment/headwear/cap-of-curing.md) does not trigger when using this variant of Bardic Inspiration.
- Granting temporary hit points also does not count as providing healing so it does not trigger effects like [The Whispering Promise](../../equipment/rings/the-whispering-promise.md).
- This action can target Bard themselves.

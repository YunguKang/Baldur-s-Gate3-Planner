---
id: animal-friendship
title_en: Animal Friendship
section: spells/level-1
source_url: https://bg3.wiki/wiki/Animal_Friendship
source_revision: 374451
source_lastmod: '2026-11-28T13:21:52Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Spells
- Level 1 Spells
- Enchantment spells
- Spells that gain benefits at higher levels
- Wisdom saving throws
- Actions
uids:
- Target_AnimalFriendship
properties:
  Cost: Action + Level 1 Spell Slot
  Details:
  - WIS Save (Spell save DC)
  - 'Range: 18 m (60 ft)'
---

# Animal Friendship

**Animal Friendship** is a [level 1 enchantment spell](../spells.md). It charms a [beast](../../creatures/beast.md), convincing it that the caster means no harm.

## Description

Convince a beast not to attack you.

The creature must have an [Intelligence](../../core-rules/abilities/intelligence.md) of 3 or less.<br>Condition ends early if you or an ally hurts the target.<br>In higher difficulty modes, the target might become hostile when the spell ends.

## Properties

- **Cost**: [Action](../../core-rules/resources.md) + [Level 1 Spell Slot](../spells.md)
- **Details**
  - [WIS](../../core-rules/abilities/wisdom.md) [Save](../../core-rules/saving-throws.md) ([Spell save DC](../../core-rules/dice-rolls.md))
  - Range: 18 m (60 ft)

## At higher levels

[Upcasting](../../core-rules/upcasting.md): Affects an additional target for each spell slot level above 1st.

## Technical details

UID

`Target_AnimalFriendship`

Spell flags

[HasHighGroundRangeExtension](../technical/hashighgroundrangeextension-spell-flag.md), [HasSomaticComponent](../technical/hassomaticcomponent-spell-flag.md), [HasVerbalComponent](../technical/hasverbalcomponent-spell-flag.md), [IgnorePreviouslyPickedEntities](../technical/ignorepreviouslypickedentities-spell-flag.md), [IsSpell](../technical/isspell-spell-flag.md)

## Condition: Charmed

**[Charmed](../../conditions/charmed.md)**

Duration: 10 turns

- Cannot attack the spellcaster. The spellcaster has [Advantage](../../core-rules/advantage.md) on [Charisma](../../core-rules/abilities/charisma.md) [Checks](../../core-rules/abilities.md) in dialogue.

## How to learn

Classes:

- Class level 1: [Bard](../../classes/bard.md), [Druid](../../classes/druid.md), and [Nature Domain](../../classes/subclasses/nature-domain.md) (Domain Spell)
- Class level 2: [Ranger](../../classes/ranger.md)

Granted by feats: [Magic Initiate: Bard](../../features/passive/magic-initiate-bard.md) and [Magic Initiate: Druid](../../features/passive/magic-initiate-druid.md)

Granted by items:

- [Beastmaster's Chain](../../equipment/amulets/beastmasters-chain.md) (Recharge: [Long rest](../../core-rules/resting.md))

Other ways to learn:

- [Wizards](../../classes/wizard.md) *cannot* [transcribe](../../core-rules/transcribing-scrolls.md) a [Scroll of Animal Friendship](../../items/consumables/scroll-of-animal-friendship.md) to their spellbooks.

---
id: slow
title_en: Slow
section: spells/level-3
source_url: https://bg3.wiki/wiki/Slow
source_revision: 438312
source_lastmod: '2026-11-28T13:23:58Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Spells
- Level 3 Spells
- Transmutation spells
- Spells that can be transcribed
- Wisdom saving throws
- Actions
- Bugs
uids:
- Target_Slow
properties:
  Cost: Action + Level 3 Spell Slot
  Details:
  - WIS Save
  - 'Range: 18 m (60 ft)'
  - 'Targets: 6 creatures'
  - Concentration
---

# Slow

**Slow** is a [level 3 transmutation spell](../spells.md). It allows spellcasters to reduce movement speed, Armour Class, and Dexterity Saving Throws, and also limit actions.

## Description

Alter time around up to 6 enemies to Slow them. They won't get far, they can't do much, and they're easier to hit.

## Properties

- **Cost**: [Action](../../core-rules/resources.md) + [Level 3 Spell Slot](../spells.md)
- **Details**
  - [WIS](../../core-rules/abilities/wisdom.md) [Save](../../core-rules/saving-throws.md)
  - Range: 18 m (60 ft)
  - Targets: 6 creatures
  - [Concentration](../../core-rules/concentration.md)

## At higher levels

Casting this spell at a higher level grants no additional benefit.

## Technical details

UID

`Target_Slow`

Spell flags

[HasSomaticComponent](https://bg3.wiki/wiki/HasSomaticComponent_(spell_flag)), [HasVerbalComponent](https://bg3.wiki/wiki/HasVerbalComponent_(spell_flag)), [IgnorePreviouslyPickedEntities](https://bg3.wiki/wiki/IgnorePreviouslyPickedEntities_(spell_flag)), [IsConcentration](https://bg3.wiki/wiki/IsConcentration_(spell_flag)), [IsSpell](https://bg3.wiki/wiki/IsSpell_(spell_flag))

## Condition: Slowed

**[Slowed](../../conditions/slowed.md)**

Duration: 10 turns

[WIS](../../core-rules/abilities/wisdom.md) [Save](../../core-rules/saving-throws.md) ([Spell save DC](../../core-rules/dice-rolls.md))

- Affected entity's [Movement Speed](../../core-rules/resources.md) is halved, and its [Armour Class](../../core-rules/armour-class.md) and [Dexterity](../../core-rules/abilities/dexterity.md) [Saving Throws](../../core-rules/saving-throws.md) are reduced by 2.
- The entity can't take [Reactions](../../core-rules/resources.md)*[[See Notes](../../conditions/slowed.md)]* or make more than 1 attack per turn,*[[See: Bugs](../../conditions/slowed.md)]* and can only take either an [Action](../../core-rules/resources.md) or a [Bonus Action](../../core-rules/resources.md).
- Spells cast might be delayed for 1 turn.*[[See: Bugs](../../conditions/slowed.md)]*

## How to learn

Classes:

- Class level 5: [Sorcerer](../../classes/sorcerer.md), [Wizard](../../classes/wizard.md), [The Great Old One](../../classes/subclasses/the-great-old-one.md), and [Knowledge Domain](../../classes/subclasses/knowledge-domain.md) (Domain Spell)
- Class level 6: [College of Lore](../../classes/subclasses/college-of-lore.md) (via [Magical Secrets](../../features/other/magical-secrets.md))
- Class level 10: [Bard](../../classes/bard.md) (via [Magical Secrets](../../features/other/magical-secrets.md))

Other ways to learn:

- Also granted to [Warlocks](../../classes/warlock.md) who choose the [Eldritch Invocation](../../features/other/eldritch-invocation.md) [Mire the Mind](../../features/passive/mire-the-mind.md) at level 5+.
- [Wizards](../../classes/wizard.md) with a [Level 3 Spell Slot](../spells.md) can [transcribe](../../core-rules/transcribing-scrolls.md) a [Scroll of Slow](https://bg3.wiki/wiki/Scroll_of_Slow) to their spellbooks.

## Notes

- Each affected creature repeats the [Wisdom](../../core-rules/abilities/wisdom.md) Saving Throw at the end of their turn, ending the effect if successful.

## Bugs

- Normally, the targets of Slow must be distinct, but when upcast to level 4, *and only level 4*, targets can be selected multiple times. For example, two enemies can be targeted three times each forcing them to make three separate saving throws to avoid being slowed. This is due to the level 4 upcasted version lacking the [IgnorePreviouslyPickedEntities](https://bg3.wiki/wiki/IgnorePreviouslyPickedEntities_(spell_flag)) flag.
- When cast via scroll, Slow *requires* 6 targets; as enemies cannot be selected twice, and allies are not targetable, this scroll might be difficult to use after the first round.
- See [Slowed (condition)#Bugs](../../conditions/slowed.md).

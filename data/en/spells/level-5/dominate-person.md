---
id: dominate-person
title_en: Dominate Person
section: spells/level-5
source_url: https://bg3.wiki/wiki/Dominate_Person
source_revision: 429733
source_lastmod: '2026-11-28T13:23:57Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Spells
- Level 5 Spells
- Enchantment spells
- Spells that can be transcribed
- Wisdom saving throws
- Actions
- Bugs
uids:
- Target_DominatePerson
properties:
  Cost: Action + Level 5 Spell Slot
  Details:
  - WIS Save
  - 'Range: 18 m (60 ft)'
  - Concentration
---

# Dominate Person

**Dominate Person** is a [level 5 enchantment spell](../spells.md). It allows spellcasters to force a [humanoid](../../races/humanoid.md) to temporarily fight as an ally.

## Description

[Dominate](https://bg3.wiki/wiki/Dominated) a nearby humanoid. Allies are unaffected.

Every time the creature takes damage, it may repeat the [Saving Throw](../../core-rules/saving-throws.md) against your domination.

## Properties

- **Cost**: [Action](../../core-rules/resources.md) + [Level 5 Spell Slot](../spells.md)
- **Details**
  - [WIS](../../core-rules/abilities/wisdom.md) [Save](../../core-rules/saving-throws.md)
  - Range: 18 m (60 ft)
  - [Concentration](../../core-rules/concentration.md)

## At higher levels

Casting this spell at a higher level grants no additional benefit.

## Technical details

UID

`Target_DominatePerson`

Spell flags

[HasHighGroundRangeExtension](https://bg3.wiki/wiki/HasHighGroundRangeExtension_(spell_flag)), [HasSomaticComponent](https://bg3.wiki/wiki/HasSomaticComponent_(spell_flag)), [HasVerbalComponent](https://bg3.wiki/wiki/HasVerbalComponent_(spell_flag)), [IsConcentration](https://bg3.wiki/wiki/IsConcentration_(spell_flag)), [IsHarmful](https://bg3.wiki/wiki/IsHarmful_(spell_flag)), [IsSpell](https://bg3.wiki/wiki/IsSpell_(spell_flag))

## Condition: Dominated

**[Dominated](https://bg3.wiki/wiki/Dominated)**

Duration: 10 turns

[WIS](../../core-rules/abilities/wisdom.md) [Save](../../core-rules/saving-throws.md) ([Spell save DC](../../core-rules/dice-rolls.md))

- Affected entity will follow and fight alongside the caster of this spell.
- Every time it takes damage, it may break the caster's control over it with a successful Wisdom [Saving Throw](../../core-rules/saving-throws.md).

## How to learn

Classes:

- Class level 9: [Bard](../../classes/bard.md), [Sorcerer](../../classes/sorcerer.md), [Wizard](../../classes/wizard.md), [The Archfey](../../classes/subclasses/the-archfey.md), [The Great Old One](../../classes/subclasses/the-great-old-one.md), [Trickery Domain](../../classes/subclasses/trickery-domain.md) (Domain Spell), and [Knowledge Domain](../../classes/subclasses/knowledge-domain.md) (Domain Spell)

Granted by items:

- [Nymph Cloak](../../equipment/cloaks/nymph-cloak.md) (Recharge: [Long rest](../../core-rules/resting.md))

Other ways to learn:

- [Wizards](../../classes/wizard.md) with a [Level 5 Spell Slot](../spells.md) can [transcribe](../../core-rules/transcribing-scrolls.md) a [Scroll of Dominate Person](https://bg3.wiki/wiki/Scroll_of_Dominate_Person) to their spellbooks.

## Notes

- Dominated characters follow the caster and fight the caster's enemies, but are not directly controllable like a normal summon or party member.

## Bugs

- Both the level 10 Enchantment Wizard feature [Split Enchantment](../../features/passive/split-enchantment.md) and the Sorcerer feature [Metamagic: Twinned Spell](../../features/passive/metamagic-twinned-spell.md) allow the caster to target two humanoids with this spell, but only dominates one - even with failed saves - as the second instance of domination ends the effect of the first.

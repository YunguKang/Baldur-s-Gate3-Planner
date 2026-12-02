---
id: protection-from-evil-and-good
title_en: Protection from Evil and Good
section: spells/level-1
source_url: https://bg3.wiki/wiki/Protection_from_Evil_and_Good
source_revision: 444607
source_lastmod: '2026-11-28T13:22:03Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Spells
- Level 1 Spells
- Abjuration spells
- Spells that can be transcribed
- Actions
- Bugs
uids:
- Target_ProtectionFromEvilAndGood
properties:
  Cost: Action + Level 1 Spell Slot
  Details:
  - 'Melee: 1.5 m (5 ft)'
  - Concentration
---

# Protection from Evil and Good

**Protection from Evil and Good** is a [level 1 abjuration spell](../spells.md). It allows spellcasters to surround themselves with magical protection against Aberrations, Celestials, Elementals, Fey, Fiends, and Undead.

## Description

Protect an ally against the attacks and powers of [aberrations](https://bg3.wiki/wiki/Aberrations), [celestials](../../races/celestial.md), [elementals](https://bg3.wiki/wiki/Elementals), [fey](../../creatures/fey.md), [fiends](../../races/fiend.md), and [undead](../../races/undead.md).

The targets can't be [Charmed](../../conditions/charmed.md),*[See: Bugs]* [Frightened](../../conditions/technical/frightened-status-group.md), or [Possessed](https://bg3.wiki/wiki/Possessed_(status_group)) by them, and when these creatures attack it, they have [Disadvantage](../../core-rules/advantage.md).

## Properties

- **Cost**: [Action](../../core-rules/resources.md) + [Level 1 Spell Slot](../spells.md)
- **Details**
  - Melee: 1.5 m (5 ft)
  - [Concentration](../../core-rules/concentration.md)

## At higher levels

Casting this spell at a higher level grants no additional benefit.

## Technical details

UID

`Target_ProtectionFromEvilAndGood`

Spell flags

[HasSomaticComponent](https://bg3.wiki/wiki/HasSomaticComponent_(spell_flag)), [HasVerbalComponent](https://bg3.wiki/wiki/HasVerbalComponent_(spell_flag)), [IsConcentration](https://bg3.wiki/wiki/IsConcentration_(spell_flag)), [IsMelee](https://bg3.wiki/wiki/IsMelee_(spell_flag)), [IsSpell](https://bg3.wiki/wiki/IsSpell_(spell_flag))

## Condition: Protection from Evil and Good

**[Protection from Evil and Good](https://bg3.wiki/wiki/Protection_from_Evil_and_Good_(condition))**

Duration: Until [long rest](../../core-rules/resting.md)

- The target is protected against [aberrations](https://bg3.wiki/wiki/Aberrations), [celestials](../../races/celestial.md), [elementals](https://bg3.wiki/wiki/Elementals), [fey](../../creatures/fey.md), [fiends](../../races/fiend.md), and [undead](../../races/undead.md). These creatures have [Disadvantage](../../core-rules/advantage.md) on [Attack Rolls](../../core-rules/attacks.md) against the target.
- Can't be [Frightened](../../conditions/technical/frightened-status-group.md) or [Possessed](https://bg3.wiki/wiki/Possessed_(status_group)).

## How to learn

Classes:

- Class level 1: [Cleric](../../classes/cleric.md), [Warlock](../../classes/warlock.md), and [Wizard](../../classes/wizard.md)
- Class level 2: [Paladin](../../classes/paladin.md)
- Class level 3: [Oath of Devotion](../../classes/subclasses/oath-of-devotion.md) (Oath Spell), [Arcane Trickster](../../classes/subclasses/arcane-trickster.md), and [Eldritch Knight](../../classes/subclasses/eldritch-knight.md)

Granted by features:

- [Magic Initiate: Cleric](../../features/passive/magic-initiate-cleric.md)
- [Magic Initiate: Warlock](../../features/passive/magic-initiate-warlock.md)
- [Magic Initiate: Wizard](../../features/passive/magic-initiate-wizard.md)

Granted by items:

- [The Ever-Seeing Eye](../../equipment/amulets/the-ever-seeing-eye.md) (Recharge: [Short rest](../../core-rules/resting.md))

Other ways to learn:

- Granted to [Rangers](../../classes/ranger.md) who pick [Keeper of the Veil](../../features/passive/keeper-of-the-veil.md) as their Favoured Enemy at level 1, 6, or 10. Recharge: [Long rest](../../core-rules/resting.md)
- [Wizards](../../classes/wizard.md) can [transcribe](../../core-rules/transcribing-scrolls.md) a [Scroll of Protection from Evil and Good](https://bg3.wiki/wiki/Scroll_of_Protection_from_Evil_and_Good) to their spellbooks.

## Notes

- This spell both negates existing [Frightened](../../conditions/technical/frightened-status-group.md) conditions *and* prevents its recipient from becoming Frightened.
- This spell prevents the negative effects of the [Part of the Flock](../../features/passive/part-of-the-flock.md) debuff inflicted by the [Whispering Mask](../../equipment/headwear/whispering-mask.md).

## Bugs

- Immunity is not provided against being [Charmed](../../conditions/charmed.md).
- The immunity to being Frightened and Possessed is against any source, not just the listed creature types.

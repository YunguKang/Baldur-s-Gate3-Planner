---
id: vicious-mockery
title_en: Vicious Mockery
section: spells/level-0
source_url: https://bg3.wiki/wiki/Vicious_Mockery
source_revision: 440091
source_lastmod: '2026-11-28T13:22:03Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Spells
- Cantrips
- Enchantment spells
- Spells that gain benefits at higher levels
- Wisdom saving throws
- Actions
- Sources of Psychic damage
- Bugs
uids:
- Target_ViciousMockery
properties:
  Cost: Action
  'Damage: 1~4': 1d4 Psychic
  Details:
  - 'WIS Save (On Save: Spell is negated)'
  - 'Range: 18 m (60 ft)'
---

# Vicious Mockery

> This article is about the version used by bards and warlocks. For the version used by Milil in the epilogue, see [Vicious Mockery (Milil)](https://bg3.wiki/wiki/Vicious_Mockery_(Milil)). For other users, see [Vicious Mockery (disambiguation)](https://bg3.wiki/wiki/Vicious_Mockery_(disambiguation)).

**Vicious Mockery** is a [cantrip (Enchantment)](../spells.md). It deals Psychic damage to enemies and inflicts Disadvantage on their Attack Rolls.

## Description

Insult a creature: it has [Disadvantage](../../core-rules/advantage.md) on its next [Attack Roll](../../core-rules/attacks.md).

## Properties

- **Cost**: [Action](../../core-rules/resources.md)
- **Damage: 1~4**: 1d4 [Psychic](../../core-rules/damage-types/psychic.md)
- **Details**
  - [WIS](../../core-rules/abilities/wisdom.md) [Save](../../core-rules/saving-throws.md) (On Save: Spell is negated)
  - Range: 18 m (60 ft)

## At higher levels

- At [character level](../../core-rules/character-level.md) 5, the damage increases to 2d4 [Psychic](../../core-rules/damage-types/psychic.md).
- At character level 10, the damage increases to 3d4 [Psychic](../../core-rules/damage-types/psychic.md).

## Technical details

UID

`Target_ViciousMockery`

Spell flags

[HasVerbalComponent](https://bg3.wiki/wiki/HasVerbalComponent_(spell_flag)), [IsHarmful](https://bg3.wiki/wiki/IsHarmful_(spell_flag)), [IsSpell](https://bg3.wiki/wiki/IsSpell_(spell_flag))

## Condition: Vicious Mockery

**[Vicious Mockery](https://bg3.wiki/wiki/Vicious_Mockery_(condition))**

Duration: 1 turn

[WIS](../../core-rules/abilities/wisdom.md) [Save](../../core-rules/saving-throws.md) ([Spell save DC](../../core-rules/dice-rolls.md))

- [Disadvantage](../../core-rules/advantage.md) on the next [Attack Roll](../../core-rules/attacks.md).

## How to learn

Classes:

- Class level 1: [Bard](../../classes/bard.md)
- Class level 3: [Warlock](../../classes/warlock.md) (via [Pact of the Tome](../../features/passive/pact-of-the-tome.md))

Granted by feats: [Magic Initiate: Bard](../../features/passive/magic-initiate-bard.md)

Other ways to learn:

- There are no scrolls available for [wizards](../../classes/wizard.md) to [transcribe](../../core-rules/transcribing-scrolls.md) to their spellbooks.

## Notes

- In most cases casting this spell causes the caster to make a verbal quip or insult the target. [These remarks](https://bg3.wiki/wiki/List_of_Vicious_Mockery_insults) are fully voice acted, including for characters who do not normally have access to the spell. (These same lines are also used for the [College of Lore](../../classes/subclasses/college-of-lore.md) Bard feature [Cutting Words](../../features/passive/cutting-words.md).)

- Targets hit by this spell turn to face the caster.

## Bugs

- [Vicious Mockery](https://bg3.wiki/wiki/Vicious_Mockery_(condition)) is removed on *any* "attack" made by the target, which includes virtually any attack or spell which targets another creature (including allies), and does not need to include an [Attack Roll](../../core-rules/attacks.md).
- Due to a coding error, neutral creatures who successfully save against Vicious Mockery are not considered to have been attacked and do not turn hostile.

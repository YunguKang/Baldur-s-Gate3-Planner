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

**Vicious Mockery** is a [cantrip (Enchantment)](https://bg3.wiki/wiki/Spells). It deals Psychic damage to enemies and inflicts Disadvantage on their Attack Rolls.

## Description

Insult a creature: it has [Disadvantage](https://bg3.wiki/wiki/Disadvantage) on its next [Attack Roll](https://bg3.wiki/wiki/Attack_Roll).

## Properties

- **Cost**: [Action](https://bg3.wiki/wiki/Resources#Action)
- **Damage: 1~4**: 1d4 [Psychic](https://bg3.wiki/wiki/Psychic)
- **Details**
  - [WIS](https://bg3.wiki/wiki/Wisdom) [Save](https://bg3.wiki/wiki/Saving_throws) (On Save: Spell is negated)
  - Range: 18 m (60 ft)

## At higher levels

- At [character level](https://bg3.wiki/wiki/Character_level) 5, the damage increases to 2d4 [Psychic](https://bg3.wiki/wiki/Psychic).
- At character level 10, the damage increases to 3d4 [Psychic](https://bg3.wiki/wiki/Psychic).

## Technical details

UID

`Target_ViciousMockery`

Spell flags

[HasVerbalComponent](https://bg3.wiki/wiki/HasVerbalComponent_(spell_flag)), [IsHarmful](https://bg3.wiki/wiki/IsHarmful_(spell_flag)), [IsSpell](https://bg3.wiki/wiki/IsSpell_(spell_flag))

## Condition: Vicious Mockery

**[Vicious Mockery](https://bg3.wiki/wiki/Vicious_Mockery_(condition))**

Duration: 1 turn

[WIS](https://bg3.wiki/wiki/Wisdom) [Save](https://bg3.wiki/wiki/Saving_throws) ([Spell save DC](https://bg3.wiki/wiki/Dice_rolls#Spell_save_DC))

- [Disadvantage](https://bg3.wiki/wiki/Disadvantage) on the next [Attack Roll](https://bg3.wiki/wiki/Attack_Roll).

## How to learn

Classes:

- Class level 1: [Bard](https://bg3.wiki/wiki/Bard)
- Class level 3: [Warlock](https://bg3.wiki/wiki/Warlock) (via [Pact of the Tome](https://bg3.wiki/wiki/Pact_of_the_Tome))

Granted by feats: [Magic Initiate: Bard](https://bg3.wiki/wiki/Magic_Initiate:_Bard)

Other ways to learn:

- There are no scrolls available for [wizards](https://bg3.wiki/wiki/Wizard) to [transcribe](https://bg3.wiki/wiki/Transcribing_scrolls) to their spellbooks.

## Notes

- In most cases casting this spell causes the caster to make a verbal quip or insult the target. [These remarks](https://bg3.wiki/wiki/List_of_Vicious_Mockery_insults) are fully voice acted, including for characters who do not normally have access to the spell. (These same lines are also used for the [College of Lore](https://bg3.wiki/wiki/College_of_Lore) Bard feature [Cutting Words](https://bg3.wiki/wiki/Cutting_Words).)

- Targets hit by this spell turn to face the caster.

## Bugs

- [Vicious Mockery](https://bg3.wiki/wiki/Vicious_Mockery_(condition)) is removed on *any* "attack" made by the target, which includes virtually any attack or spell which targets another creature (including allies), and does not need to include an [Attack Roll](https://bg3.wiki/wiki/Attack_Roll).
- Due to a coding error, neutral creatures who successfully save against Vicious Mockery are not considered to have been attacked and do not turn hostile.

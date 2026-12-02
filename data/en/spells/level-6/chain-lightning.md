---
id: chain-lightning
title_en: Chain Lightning
section: spells/level-6
source_url: https://bg3.wiki/wiki/Chain_Lightning
source_revision: 376412
source_lastmod: '2026-11-28T13:23:57Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Spells
- Level 6 Spells
- Evocation spells
- Spells that can be transcribed
- Dexterity saving throws
- Actions
- Sources of Lightning damage
- Bugs
uids:
- Projectile_ChainLightning
properties:
  Cost: Action + Level 6 Spell Slot
  'Damage: 10~80': 10d8 Lightning
  Details:
  - 'DEX Save (On Save: Targets still take half damage.)'
  - 'Range: 18 m (60 ft)'
  - 'Targets: 1 primary target and 3 enemies within 18 m (60 ft) of the primary target'
---

# Chain Lightning

**Chain Lightning** is a [level 6 evocation spell](https://bg3.wiki/wiki/Spells). It allows casters to create a bolt of lightning which strikes a target and chains to nearby enemies.

## Description

Strike an enemy with lightning. Three more bolts will leap from the target, electrifying as many as three other enemies within range.

## Properties

- **Cost**: [Action](https://bg3.wiki/wiki/Resources#Action) + [Level 6 Spell Slot](https://bg3.wiki/wiki/Spells#Spell_slots)
- **Damage: 10~80**: 10d8 [Lightning](https://bg3.wiki/wiki/Lightning)
- **Details**
  - [DEX](https://bg3.wiki/wiki/Dexterity) [Save](https://bg3.wiki/wiki/Saving_throws) (On Save: Targets still take half damage.)
  - Range: 18 m (60 ft)
  - Targets: 1 primary target and 3 enemies within 18 m (60 ft) of the primary target

## At higher levels

Casting this spell at a higher level grants no additional benefit.

## Technical details

UID

`Projectile_ChainLightning`

Spell flags

[HasHighGroundRangeExtension](https://bg3.wiki/wiki/HasHighGroundRangeExtension_(spell_flag)), [HasSomaticComponent](https://bg3.wiki/wiki/HasSomaticComponent_(spell_flag)), [HasVerbalComponent](https://bg3.wiki/wiki/HasVerbalComponent_(spell_flag)), [IsSpell](https://bg3.wiki/wiki/IsSpell_(spell_flag))

## How to learn

Classes:

- Class level 11: [Sorcerer](https://bg3.wiki/wiki/Sorcerer) and [Wizard](https://bg3.wiki/wiki/Wizard)

Granted by items:

- [Markoheshkir](https://bg3.wiki/wiki/Markoheshkir) (Recharge: [Short rest](https://bg3.wiki/wiki/Short_rest))

Other ways to learn:

- [Wizards](https://bg3.wiki/wiki/Wizard) with a [Level 6 Spell Slot](https://bg3.wiki/wiki/Spells#Spell_slots) can [transcribe](https://bg3.wiki/wiki/Transcribing_scrolls) a [Scroll of Chain Lightning](https://bg3.wiki/wiki/Scroll_of_Chain_Lightning) to their spellbooks.

## Notes

- Since Patch 6, Chain Lightning cannot be used with [Metamagic: Twinned Spell](https://bg3.wiki/wiki/Metamagic:_Twinned_Spell). However, this restriction does not apply to the version of Chain Lightning granted by [Markoheshkir](https://bg3.wiki/wiki/Markoheshkir).
- Characters under the effects of an [Elixir of Bloodlust](https://bg3.wiki/wiki/Elixir_of_Bloodlust) can use this spell to gain an additional action point by targeting the spell at an object. When the object "dies" and a living creature is then hit by the same effect, the game gives the caster an additional action for killing an enemy, as per the Elixir. This also works with [Arrow of Many Targets](https://bg3.wiki/wiki/Arrow_of_Many_Targets).
- The DC of the saving throw to reduce damage from the lightning chains uses the spellcasting modifier of the most recently acquired spellcasting class, rather than the spellcasting modifier that was used for the initial casting of Chain Lightning.

## Bugs

- This spell lacks an [IsHarmful](https://bg3.wiki/wiki/IsHarmful_(spell_flag)) [spell flag](https://bg3.wiki/wiki/Spell_flags), and as such is able to target creatures affected by [Sanctuary](https://bg3.wiki/wiki/Sanctuary_(condition)).

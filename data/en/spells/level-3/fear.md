---
id: fear
title_en: Fear
section: spells/level-3
source_url: https://bg3.wiki/wiki/Fear
source_revision: 361252
source_lastmod: '2026-11-28T13:23:21Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Spells
- Level 3 Spells
- Illusion spells
- Spells that can be transcribed
- Wisdom saving throws
- Actions
uids:
- Zone_Fear
properties:
  Cost: Action + Level 3 Spell Slot
  Details:
  - WIS Save
  - 'Range: Self'
  - 'AoE: 9 m (30 ft) Cone'
  - Concentration
---

# Fear

**Fear** is a [level 3 illusion spell](../spells.md). It allows spellcasters to terrify targets by projecting phantasmal images, forcing enemies to flee.

## Description

Hostile targets drop everything and become [Fearful](../../conditions/fearful.md): they have [Disadvantage](../../core-rules/advantage.md) on [Ability Checks](../../core-rules/abilities.md) and [Attack Rolls](../../core-rules/attacks.md).

If the target ends their turn where they can't see you, they can make another [Saving Throw](../../core-rules/saving-throws.md) to shake off their fear.

## Properties

- **Cost**: [Action](../../core-rules/resources.md) + [Level 3 Spell Slot](../spells.md)
- **Details**
  - [WIS](../../core-rules/abilities/wisdom.md) [Save](../../core-rules/saving-throws.md)
  - Range: Self
  - AoE: 9 m (30 ft) Cone
  - [Concentration](../../core-rules/concentration.md)

## At higher levels

Casting this spell at a higher level grants no additional benefit.

## Technical details

UID

`Zone_Fear`

Spell flags

[HasSomaticComponent](https://bg3.wiki/wiki/HasSomaticComponent_(spell_flag)), [HasVerbalComponent](https://bg3.wiki/wiki/HasVerbalComponent_(spell_flag)), [IsConcentration](https://bg3.wiki/wiki/IsConcentration_(spell_flag)), [IsSpell](https://bg3.wiki/wiki/IsSpell_(spell_flag))

## Condition: Fearful

**[Fearful](../../conditions/fearful.md)**

Duration: 2 turns

[WIS](../../core-rules/abilities/wisdom.md) [Save](../../core-rules/saving-throws.md) ([Spell save DC](../../core-rules/dice-rolls.md))

- Has [Disadvantage](../../core-rules/advantage.md) on [Ability Checks](../../core-rules/abilities.md) and [Attack Rolls](../../core-rules/attacks.md).
- It must run from the source of its fear and cannot take any additional actions.
- Targets can make a [Saving Throw](../../core-rules/saving-throws.md) to shake off this effect if they end their turn out of sight from their source of fear.

## Condition: Weapon Dropped!

**[Weapon Dropped!](https://bg3.wiki/wiki/Weapon_Dropped!)**

Duration: 1 turn

[WIS](../../core-rules/abilities/wisdom.md) [Save](../../core-rules/saving-throws.md) ([Spell save DC](../../core-rules/dice-rolls.md))

- An enemy has made you drop your weapon to the ground.

## How to learn

Classes:

- Class level 5: [Bard](../../classes/bard.md), [Sorcerer](../../classes/sorcerer.md), [Warlock](../../classes/warlock.md), [Wizard](../../classes/wizard.md), and [Trickery Domain](../../classes/subclasses/trickery-domain.md) (Domain Spell)
- Class level 9: [Gloom Stalker](../../classes/subclasses/gloom-stalker.md)

Granted by items:

- [Servitor of the Black Hand Gloves](https://bg3.wiki/wiki/Servitor_of_the_Black_Hand_Gloves) (Recharge: [Long rest](../../core-rules/resting.md))

Other ways to learn:

- [Wizards](../../classes/wizard.md) with a [Level 3 Spell Slot](../spells.md) can [transcribe](../../core-rules/transcribing-scrolls.md) a [Scroll of Fear](https://bg3.wiki/wiki/Scroll_of_Fear) to their spellbooks.

## Notes

- This spell does not target allies who are included in the area of effect.
- This spell is the only ability in the game that applies Fearful (or a variation of) but is affected by effects providing advantage or disadvantage on saving throws against being [Frightened](../../conditions/frightened.md), such as [Countercharm](../../features/actions/countercharm.md) or [Shield of the Undevout](https://bg3.wiki/wiki/Shield_of_the_Undevout).
  - While the initial saving throw to apply Fearful is affected by these effects, the saving throw that occurs each turn to remove Fearful is not.

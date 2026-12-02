---
id: ray-of-frost
title_en: Ray of Frost
section: spells/level-0
source_url: https://bg3.wiki/wiki/Ray_of_Frost
source_revision: 422178
source_lastmod: '2026-11-28T13:21:52Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Actions with unspecified attack roll type
- Spells
- Cantrips
- Evocation spells
- Spells that gain benefits at higher levels
- Spells that can be transcribed
- Actions
- Sources of Cold damage
- Cold Damage
uids:
- Projectile_RayOfFrost
properties:
  Cost: Action
  'Damage: 1~8': 1d8 Cold
  Details:
  - Attack Roll
  - 'Range: 18 m (60 ft)'
---

# Ray of Frost

> For the equivalent [Way of the Four Elements](../../classes/subclasses/way-of-the-four-elements.md) Monk spell, see [Chill of the Mountain](../../features/actions/chill-of-the-mountain.md).

**Ray of Frost** is a [cantrip (Evocation)](../spells.md). It deals [Cold](../../core-rules/damage-types/cold.md) damage to the target and slows it down.

## Description

Reduces the target's [Movement Speed](../../core-rules/resources.md) by 3 m (10 ft).

## Properties

- **Cost**: [Action](../../core-rules/resources.md)
- **Damage: 1~8**: 1d8 [Cold](../../core-rules/damage-types/cold.md)
- **Details**
  - [Attack Roll](../../core-rules/attacks.md)
  - Range: 18 m (60 ft)

## At higher levels

- At [character level](../../core-rules/character-level.md) 5, the damage increases to 2d8 [Cold](../../core-rules/damage-types/cold.md).
- At character level 10, the damage increases to 3d8 [Cold](../../core-rules/damage-types/cold.md).

## Technical details

UID

`Projectile_RayOfFrost`

Spell flags

[HasHighGroundRangeExtension](https://bg3.wiki/wiki/HasHighGroundRangeExtension_(spell_flag)), [HasSomaticComponent](https://bg3.wiki/wiki/HasSomaticComponent_(spell_flag)), [HasVerbalComponent](https://bg3.wiki/wiki/HasVerbalComponent_(spell_flag)), [IsHarmful](https://bg3.wiki/wiki/IsHarmful_(spell_flag)), [IsSpell](https://bg3.wiki/wiki/IsSpell_(spell_flag)), [RangeIgnoreVerticalThreshold](https://bg3.wiki/wiki/RangeIgnoreVerticalThreshold_(spell_flag))

## Condition: Ray of Frost

**[Ray of Frost](https://bg3.wiki/wiki/Ray_of_Frost_(condition))**

Duration: 1 turn

- [Movement Speed](../../core-rules/resources.md) is reduced by 3 m (10 ft).

## How to learn

Classes:

- Class level 1: [Sorcerer](../../classes/sorcerer.md) and [Wizard](../../classes/wizard.md)
- Class level 3: [Eldritch Knight](../../classes/subclasses/eldritch-knight.md) and [Arcane Trickster](../../classes/subclasses/arcane-trickster.md)
- Class level 6: [College of Lore](../../classes/subclasses/college-of-lore.md) (via [Magical Secrets](../../features/other/magical-secrets.md))
- Class level 10: [Bard](../../classes/bard.md) (via [Magical Secrets](../../features/other/magical-secrets.md))

Races:

- Character level 1: [High Elf](../../races/elf.md) and [High Half-Elf](../../races/half-elf.md)

(*Character level* is the sum of all class levels for a multi-classed character.)

Granted by features:

- [Magic Initiate: Sorcerer](../../features/passive/magic-initiate-sorcerer.md)
- [Magic Initiate: Wizard](../../features/passive/magic-initiate-wizard.md)
- [Spell Sniper](../../features/passive/spell-sniper.md)

Granted by items:

- [Mourning Frost](../../equipment/weapons/mourning-frost.md)

Other ways to learn:

- [Wizards](../../classes/wizard.md) can [transcribe](../../core-rules/transcribing-scrolls.md) a [Scroll of Ray of Frost](https://bg3.wiki/wiki/Scroll_of_Ray_of_Frost) to their spellbooks.

## Notes

- The High Elf and High Half-Elf racial versions of this cantrip are from the [Wizard](../../classes/wizard.md) spell list and use [Intelligence](../../core-rules/abilities/intelligence.md) as the spellcasting ability, regardless of the character's class.
- Casting this spell at a [Fire](../../core-rules/surfaces/fire-surface.md) surface extinguishes it. It also extinguishes other fire objects such as torches, braziers, campfires, etc.
- Directly hitting a liquid (water or blood) surface or someone standing on such a surface causes the liquid surface to freeze, immediately forcing all standing on it to roll a [Dexterity](../../core-rules/abilities/dexterity.md) [Saving Throw](../../core-rules/saving-throws.md) or become [Prone](../../conditions/prone.md).
- Casting this spell on a [Wet](../../conditions/wet.md) target causes double damage due to [Vulnerability](../../core-rules/resistances.md).
- The incantation for Ray of Frost is **Glacies**, Latin for *"ice."*

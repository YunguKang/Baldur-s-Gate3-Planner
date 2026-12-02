---
id: toll-the-dead
title_en: Toll the Dead
section: spells/level-0
source_url: https://bg3.wiki/wiki/Toll_the_Dead
source_revision: 404057
source_lastmod: '2026-11-28T13:28:43Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Spells
- Cantrips
- Necromancy spells
- Spells that gain benefits at higher levels
- Wisdom saving throws
- Actions
- Sources of Necrotic damage
- Bugs
- Patch 8 content
uids:
- Target_TollTheDead
properties:
  Cost: Action
  'Damage: 1~12': 1d12 Necrotic (1d8 Necrotic if the target is at full health)
  Details:
  - 'WIS Save (On Save: Damage is negated)'
  - 'Range: 18 m (60 ft)'
---

# Toll the Dead

**Toll the Dead** is a [cantrip (Necromancy)](../spells.md). It deals [Necrotic](../../core-rules/damage-types/necrotic.md) damage and increases in damage if the target has already been damaged.*[See: Bugs]*

## Description

Ring the bell of impending doom. If the target is at full health, you deal 1d8 [Necrotic](../../core-rules/damage-types/necrotic.md) damage instead.

## Properties

- **Cost**: [Action](../../core-rules/resources.md)
- **Damage: 1~12**: 1d12 [Necrotic](../../core-rules/damage-types/necrotic.md) (1d8 [Necrotic](../../core-rules/damage-types/necrotic.md) if the target is at full health)
- **Details**
  - [WIS](../../core-rules/abilities/wisdom.md) [Save](../../core-rules/saving-throws.md) (On Save: Damage is negated)
  - Range: 18 m (60 ft)

## At higher levels

- At [character level](../../core-rules/character-level.md) 5, the damage increases to 2d12 [Necrotic](../../core-rules/damage-types/necrotic.md) (2d8 [Necrotic](../../core-rules/damage-types/necrotic.md) if undamaged).
- At character level 10, the damage increases to 3d12 [Necrotic](../../core-rules/damage-types/necrotic.md) (3d8 [Necrotic](../../core-rules/damage-types/necrotic.md) if undamaged).

## Technical details

UID

`Target_TollTheDead`

Spell flags

[HasSomaticComponent](https://bg3.wiki/wiki/HasSomaticComponent_(spell_flag)), [HasVerbalComponent](https://bg3.wiki/wiki/HasVerbalComponent_(spell_flag)), [IsHarmful](https://bg3.wiki/wiki/IsHarmful_(spell_flag)), [IsSpell](https://bg3.wiki/wiki/IsSpell_(spell_flag))

## How to learn

Classes:

- Class level 1: [Cleric](../../classes/cleric.md), [Warlock](../../classes/warlock.md), [Wizard](../../classes/wizard.md), and [Death Domain](../../classes/subclasses/death-domain.md) (Domain Spell)
- Class level 3: [Eldritch Knight](../../classes/subclasses/eldritch-knight.md) and [Arcane Trickster](../../classes/subclasses/arcane-trickster.md)

Races:

- Character level 1: [High Elf](../../races/elf.md) and [High Half-Elf](../../races/half-elf.md)

(*Character level* is the sum of all class levels for a multi-classed character.)

Granted by feats: [Magic Initiate: Cleric](../../features/passive/magic-initiate-cleric.md), [Magic Initiate: Warlock](../../features/passive/magic-initiate-warlock.md), and [Magic Initiate: Wizard](../../features/passive/magic-initiate-wizard.md)

Other ways to learn:

- There are no scrolls available for [wizards](../../classes/wizard.md) to [transcribe](../../core-rules/transcribing-scrolls.md) to their spellbooks.

## Notes

- The incantation for Toll the Dead is **Mortalis**, Latin for *"mortal."*

## Bugs

- The description of this cantrip's functionality on damage is arguably misleading. The coding for this spell tests if the target's HP are less than or equal to *99%*, rather than *100%*. Therefore, against targets with large HP pools, Toll the Dead may still deal only d8s of damage (not increasing to d12s) if such opponents are merely barely wounded.

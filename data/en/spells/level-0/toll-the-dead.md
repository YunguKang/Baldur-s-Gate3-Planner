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

**Toll the Dead** is a [cantrip (Necromancy)](https://bg3.wiki/wiki/Spells). It deals [Necrotic](https://bg3.wiki/wiki/Necrotic) damage and increases in damage if the target has already been damaged.*[See: Bugs]*

## Description

Ring the bell of impending doom. If the target is at full health, you deal 1d8 [Necrotic](https://bg3.wiki/wiki/Necrotic) damage instead.

## Properties

- **Cost**: [Action](https://bg3.wiki/wiki/Resources#Action)
- **Damage: 1~12**: 1d12 [Necrotic](https://bg3.wiki/wiki/Necrotic) (1d8 [Necrotic](https://bg3.wiki/wiki/Necrotic) if the target is at full health)
- **Details**
  - [WIS](https://bg3.wiki/wiki/Wisdom) [Save](https://bg3.wiki/wiki/Saving_throws) (On Save: Damage is negated)
  - Range: 18 m (60 ft)

## At higher levels

- At [character level](https://bg3.wiki/wiki/Character_level) 5, the damage increases to 2d12 [Necrotic](https://bg3.wiki/wiki/Necrotic) (2d8 [Necrotic](https://bg3.wiki/wiki/Necrotic) if undamaged).
- At character level 10, the damage increases to 3d12 [Necrotic](https://bg3.wiki/wiki/Necrotic) (3d8 [Necrotic](https://bg3.wiki/wiki/Necrotic) if undamaged).

## Technical details

UID

`Target_TollTheDead`

Spell flags

[HasSomaticComponent](https://bg3.wiki/wiki/HasSomaticComponent_(spell_flag)), [HasVerbalComponent](https://bg3.wiki/wiki/HasVerbalComponent_(spell_flag)), [IsHarmful](https://bg3.wiki/wiki/IsHarmful_(spell_flag)), [IsSpell](https://bg3.wiki/wiki/IsSpell_(spell_flag))

## How to learn

Classes:

- Class level 1: [Cleric](https://bg3.wiki/wiki/Cleric), [Warlock](https://bg3.wiki/wiki/Warlock), [Wizard](https://bg3.wiki/wiki/Wizard), and [Death Domain](https://bg3.wiki/wiki/Death_Domain) (Domain Spell)
- Class level 3: [Eldritch Knight](https://bg3.wiki/wiki/Eldritch_Knight) and [Arcane Trickster](https://bg3.wiki/wiki/Arcane_Trickster)

Races:

- Character level 1: [High Elf](https://bg3.wiki/wiki/High_Elf) and [High Half-Elf](https://bg3.wiki/wiki/High_Half-Elf)

(*Character level* is the sum of all class levels for a multi-classed character.)

Granted by feats: [Magic Initiate: Cleric](https://bg3.wiki/wiki/Magic_Initiate:_Cleric), [Magic Initiate: Warlock](https://bg3.wiki/wiki/Magic_Initiate:_Warlock), and [Magic Initiate: Wizard](https://bg3.wiki/wiki/Magic_Initiate:_Wizard)

Other ways to learn:

- There are no scrolls available for [wizards](https://bg3.wiki/wiki/Wizard) to [transcribe](https://bg3.wiki/wiki/Transcribing_scrolls) to their spellbooks.

## Notes

- The incantation for Toll the Dead is **Mortalis**, Latin for *"mortal."*

## Bugs

- The description of this cantrip's functionality on damage is arguably misleading. The coding for this spell tests if the target's HP are less than or equal to *99%*, rather than *100%*. Therefore, against targets with large HP pools, Toll the Dead may still deal only d8s of damage (not increasing to d12s) if such opponents are merely barely wounded.

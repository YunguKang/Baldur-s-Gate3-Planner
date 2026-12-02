---
id: blight
title_en: Blight
section: spells/level-4
source_url: https://bg3.wiki/wiki/Blight
source_revision: 416549
source_lastmod: '2026-11-28T13:23:49Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Spells
- Level 4 Spells
- Necromancy spells
- Spells that gain benefits at higher levels
- Spells that can be transcribed
- Constitution saving throws
- Actions
- Sources of Necrotic damage
- Bugs
uids:
- Target_Blight
properties:
  Cost: Action + Level 4 Spell Slot
  'Damage: 8~64': 8d8 Necrotic (64 Necrotic against plants)
  Details:
  - 'CON Save (Spell save DC) (On Save: Target still takes half damage.)'
  - 'Range: 9 m (30 ft)'
---

# Blight

> For the race of plant-like creatures, see [Blight (race)](https://bg3.wiki/wiki/Blight_(race)).

**Blight** is a [level 4 necromancy spell](https://bg3.wiki/wiki/Spells). It allows spellcasters to drain the moisture and vitality from a target creature using necromantic energy. It is especially effective versus plants.

## Description

Deals 8d8 [Necrotic](https://bg3.wiki/wiki/Necrotic) damage to a target. Plants take maximum damage from this spell, and have [Disadvantage](https://bg3.wiki/wiki/Disadvantage) on the [Saving Throw](https://bg3.wiki/wiki/Saving_Throw) against it.

No effect on undead and constructs.

## Properties

- **Cost**: [Action](https://bg3.wiki/wiki/Resources#Action) + [Level 4 Spell Slot](https://bg3.wiki/wiki/Spells#Spell_slots)
- **Damage: 8~64**: 8d8 [Necrotic](https://bg3.wiki/wiki/Necrotic) (64 [Necrotic](https://bg3.wiki/wiki/Necrotic) against plants)
- **Details**
  - [CON](https://bg3.wiki/wiki/Constitution) [Save](https://bg3.wiki/wiki/Saving_throws) ([Spell save DC](https://bg3.wiki/wiki/Dice_rolls#Spell_save_DC)) (On Save: Target still takes half damage.)
  - Range: 9 m (30 ft)

## At higher levels

[Upcasting](https://bg3.wiki/wiki/Upcasting): Casting this spell at a higher level deals an extra 1d8 [Necrotic](https://bg3.wiki/wiki/Necrotic) damage for each spell slot level above 4th.

## Technical details

UID

`Target_Blight`

Spell flags

[HasSomaticComponent](https://bg3.wiki/wiki/HasSomaticComponent_(spell_flag)), [HasVerbalComponent](https://bg3.wiki/wiki/HasVerbalComponent_(spell_flag)), [IsSpell](https://bg3.wiki/wiki/IsSpell_(spell_flag))

## How to learn

Classes:

- Class level 7: [Druid](https://bg3.wiki/wiki/Druid), [Sorcerer](https://bg3.wiki/wiki/Sorcerer), [Warlock](https://bg3.wiki/wiki/Warlock), [Wizard](https://bg3.wiki/wiki/Wizard), [Circle of the Spores](https://bg3.wiki/wiki/Circle_of_the_Spores) (Circle Spell), and [Death Domain](https://bg3.wiki/wiki/Death_Domain) (Domain Spell)
- Class level 10: [Bard](https://bg3.wiki/wiki/Bard) (via [Magical Secrets](https://bg3.wiki/wiki/Magical_Secrets))

Granted by items:

- [Woe](https://bg3.wiki/wiki/Woe) (Recharge: [Long rest](https://bg3.wiki/wiki/Long_rest))

Other ways to learn:

- [Wizards](https://bg3.wiki/wiki/Wizard) with a [Level 4 Spell Slot](https://bg3.wiki/wiki/Spells#Spell_slots) can [transcribe](https://bg3.wiki/wiki/Transcribing_scrolls) a [Scroll of Blight](https://bg3.wiki/wiki/Scroll_of_Blight) to their spellbooks.

## Notes

- There are very few [plants](https://bg3.wiki/wiki/Plant) in the game. By the time this spell is obtained, the party is likely in [Act Two](https://bg3.wiki/wiki/Act_Two), where all plants are [resistant](https://bg3.wiki/wiki/Resistances) to necrotic damage, reducing the maximum possible damage. However, at level 6, a [Death Domain](https://bg3.wiki/wiki/Death_Domain) Cleric's [Inescapable Destruction](https://bg3.wiki/wiki/Inescapable_Destruction) allows this spell to ignore resistance.
  - Even with the necrotic resistance of Act Two plants, Blight mathematically remains one of the most effective means of damaging these plants.
- [Delverdenn](https://bg3.wiki/wiki/Delverdenn), [Limeleech](https://bg3.wiki/wiki/Limeleech) and [Viconia DeVir](https://bg3.wiki/wiki/Viconia_DeVir) have access to a unique level 5 variant of this spell which can target [constructs](https://bg3.wiki/wiki/Construct) and [undead](https://bg3.wiki/wiki/Undead).
- The incantation for Blight is **Perē**, the Latin command *"Vanish/be destroyed!"*

## Bugs

- This spell lacks an [IsHarmful](https://bg3.wiki/wiki/IsHarmful_(spell_flag)) [spell flag](https://bg3.wiki/wiki/Spell_flags), and as such is able to target creatures affected by [Sanctuary](https://bg3.wiki/wiki/Sanctuary_(condition)).
- When cast at spell slot level 4 against a non-plant enemy that fails the saving throw, Blight incorrectly deals non-magical damage.

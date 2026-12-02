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

> For the race of plant-like creatures, see [Blight (race)](../../creatures/blight-race.md).

**Blight** is a [level 4 necromancy spell](../spells.md). It allows spellcasters to drain the moisture and vitality from a target creature using necromantic energy. It is especially effective versus plants.

## Description

Deals 8d8 [Necrotic](../../core-rules/damage-types/necrotic.md) damage to a target. Plants take maximum damage from this spell, and have [Disadvantage](../../core-rules/advantage.md) on the [Saving Throw](../../core-rules/saving-throws.md) against it.

No effect on undead and constructs.

## Properties

- **Cost**: [Action](../../core-rules/resources.md) + [Level 4 Spell Slot](../spells.md)
- **Damage: 8~64**: 8d8 [Necrotic](../../core-rules/damage-types/necrotic.md) (64 [Necrotic](../../core-rules/damage-types/necrotic.md) against plants)
- **Details**
  - [CON](../../core-rules/abilities/constitution.md) [Save](../../core-rules/saving-throws.md) ([Spell save DC](../../core-rules/dice-rolls.md)) (On Save: Target still takes half damage.)
  - Range: 9 m (30 ft)

## At higher levels

[Upcasting](../../core-rules/upcasting.md): Casting this spell at a higher level deals an extra 1d8 [Necrotic](../../core-rules/damage-types/necrotic.md) damage for each spell slot level above 4th.

## Technical details

UID

`Target_Blight`

Spell flags

[HasSomaticComponent](https://bg3.wiki/wiki/HasSomaticComponent_(spell_flag)), [HasVerbalComponent](https://bg3.wiki/wiki/HasVerbalComponent_(spell_flag)), [IsSpell](https://bg3.wiki/wiki/IsSpell_(spell_flag))

## How to learn

Classes:

- Class level 7: [Druid](../../classes/druid.md), [Sorcerer](../../classes/sorcerer.md), [Warlock](../../classes/warlock.md), [Wizard](../../classes/wizard.md), [Circle of the Spores](../../classes/subclasses/circle-of-the-spores.md) (Circle Spell), and [Death Domain](../../classes/subclasses/death-domain.md) (Domain Spell)
- Class level 10: [Bard](../../classes/bard.md) (via [Magical Secrets](../../features/other/magical-secrets.md))

Granted by items:

- [Woe](../../equipment/weapons/woe.md) (Recharge: [Long rest](../../core-rules/resting.md))

Other ways to learn:

- [Wizards](../../classes/wizard.md) with a [Level 4 Spell Slot](../spells.md) can [transcribe](../../core-rules/transcribing-scrolls.md) a [Scroll of Blight](https://bg3.wiki/wiki/Scroll_of_Blight) to their spellbooks.

## Notes

- There are very few [plants](../../races/plant.md) in the game. By the time this spell is obtained, the party is likely in [Act Two](../../quests/acts/act-two.md), where all plants are [resistant](../../core-rules/resistances.md) to necrotic damage, reducing the maximum possible damage. However, at level 6, a [Death Domain](../../classes/subclasses/death-domain.md) Cleric's [Inescapable Destruction](../../features/passive/inescapable-destruction.md) allows this spell to ignore resistance.
  - Even with the necrotic resistance of Act Two plants, Blight mathematically remains one of the most effective means of damaging these plants.
- [Delverdenn](../../creatures/delverdenn.md), [Limeleech](https://bg3.wiki/wiki/Limeleech) and [Viconia DeVir](../../creatures/viconia-devir.md) have access to a unique level 5 variant of this spell which can target [constructs](../../creatures/construct.md) and [undead](../../races/undead.md).
- The incantation for Blight is **Perē**, the Latin command *"Vanish/be destroyed!"*

## Bugs

- This spell lacks an [IsHarmful](https://bg3.wiki/wiki/IsHarmful_(spell_flag)) [spell flag](https://bg3.wiki/wiki/Spell_flags), and as such is able to target creatures affected by [Sanctuary](https://bg3.wiki/wiki/Sanctuary_(condition)).
- When cast at spell slot level 4 against a non-plant enemy that fails the saving throw, Blight incorrectly deals non-magical damage.

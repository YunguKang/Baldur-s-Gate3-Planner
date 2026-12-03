---
id: animate-dead-ghoul
title_en: 'Animate Dead: Ghoul'
section: spells/level-5
source_url: https://bg3.wiki/wiki/Animate_Dead:_Ghoul
source_revision: 382517
source_lastmod: '2026-11-28T13:26:34Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Spells that last until long rest
- Spells
- Level 5 Spells
- Necromancy spells
- Actions
- Bugs
- Summoning actions
uids:
- Target_AnimateDead_Ghoul
properties:
  Cost: Action + Level 5 Spell Slot
  Details: 'Range: 3 m (10 ft)'
---

# Animate Dead: Ghoul

**Animate Dead: Ghoul** is a [level 5 necromancy spell](https://bg3.wiki/wiki/Spells). This spell allows spellcasters to animate a corpse to create a [Ghoul (Animate Dead)](https://bg3.wiki/wiki/Ghoul_(Animate_Dead)). Requires a corpse, and lasts until long rest.

## Description

Create a ghoul that specializes in melee combat.

The target must be a Medium or Small corpse.

## Properties

- **Cost**: [Action](https://bg3.wiki/wiki/Resources#Action) + [Level 5 Spell Slot](https://bg3.wiki/wiki/Spells#Spell_slots)
- **Details**: Range: 3 m (10 ft)

## At higher levels

Casting this spell at a higher level grants no additional benefit.

## Technical details

UID

`Target_AnimateDead_Ghoul`

Spell flags

[HasSomaticComponent](https://bg3.wiki/wiki/HasSomaticComponent_(spell_flag)), [HasVerbalComponent](https://bg3.wiki/wiki/HasVerbalComponent_(spell_flag)), [IgnorePreviouslyPickedEntities](https://bg3.wiki/wiki/IgnorePreviouslyPickedEntities_(spell_flag)), [IsSpell](https://bg3.wiki/wiki/IsSpell_(spell_flag))

## Creature: Ghoul (Animate Dead)

| [STR](https://bg3.wiki/wiki/Strength) **16** (+3) | [DEX](https://bg3.wiki/wiki/Dexterity) **17** (+3) | [CON](https://bg3.wiki/wiki/Constitution) **10** | [INT](https://bg3.wiki/wiki/Intelligence) **11** | [WIS](https://bg3.wiki/wiki/Wisdom) **10** | [CHA](https://bg3.wiki/wiki/Charisma) **8** (-1) |
|---|---|---|---|---|---|
| Duration | Duration | Duration | Until [long rest](https://bg3.wiki/wiki/Long_rest) | Until [long rest](https://bg3.wiki/wiki/Long_rest) | Until [long rest](https://bg3.wiki/wiki/Long_rest) |
| Hit Points | Hit Points | Hit Points | 35 | 35 | 35 |
| Armour Class | Armour Class | Armour Class | 17 | 17 | 17 |

- **[Claws](https://bg3.wiki/wiki/Claws_(Animate_Dead_Ghoul)) (Action)**: Lash out with deadly claws and possibly [Paralyse](https://bg3.wiki/wiki/Paralysed_(Condition)) the target.

- **[Devour](https://bg3.wiki/wiki/Devour_(Animate_Dead_Ghoul)) (Action)**: Bite a knocked down, prone, or sleeping target, and deal 3d10 + Strength Modifier [Slashing](https://bg3.wiki/wiki/Slashing) damage. Heal that many hit points.

## How to learn

This spell is a variation of:<br>[Animate Dead](https://bg3.wiki/wiki/Animate_Dead)

## Bugs

- Due to a coding error, ghouls summoned by a [Necromancy School](https://bg3.wiki/wiki/Necromancy_School) wizard with [Undead Thralls: Better Summons](https://bg3.wiki/wiki/Undead_Thralls:_Better_Summons), while affected by [Rejuvenating Miasma](https://bg3.wiki/wiki/Rejuvenating_Miasma), fail to spawn unless a corpse is targeted, wasting the spell slot used to cast Animate Dead.

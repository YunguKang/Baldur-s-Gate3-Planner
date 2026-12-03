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

**Animate Dead: Ghoul** is a [level 5 necromancy spell](../spells.md). This spell allows spellcasters to animate a corpse to create a [Ghoul (Animate Dead)](../../creatures/ghoul-animate-dead.md). Requires a corpse, and lasts until long rest.

## Description

Create a ghoul that specializes in melee combat.

The target must be a Medium or Small corpse.

## Properties

- **Cost**: [Action](../../core-rules/resources.md) + [Level 5 Spell Slot](../spells.md)
- **Details**: Range: 3 m (10 ft)

## At higher levels

Casting this spell at a higher level grants no additional benefit.

## Technical details

UID

`Target_AnimateDead_Ghoul`

Spell flags

[HasSomaticComponent](../technical/hassomaticcomponent-spell-flag.md), [HasVerbalComponent](../technical/hasverbalcomponent-spell-flag.md), [IgnorePreviouslyPickedEntities](../technical/ignorepreviouslypickedentities-spell-flag.md), [IsSpell](../technical/isspell-spell-flag.md)

## Creature: Ghoul (Animate Dead)

| [STR](../../core-rules/abilities/strength.md) **16** (+3) | [DEX](../../core-rules/abilities/dexterity.md) **17** (+3) | [CON](../../core-rules/abilities/constitution.md) **10** | [INT](../../core-rules/abilities/intelligence.md) **11** | [WIS](../../core-rules/abilities/wisdom.md) **10** | [CHA](../../core-rules/abilities/charisma.md) **8** (-1) |
|---|---|---|---|---|---|
| Duration | Duration | Duration | Until [long rest](../../core-rules/resting.md) | Until [long rest](../../core-rules/resting.md) | Until [long rest](../../core-rules/resting.md) |
| Hit Points | Hit Points | Hit Points | 35 | 35 | 35 |
| Armour Class | Armour Class | Armour Class | 17 | 17 | 17 |

- **[Claws](../../features/actions/claws-animate-dead-ghoul.md) (Action)**: Lash out with deadly claws and possibly [Paralyse](../../conditions/paralysed.md) the target.

- **[Devour](../../features/actions/devour-animate-dead-ghoul.md) (Action)**: Bite a knocked down, prone, or sleeping target, and deal 3d10 + Strength Modifier [Slashing](../../core-rules/damage-types/slashing.md) damage. Heal that many hit points.

## How to learn

This spell is a variation of:<br>[Animate Dead](../level-3/animate-dead.md)

## Bugs

- Due to a coding error, ghouls summoned by a [Necromancy School](../../classes/subclasses/necromancy-school.md) wizard with [Undead Thralls: Better Summons](../../features/passive/undead-thralls-better-summons.md), while affected by [Rejuvenating Miasma](../../conditions/rejuvenating-miasma.md), fail to spawn unless a corpse is targeted, wasting the spell slot used to cast Animate Dead.

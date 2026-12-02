---
id: animate-dead
title_en: Animate Dead
section: spells/level-3
source_url: https://bg3.wiki/wiki/Animate_Dead
source_revision: 439075
source_lastmod: '2026-11-28T13:23:21Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Spells
- Level 3 Spells
- Necromancy spells
- Spells that gain benefits at higher levels
- Spells that can be transcribed
- Actions
- Bugs
uids:
- Target_AnimateDead
properties:
  Cost: Action + Level 3 Spell Slot
  Details: 'Range: 3 m (10 ft)'
---

# Animate Dead

> This article is about the common spell available to players. For other uses, see [Animate Dead (disambiguation)](https://bg3.wiki/wiki/Animate_Dead_(disambiguation)).

**Animate Dead** is a [level 3 necromancy spell](../spells.md). It allows spellcasters to animate a corpse to create an [undead](../../races/undead.md) servant.

## Description

Animate a corpse to create an undead servant while not in combat.

The target must be a Medium or Small corpse.

## Properties

- **Cost**: [Action](../../core-rules/resources.md) + [Level 3 Spell Slot](../spells.md)
- **Details**: Range: 3 m (10 ft)

## At higher levels

- When the spell is cast at 4th Level, raise up to 3 [Skeletons](https://bg3.wiki/wiki/Animate_Dead:_Skeleton_Squad) or [Zombies](https://bg3.wiki/wiki/Animate_Dead:_Zombie_Battalion) instead of 1.
- When the spell is cast at 5th Level, raise a [Ghoul](https://bg3.wiki/wiki/Animate_Dead:_Ghoul) or [Flying Ghoul](https://bg3.wiki/wiki/Animate_Dead:_Flying_Ghoul).
- When the spell is cast at 6th Level, raise up to 3 [Ghouls](https://bg3.wiki/wiki/Animate_Dead:_Ghoul_Pack) or [Flying Ghouls](https://bg3.wiki/wiki/Animate_Dead:_Flying_Ghoul_Flock) instead of 1.

## Technical details

UID

`Target_AnimateDead`

Spell flags

[HasSomaticComponent](https://bg3.wiki/wiki/HasSomaticComponent_(spell_flag)), [HasVerbalComponent](https://bg3.wiki/wiki/HasVerbalComponent_(spell_flag)), [IsLinkedSpellContainer](https://bg3.wiki/wiki/IsLinkedSpellContainer_(spell_flag)), [IsSpell](https://bg3.wiki/wiki/IsSpell_(spell_flag))

## Variants

- [Animate Dead: Skeleton](https://bg3.wiki/wiki/Animate_Dead:_Skeleton)
- [Animate Dead: Zombie](https://bg3.wiki/wiki/Animate_Dead:_Zombie)
- [Animate Dead: Skeleton Squad](https://bg3.wiki/wiki/Animate_Dead:_Skeleton_Squad)
- [Animate Dead: Zombie Battalion](https://bg3.wiki/wiki/Animate_Dead:_Zombie_Battalion)
- [Animate Dead: Ghoul](https://bg3.wiki/wiki/Animate_Dead:_Ghoul)
- [Animate Dead: Flying Ghoul](https://bg3.wiki/wiki/Animate_Dead:_Flying_Ghoul)
- [Animate Dead: Ghoul Pack](https://bg3.wiki/wiki/Animate_Dead:_Ghoul_Pack)
- [Animate Dead: Flying Ghoul Flock](https://bg3.wiki/wiki/Animate_Dead:_Flying_Ghoul_Flock)

## How to learn

Classes:

- Class level 5: [Cleric](../../classes/cleric.md), [Wizard](../../classes/wizard.md), [Circle of the Spores](../../classes/subclasses/circle-of-the-spores.md) (Circle Spell), [Warlock](../../classes/warlock.md) (via [Pact of the Tome](../../features/passive/pact-of-the-tome.md) once per long rest), and [Death Domain](../../classes/subclasses/death-domain.md) (Domain Spell)
- Class level 6: [College of Lore](../../classes/subclasses/college-of-lore.md) (via [Magical Secrets](../../features/other/magical-secrets.md)) and [Necromancer](https://bg3.wiki/wiki/Necromancer) (via [Necromancy School](../../classes/subclasses/necromancy-school.md))
- Class level 9: [Oathbreaker](../../classes/subclasses/oathbreaker.md) (Oath Spell)
- Class level 10: [Bard](../../classes/bard.md) (via [Magical Secrets](../../features/other/magical-secrets.md))

Granted by items:

- [Circle of Bones](../../equipment/headwear/circle-of-bones.md) (Recharge: [Long rest](../../core-rules/resting.md))

Other ways to learn:

- [Wizards](../../classes/wizard.md) with a [Level 3 Spell Slot](../spells.md) can [transcribe](../../core-rules/transcribing-scrolls.md) a [Scroll of Animate Dead](https://bg3.wiki/wiki/Scroll_of_Animate_Dead) to their spellbooks.

## Notes

- Each individual caster can only have one instance of this spell active at a time, no matter which version is used. Casting it again while an undead summons is already present dismisses the previous one.
- Wizards with the Necromancy School subclass can raise an additional undead for each level and version of the spell.
- None of these summoned undead have melee weapons, so they are not affected by [Aura of Hate](../../features/actions/aura-of-hate.md) from Oathbreaker Paladin.
- A Sorcerer may apply [Twinned Spell](../../features/passive/metamagic-twinned-spell.md) on a casting of Animate Dead from a Scroll, but only one creature is raised; the other is immediately destroyed as if the caster had cast two instances, wasting [Sorcery Points](../../core-rules/sorcery-point.md) in the process.
- If the caster unprepares this spell, the summoned undead will remain.
- A corpse can be reused multiple times for raising undead.

## Bugs

- When selecting between variants, the controller UI incorrectly indicates that the spell targets three corpses by default.

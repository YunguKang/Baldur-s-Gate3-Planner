---
id: magic-missile-illithid-arcanist
title_en: Magic Missile (Illithid Arcanist)
section: spells/level-1
source_url: https://bg3.wiki/wiki/Magic_Missile_(Illithid_Arcanist)
source_revision: 448986
source_lastmod: '2026-11-28T13:29:06Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Spells
- Level 1 Spells
- Evocation spells
- Actions
- Sources of Force damage
- Bugs
uids:
- Projectile_MagicMissile_MindFlayer
properties:
  Cost: Action
  'Damage: 36~54': 6d4 + 30 Force (1d4 + 5 Force per projectile)
  Details: 'Range: 30 m (100 ft)'
---

# Magic Missile (Illithid Arcanist)

**Magic Missile** is a [level 1 evocation spell](https://bg3.wiki/wiki/Spells). It is a version of [Magic Missile](https://bg3.wiki/wiki/Magic_Missile) unique to [Illithid Arcanists](https://bg3.wiki/wiki/Illithid_Arcanist) that is roughly equivalent to the normal spell upcast to level 4. It cannot be learned by party members.

## Description

Create six darts of magical force, each dealing 1d4 + 5 [Force](https://bg3.wiki/wiki/Force) damage to its target.

The darts always hit their target, and can each be targeted individually.

## Properties

- **Cost**: [Action](https://bg3.wiki/wiki/Resources#Action)
- **Damage: 36~54**: 6d4 + 30 [Force](https://bg3.wiki/wiki/Force) (1d4 + 5 [Force](https://bg3.wiki/wiki/Force) per projectile)
- **Details**: Range: 30 m (100 ft)

## At higher levels

Casting this spell at a higher level grants no additional benefit.

## Technical details

UID

`Projectile_MagicMissile_MindFlayer`

Spell flags

[HasHighGroundRangeExtension](https://bg3.wiki/wiki/HasHighGroundRangeExtension_(spell_flag)), [HasSomaticComponent](https://bg3.wiki/wiki/HasSomaticComponent_(spell_flag)), [HasVerbalComponent](https://bg3.wiki/wiki/HasVerbalComponent_(spell_flag)), [IsHarmful](https://bg3.wiki/wiki/IsHarmful_(spell_flag)), [IsSpell](https://bg3.wiki/wiki/IsSpell_(spell_flag)), [RangeIgnoreVerticalThreshold](https://bg3.wiki/wiki/RangeIgnoreVerticalThreshold_(spell_flag))

## How to learn

Used by creatures: [Illithid Arcanist](https://bg3.wiki/wiki/Illithid_Arcanist)

## Notes

- The range of this spell is exceptionally long at 30 m (100 ft). This allows the [Illithid Arcanists](https://bg3.wiki/wiki/Illithid_Arcanist) to target the party from far in the backline.
- While this is only classified as a level 1 spell, it is equivalent to a normal [Magic Missile](https://bg3.wiki/wiki/Magic_Missile) cast at 4th level (six projectiles).
- Illithid Arcanists also have [Empowered Evocation](https://bg3.wiki/wiki/Empowered_Evocation) adding +4 damage to each missile. This is not reflected in the in-game tooltip.

## Bugs

- Due to an incomplete list of spell checks, [Shield](https://bg3.wiki/wiki/Shield_(spell)) will not reduce the damage of these magic missiles for the rest of the turn *after* Shield is used as a reaction.

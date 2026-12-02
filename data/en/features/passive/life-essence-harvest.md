---
id: life-essence-harvest
title_en: Life Essence Harvest
section: features/passive
source_url: https://bg3.wiki/wiki/Life_Essence_Harvest
source_revision: 444877
source_lastmod: '2026-11-28T13:22:32Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Passive item features
- Bugs
- Passive features
uids:
- MAG_GreaterNecromancyStaff_LifeEssenceHarvest_Passive
---

# Life Essence Harvest

**Life Essence Harvest** is a passive feature that causes creatures killed by spells to give the wielder Spell Slots. They can only be used for Necromancy Spells.

## Description

When the wielder kills a hostile creature with a spell, they greedily absorb its energy and gain [Life Essence](../../conditions/life-essence.md) until their next Long Rest.

## Technical details

UID

`MAG_GreaterNecromancyStaff_LifeEssenceHarvest_Passive`

Stats functor context: `OnDamage`

## Condition: Life Essence

**[Life Essence](../../conditions/life-essence.md)**

Duration: Until [long rest](../../core-rules/resting.md)

- Affected entity has absorbed a creature's essence. It can use that essence to cast any [Necromancy spell](../../lists/necromancy.md) without consuming a [spell slot](../../spells/spells.md).

## How to learn

Granted by the weapons:

- [Staff of Cherished Necromancy](../../equipment/weapons/staff-of-cherished-necromancy.md)

Used by creatures:

- [Mystic Carrion](../../creatures/mystic-carrion.md)

## Notes

- Life Essence Harvest has no cooldown and can be triggered without limit.
- Killing a creature with a spell granted from [Life Essence](../../conditions/life-essence.md) does not provide a new charge of [Life Essence](../../conditions/life-essence.md).
- Indirect spell damage from sources like [Spirit Guardians](../../spells/level-3/spirit-guardians.md) does not provide a charge of [Life Essence](../../conditions/life-essence.md) when killing a hostile creature.
- Per the `GreaterNecromancySpellFilter()` script in `Mods/Shared/Scripts/thoth/helpers/CommonConditions.khn`, this effect is intended to allow the casting of an extra Necromancy spell only if the spell level is equal to or lower than the number of Life Essence turns the wielder has. However, this restriction is currently non-functional, and any level of Necromancy spell can be cast using the effect. Though none of the tooltips explicitly mention this functionality, Life Essence displays the number of turns the wielder has on its tooltip.

## Bugs

- Casting a Necromancy cantrip consumes the Life Essence Harvest charge, even though the character's cast bar does not highlight the cantrip to indicate it will use the effect.

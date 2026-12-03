---
id: shadow-cursed-undead-condition
title_en: Shadow-Cursed Undead (condition)
section: conditions
source_url: https://bg3.wiki/wiki/Shadow-Cursed_Undead_(condition)
source_revision: 447816
source_lastmod: '2026-11-28T13:54:32Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Has stack ID
- No status groups (temp)
- No tick type (temp)
- No stack priority (temp)
- Has stack type
- Has status properties
- Conditions
uids:
- SCL_SHADOW_CURSE_UNDEAD
- SCL_SHADOW_CURSE_UNDEAD_HALSINLAKESIDE
- SCL_SHADOW_CURSE_UNDEAD_NEW
- SCL_SHADOW_CURSE_UNDEAD
---

# Shadow-Cursed Undead (condition)

**Shadow-Cursed Undead**

- Those who die in the shadows are cursed to remain there forever.
- These undead have reduced [Hit Points](../core-rules/hit-points.md) and [Strength](../core-rules/abilities/strength.md), are [Resistant](../core-rules/damage.md) to [Necrotic](../core-rules/damage-types/necrotic.md) damage and cannot use [Spells](../spells/spells.md) or [Weapon Actions](../features/actions/weapon-actions.md).

## Technical details

UIDs

`SCL_SHADOW_CURSE_UNDEAD`

`SCL_SHADOW_CURSE_UNDEAD_HALSINLAKESIDE`

`SCL_SHADOW_CURSE_UNDEAD_NEW`

[Stack ID](../core-rules/conditions.md): `SCL_SHADOW_CURSE_UNDEAD`

[If already applied](../core-rules/conditions.md): do not apply

[More properties](../core-rules/conditions.md): [ApplyToDead](technical/status-properties-applytodead.md), [DisableCombatlog](technical/status-properties-disablecombatlog.md), [DisableOverhead](technical/status-properties-disableoverhead.md), [DisablePortraitIndicator](technical/status-properties-disableportraitindicator.md), [IgnoreResting](technical/status-properties-ignoreresting.md), [LoseControl](technical/status-properties-losecontrol.md)

## Notes

- An affected party member is fully controlled by the game's AI, which may behave in unexpected ways.
- Attacks by affected entities deal an additional 2d4+2 [Necrotic](../core-rules/damage-types/necrotic.md) damage.
- Creature type and race are changed to [undead](../races/undead.md) [zombie](../races/zombie.md). Reverts back to original type and race when creature loses this condition.
- ⚠️This condition is removed along with the [Polymorphed_(condition)](polymorphed.md) condition if you damage an object that has been transformed into a sheep (works in patch #6).

## Sources of Shadow-Cursed Undead

- [Umbral Influx](umbral-influx.md)
- [Shadow Curse](../lore/shadow-curse.md)

## Creatures with Shadow-Cursed Undead

- [Cursed Kuo-Toa (melee)](../creatures/cursed-kuo-toa-melee.md)
- [Cursed Kuo-Toa (ranged)](../creatures/cursed-kuo-toa-ranged.md)
- [Cursed Kuo-Toa Chief](../creatures/cursed-kuo-toa-chief.md)
- [Shadow-Cursed Flaming Fist](../creatures/shadow-cursed-flaming-fist.md)
- [Shadow-Cursed Githyanki Warrior](../creatures/shadow-cursed-githyanki-warrior.md)
- [Shadow-Cursed Harper](../creatures/shadow-cursed-harper.md)
- [Shadow-Cursed Pilgrim](../creatures/shadow-cursed-pilgrim.md)
- [Shadow-Cursed Raven](../creatures/shadow-cursed-raven.md)
- [Shadow-Cursed Zealot](../creatures/shadow-cursed-zealot.md)

## Brief preview

Reduced hit points and Strength, resistant to Necrotic damage and cannot use spells or weapon actions.

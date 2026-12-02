---
id: great-weapon-master-bonus-attack
title_en: 'Great Weapon Master: Bonus Attack'
section: features/passive
source_url: https://bg3.wiki/wiki/Great_Weapon_Master:_Bonus_Attack
source_revision: 438971
source_lastmod: '2026-11-28T13:23:04Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Bugs
- Passive features
uids:
- GreatWeaponMaster_BonusAttack
---

# Great Weapon Master: Bonus Attack

> See also: [Great Weapon Master: All In](great-weapon-master-all-in.md)

**Great Weapon Master: Bonus Attack** is a [passive feature](../../core-rules/passive-feature.md) granted by the [Great Weapon Master](../../feats/feats.md) feat. It allows a character to use a [bonus action](../../core-rules/resources.md) to make an additional melee attack during the same turn they land a [critical hit](../../core-rules/critical-hit.md) or kill another creature with a melee weapon.

## Description

When you land a [critical hit](../../core-rules/critical-hit.md) or kill a target with a [melee weapon attack](../../core-rules/attacks.md), you can make another melee weapon attack as a [bonus action](../../core-rules/resources.md) that turn.

## Technical details

UID

`GreatWeaponMaster_BonusAttack`

Property flags: Highlighted

Stats functor context: `OnAttack`

## Condition: Great Weapon Master: Bonus Attack

**[Great Weapon Master: Bonus Attack](https://bg3.wiki/wiki/Great_Weapon_Master:_Bonus_Attack_(condition))**

Duration: 1 turn

- Can make a melee attack as a [Bonus Action](../../core-rules/resources.md).

## How to learn

Granted by the feats: [Great Weapon Master](../../feats/feats.md)

Used by creatures:

- [Baretha](../../creatures/baretha.md), [Dead Whitburn Servant](https://bg3.wiki/wiki/Dead_Whitburn_Servant), [Ebber](https://bg3.wiki/wiki/Ebber), [Fry](https://bg3.wiki/wiki/Fry), [Goodge](https://bg3.wiki/wiki/Goodge), [Gravedigger Karcen](https://bg3.wiki/wiki/Gravedigger_Karcen), [Gyordi](https://bg3.wiki/wiki/Gyordi), [Lady Ague](https://bg3.wiki/wiki/Lady_Ague), [Lady Quinsy](https://bg3.wiki/wiki/Lady_Quinsy), [Marcus Falgor](../../creatures/marcus-falgor.md), [Matthew](https://bg3.wiki/wiki/Matthew), [Preyn](https://bg3.wiki/wiki/Preyn), [Watcher Guardian](https://bg3.wiki/wiki/Watcher_Guardian)

## Notes

- This passive can trigger using any melee weapon and does not require a [Two-Handed](../../equipment/weapon-properties/two-handed.md) or [Versatile](../../equipment/weapon-properties/versatile.md) weapon. The [Great Weapon Master: Bonus Attack](https://bg3.wiki/wiki/Great_Weapon_Master:_Bonus_Attack_(attack)) can also be made with any melee weapon.
- [Great Weapon Master: All In](great-weapon-master-all-in.md) does not need to be enabled for this passive to trigger.
- Defeating a creature with [Non-Lethal Damage](https://bg3.wiki/wiki/Non-Lethal_Damage) also triggers this passive.
- This passive can be triggered multiple times in one turn, but cannot be triggered by Great Weapon Master: Bonus Attack.
- Reducing a creature protected by [Death Ward](https://bg3.wiki/wiki/Death_Ward_(condition)) to 0 hit points without killing it still grants [Great Weapon Master: Bonus Attack](https://bg3.wiki/wiki/Great_Weapon_Master:_Bonus_Attack_(condition)).

## Bugs

- If a character makes an attack that either starts a combat or makes the character [join the first round of an in-progress combat](../../core-rules/initiative.md), and the attack triggers the [Great Weapon Master: Bonus Attack](https://bg3.wiki/wiki/Great_Weapon_Master:_Bonus_Attack_(condition)) condition, then that condition is removed as soon as the character's turn starts. This effectively means such attacks do not grant Great Weapon Master: Bonus Attack.
- Killing a [druid](../../classes/druid.md) with the very next attack after the druid lost their [Wild Shape](../actions/wild-shape.md) form, but before that druid's next turn, does not trigger this feature.

## Brief preview

Upon landing a [crit](../../core-rules/critical-hit.md) or killing a target with a melee weapon attack, can make another melee weapon attack as a [bonus action](../../core-rules/resources.md).

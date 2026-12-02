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

> See also: [Great Weapon Master: All In](https://bg3.wiki/wiki/Great_Weapon_Master:_All_In)

**Great Weapon Master: Bonus Attack** is a [passive feature](https://bg3.wiki/wiki/Passive_feature) granted by the [Great Weapon Master](https://bg3.wiki/wiki/Great_Weapon_Master) feat. It allows a character to use a [bonus action](https://bg3.wiki/wiki/Bonus_action) to make an additional melee attack during the same turn they land a [critical hit](https://bg3.wiki/wiki/Critical_hit) or kill another creature with a melee weapon.

## Description

When you land a [critical hit](https://bg3.wiki/wiki/Critical_hit) or kill a target with a [melee weapon attack](https://bg3.wiki/wiki/Attacks), you can make another melee weapon attack as a [bonus action](https://bg3.wiki/wiki/Bonus_action) that turn.

## Technical details

UID

`GreatWeaponMaster_BonusAttack`

Property flags: Highlighted

Stats functor context: `OnAttack`

## Condition: Great Weapon Master: Bonus Attack

**[Great Weapon Master: Bonus Attack](https://bg3.wiki/wiki/Great_Weapon_Master:_Bonus_Attack_(condition))**

Duration: 1 turn

- Can make a melee attack as a [Bonus Action](https://bg3.wiki/wiki/Resources#Bonus_Action).

## How to learn

Granted by the feats: [Great Weapon Master](https://bg3.wiki/wiki/Great_Weapon_Master)

Used by creatures:

- [Baretha](https://bg3.wiki/wiki/Baretha), [Dead Whitburn Servant](https://bg3.wiki/wiki/Dead_Whitburn_Servant), [Ebber](https://bg3.wiki/wiki/Ebber), [Fry](https://bg3.wiki/wiki/Fry), [Goodge](https://bg3.wiki/wiki/Goodge), [Gravedigger Karcen](https://bg3.wiki/wiki/Gravedigger_Karcen), [Gyordi](https://bg3.wiki/wiki/Gyordi), [Lady Ague](https://bg3.wiki/wiki/Lady_Ague), [Lady Quinsy](https://bg3.wiki/wiki/Lady_Quinsy), [Marcus Falgor](https://bg3.wiki/wiki/Marcus_Falgor), [Matthew](https://bg3.wiki/wiki/Matthew), [Preyn](https://bg3.wiki/wiki/Preyn), [Watcher Guardian](https://bg3.wiki/wiki/Watcher_Guardian)

## Notes

- This passive can trigger using any melee weapon and does not require a [Two-Handed](https://bg3.wiki/wiki/Two-Handed) or [Versatile](https://bg3.wiki/wiki/Versatile) weapon. The [Great Weapon Master: Bonus Attack](https://bg3.wiki/wiki/Great_Weapon_Master:_Bonus_Attack_(attack)) can also be made with any melee weapon.
- [Great Weapon Master: All In](https://bg3.wiki/wiki/Great_Weapon_Master:_All_In) does not need to be enabled for this passive to trigger.
- Defeating a creature with [Non-Lethal Damage](https://bg3.wiki/wiki/Non-Lethal_Damage) also triggers this passive.
- This passive can be triggered multiple times in one turn, but cannot be triggered by Great Weapon Master: Bonus Attack.
- Reducing a creature protected by [Death Ward](https://bg3.wiki/wiki/Death_Ward_(condition)) to 0 hit points without killing it still grants [Great Weapon Master: Bonus Attack](https://bg3.wiki/wiki/Great_Weapon_Master:_Bonus_Attack_(condition)).

## Bugs

- If a character makes an attack that either starts a combat or makes the character [join the first round of an in-progress combat](https://bg3.wiki/wiki/Initiative#Joining_combat_late), and the attack triggers the [Great Weapon Master: Bonus Attack](https://bg3.wiki/wiki/Great_Weapon_Master:_Bonus_Attack_(condition)) condition, then that condition is removed as soon as the character's turn starts. This effectively means such attacks do not grant Great Weapon Master: Bonus Attack.
- Killing a [druid](https://bg3.wiki/wiki/Druid) with the very next attack after the druid lost their [Wild Shape](https://bg3.wiki/wiki/Wild_Shape) form, but before that druid's next turn, does not trigger this feature.

## Brief preview

Upon landing a [crit](https://bg3.wiki/wiki/Critical_hit) or killing a target with a melee weapon attack, can make another melee weapon attack as a [bonus action](https://bg3.wiki/wiki/Bonus_action).

---
id: addfalldamageonland-spell-flag
title_en: AddFallDamageOnLand (spell flag)
section: spells/technical
source_url: https://bg3.wiki/wiki/AddFallDamageOnLand_(spell_flag)
source_revision: 279122
source_lastmod: '2026-11-26T18:32:52Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Spell flags
---

# AddFallDamageOnLand (spell flag)

**AddFallDamageOnLand** is a [spell flag](https://bg3.wiki/wiki/Spell_flag) which determines whether [fall damage](https://bg3.wiki/wiki/Fall_damage) can be caused by an action. If set, sufficient vertical will deal fall damage according to the falling damage rules. This flag is set on most jump abilities and most actions which forcibly move a target.

Movement, forced or otherwise, caused by actions without this flag will not trigger fall damage. Examples of such movement abilities include [Diving Strike](../../features/actions/diving-strike.md) or any form of [Fly](../../features/actions/fly-class-action.md). For forced movement abilities, this flag is fairly consistently applied, but there are a few exceptions such as:

- [Black Hole](../../features/illithid-powers/black-hole.md)
- [Water Whip: Pull](../../features/actions/water-whip-pull.md)
- [Storm's Fury](../../features/actions/storms-fury.md)
- [Claws (Badger)](../../features/actions/claws-badger.md)
- [Claws (Owlbear)](../../features/actions/claws-owlbear.md)
- [Zephyr Flash](../../features/actions/zephyr-flash.md)
- [Grand Slam](../../features/actions/grand-slam.md)

Because they are missing this spell flag, these actions *cannot* cause fall damage when pushing or pulling targets off ledges.

The behaviour of chasms is not affected by this flag.

## List of actions with AddFallDamageOnLand

| Name | Type | Cost/Recharge | Range/Area | Roll | Effect |
|---|---|---|---|---|---|
| [Absolute Power](../../features/actions/absolute-power.md) | Weapon action | Action[Short rest](../../core-rules/resting.md) | Weapon | Melee Weapon [Attack Roll](../../core-rules/attacks.md)[STR](../../core-rules/abilities/strength.md) [Save](../../core-rules/saving-throws.md) | Normal weapon damage+ [Strength modifier](../../core-rules/abilities/strength.md) [Weapon](../../equipment/weapons/weapons.md)+ 1d6 [Force](../../core-rules/damage-types/force.md) |
| [Adhesive Whip](../../features/actions/adhesive-whip.md) | Action | Bonus Action | 15 m (50 ft) | [DEX](../../core-rules/abilities/dexterity.md) [Save](../../core-rules/saving-throws.md) | Applies [Prone](../../conditions/prone.md) |
| [Arachnid Jump](../../features/actions/arachnid-jump.md) | Action | Bonus ActionPer turn | 18 m (60 ft) | - |  |
| [Boot of the Giants](../../features/actions/boot-of-the-giants.md) | Action | Bonus Action | 1.5 m (5 ft) | - | Unarmed [Bludgeoning](../../core-rules/damage-types/bludgeoning.md) |
| [Brutal Leap](../../features/actions/brutal-leap.md) | Action | Bonus Action + Movement SpeedPer turn | 9 m (30 ft)3 m (10 ft) (Radius) | [STR](../../core-rules/abilities/strength.md) [Save](../../core-rules/saving-throws.md) | Applies [Prone](../../conditions/prone.md) |
| [Bull Rush](../../features/actions/bull-rush.md) | Action | Action + Movement SpeedPer turn | 9 m (30 ft) (Line) | [STR](../../core-rules/abilities/strength.md) [Save](../../core-rules/saving-throws.md) |  |
| [Charge (Minotaur)](../../features/actions/charge-minotaur.md) | Action | Action + Movement SpeedPer turn | 12 m (40 ft) (Line) | [Attack Roll](../../core-rules/attacks.md)[STR](../../core-rules/abilities/strength.md) [Save](../../core-rules/saving-throws.md) | 4d8 + 4 [Piercing](../../core-rules/damage-types/piercing.md)Applies [Prone](../../conditions/prone.md) |
| [Charger: Shove](../../features/actions/charger-shove.md) | Weapon action | Action + Bonus Action | 9 m (30 ft) | - |  |
| [Concussive Burst](../../features/actions/concussive-burst.md) | Action | ActionPer turn | 1.5 m (5 ft)8 m (27 ft) (Cone) | [Attack Roll](../../core-rules/attacks.md) | 5d8 [Thunder](../../core-rules/damage-types/thunder.md) |
| [Dethrone](../level-5/dethrone.md) | Level 5 spell | Action + Level 5 Spell Slot[Long rest](../../core-rules/resting.md) | 30 m (100 ft) | [CON](../../core-rules/abilities/constitution.md) [Save](../../core-rules/saving-throws.md) | 10d6 + 20 [Necrotic](../../core-rules/damage-types/necrotic.md) |
| [Drunken Inhale](../level-1/drunken-inhale.md) | Level 1 spell | Action | Self5 m (17 ft) (Cone) | [CON](../../core-rules/abilities/constitution.md) [Save](../../core-rules/saving-throws.md) | 4d8 [Poison](../../core-rules/damage-types/poison.md)Applies [Drunk](../../conditions/drunk.md) |
| [Eldritch Blast](../level-0/eldritch-blast.md) | Cantrip | Action | 18 m (60 ft) | [Attack Roll](../../core-rules/attacks.md) | 1d10 [Force](../../core-rules/damage-types/force.md) |
| [Enhanced Jump](../../features/actions/enhanced-jump.md) | Action | Bonus Action + Movement Speed | 13 m (43 ft) | - |  |
| [Enraged Throw](../../features/actions/enraged-throw.md) | Action | Bonus Action | 18 m (60 ft) | [Attack Roll](../../core-rules/attacks.md) | Normal weapon damageApplies [Prone](../../conditions/prone.md) |
| [Explosion (Firewine Barrel)](../../features/actions/explosion-firewine-barrel.md) | Action | - | 4 m (13 ft) (Radius) | [DEX](../../core-rules/abilities/dexterity.md) [Save](../../core-rules/saving-throws.md) | 4d6 [Fire](../../core-rules/damage-types/fire.md) (halved on save) |
| [Explosion (Oil Barrel)](../../features/actions/explosion-oil-barrel.md) | Action | - | 6 m (20 ft) (Radius) | [DEX](../../core-rules/abilities/dexterity.md) [Save](../../core-rules/saving-throws.md) | 6d6 [Fire](../../core-rules/damage-types/fire.md) (halved on save) |
| [Explosion (Smokepowder Barrel)](../../features/actions/explosion-smokepowder-barrel.md) | Action | - | 6 m (20 ft) (Radius) | [DEX](../../core-rules/abilities/dexterity.md) [Save](../../core-rules/saving-throws.md) | 4d4 + 18 [Force](../../core-rules/damage-types/force.md) (halved on save) |
| [Explosion (Smokepowder Satchel)](../../features/actions/explosion-smokepowder-satchel.md) | Action | - | 6 m (20 ft) (Radius) | [DEX](../../core-rules/abilities/dexterity.md) [Save](../../core-rules/saving-throws.md) | 3d4 + 9 [Force](../../core-rules/damage-types/force.md) (halved on save) |
| [Finger of Death](../level-7/finger-of-death.md) | Level 7 spell | ActionPer turn | 30 m (100 ft) | [CON](../../core-rules/abilities/constitution.md) [Save](../../core-rules/saving-throws.md) | 7d8 + 30 [Necrotic](../../core-rules/damage-types/necrotic.md) |
| [Fist of Four Thunders](../../features/actions/fist-of-four-thunders.md) | Action | Action + 2 Ki Point | 5 m (17 ft) (Cube) | [CON](../../core-rules/abilities/constitution.md) [Save](../../core-rules/saving-throws.md) | 2d8 [Thunder](../../core-rules/damage-types/thunder.md) |
| [Fist of Unbroken Air](../../features/actions/fist-of-unbroken-air.md) | Action | Action + 2 Ki Point | 9 m (30 ft) | [STR](../../core-rules/abilities/strength.md) [Save](../../core-rules/saving-throws.md) | 3d10 [Bludgeoning](../../core-rules/damage-types/bludgeoning.md)Applies [Prone](../../conditions/prone.md) and [Martial Arts: Unarmed Strike](../../conditions/martial-arts-unarmed-strike.md) |
| [Flurry of Blows: Push](../../features/actions/flurry-of-blows-push.md) | Action | Bonus Action + Ki Point | 1.5 m (5 ft) | Melee Unarmed [Attack Roll](../../core-rules/attacks.md)[STR](../../core-rules/abilities/strength.md) [Save](../../core-rules/saving-throws.md) | Unarmed [Bludgeoning](../../core-rules/damage-types/bludgeoning.md)+ Unarmed [Bludgeoning](../../core-rules/damage-types/bludgeoning.md) |
| [Force Tunnel](../../features/illithid-powers/force-tunnel.md) | Action | Action[Short rest](../../core-rules/resting.md) | 9 m (30 ft) (Line) | - |  |
| [Forceful Throw](../../features/actions/forceful-throw.md) | Action | Action | 18 m (60 ft)1 m (3 ft) (Radius) | [DEX](../../core-rules/abilities/dexterity.md) [Save](../../core-rules/saving-throws.md) | 1d10 [Bludgeoning](../../core-rules/damage-types/bludgeoning.md)Applies [Prone](../../conditions/prone.md) |
| [Gale (class action)](../../features/actions/gale-class-action.md) | Action | Action | 6 m (20 ft) (Cone) | [DEX](../../core-rules/abilities/dexterity.md) [Save](../../core-rules/saving-throws.md) | Applies [Prone](../../conditions/prone.md) |
| [Gore (Minotaur)](../../features/actions/gore-minotaur.md) | Action | Action | 1.5 m (5 ft) | Melee Unarmed [Attack Roll](../../core-rules/attacks.md)[STR](../../core-rules/abilities/strength.md) [Save](../../core-rules/saving-throws.md) | 2d10 + [Strength modifier](../../core-rules/abilities/strength.md) [Piercing](../../core-rules/damage-types/piercing.md) |
| [Grasping Appendage](../../features/actions/grasping-appendage.md) | Action | Per turn | 18 m (60 ft) | - |  |
| [Grave Repulsion](../level-1/grave-repulsion.md) | Level 1 spell | - | 1.5 m (5 ft)5 m (17 ft) (Cube) | [CON](../../core-rules/abilities/constitution.md) [Save](../../core-rules/saving-throws.md) | 3d8 [Necrotic](../../core-rules/damage-types/necrotic.md) ([DC](../../core-rules/dice-rolls.md) 15 [Constitution](../../core-rules/abilities/constitution.md) [Saving Throw](../../core-rules/saving-throws.md) to halve) |
| [Gust of Wind](../level-2/gust-of-wind.md) | Level 2 spell | Action + Level 2 Spell Slot | Self12 m (40 ft) (Line) | [STR](../../core-rules/abilities/strength.md) [Save](../../core-rules/saving-throws.md) | Applies [Off Balance](../../conditions/off-balance.md) |
| [Hook (class action)](../../features/actions/hook-class-action.md) | Action | Action | 1.5 m (5 ft) | Melee Unarmed [Attack Roll](../../core-rules/attacks.md)[CON](../../core-rules/abilities/constitution.md) [Save](../../core-rules/saving-throws.md) | 2d6 + [Strength or Dexterity modifier](../../equipment/weapon-properties/finesse.md) [Piercing](../../core-rules/damage-types/piercing.md)Applies [Bleeding](../../conditions/bleeding.md) |
| [Hordestrike](../level-4/hordestrike.md) | Level 4 spell | Per turn | 16 m (53 ft) | [DEX](../../core-rules/abilities/dexterity.md) [Save](../../core-rules/saving-throws.md) | 4d8 [Force](../../core-rules/damage-types/force.md)Applies [Bane](../../conditions/bane-condition.md) |
| [Improvised Melee Weapon (Bonus Action)](../../features/actions/improvised-melee-weapon-bonus-action.md) | Action | Bonus Action | 1.5 m (5 ft) | [Attack Roll](../../core-rules/attacks.md) | Object [Bludgeoning](../../core-rules/damage-types/bludgeoning.md)Applies [Prone](../../conditions/prone.md) |
| [Improvised Melee Weapon](../../features/actions/improvised-melee-weapon.md) | Action | Action | 1.5 m (5 ft) | [Attack Roll](../../core-rules/attacks.md) | Object [Bludgeoning](../../core-rules/damage-types/bludgeoning.md)Applies [Prone](../../conditions/prone.md) |
| [Ironbound Pursuit](../../features/actions/ironbound-pursuit.md) | Action | Action | 1.5 m (5 ft) | [DEX](../../core-rules/abilities/dexterity.md) [Save](../../core-rules/saving-throws.md) | 3d8 + [Strength modifier](../../core-rules/abilities/strength.md) [Bludgeoning](../../core-rules/damage-types/bludgeoning.md)Applies [Prone](../../conditions/prone.md) |
| [Jump (Running)](../../features/actions/jump-running.md) | Action | Per turn | [Jump](../../features/actions/jump.md) | - |  |
| [Jump](../../features/actions/jump.md) | Action | Bonus Action + Movement Speed | 4.5 m (15 ft) | - |  |
| [Mechanical Throw](../../features/actions/mechanical-throw.md) | Action | Bonus Action | 18 m (60 ft) | [Attack Roll](../../core-rules/attacks.md) |  |
| [Mobile Flourish (Melee)](../../features/actions/mobile-flourish-melee.md) | Weapon action | Action + Bardic Inspiration | Weapon | Melee Weapon [Attack Roll](../../core-rules/attacks.md) | Normal weapon damage+ 1d6 [Weapon](../../equipment/weapons/weapons.md)Applies [Mobile Flourish Target](../../conditions/mobile-flourish-target-condition.md) and [Mobile Flourish](../../conditions/mobile-flourish.md) |
| [Mobile Flourish (Ranged)](../../features/actions/mobile-flourish-ranged.md) | Weapon action | Action + Bardic Inspiration | Weapon | Ranged Weapon [Attack Roll](../../core-rules/attacks.md) | Normal weapon damage+ 1d6 [Weapon](../../equipment/weapons/weapons.md)Applies [Mobile Flourish Target](../../conditions/mobile-flourish-target-condition.md) and [Mobile Flourish](../../conditions/mobile-flourish.md) |
| [Pluck Soul](../../features/actions/pluck-soul.md) | Action | Action | 18 m (60 ft) | [CON](../../core-rules/abilities/constitution.md) [Save](../../core-rules/saving-throws.md) | 1d6 + Summoner's Charisma modifier [Necrotic](../../core-rules/damage-types/necrotic.md) |
| [Primal Stampede](../../features/actions/primal-stampede.md) | Action | Action + Movement Speed | 9 m (30 ft) (Line) | Melee Unarmed [Attack Roll](../../core-rules/attacks.md)[STR](../../core-rules/abilities/strength.md) [Save](../../core-rules/saving-throws.md) | 1d4 + [Strength modifier](../../core-rules/abilities/strength.md) [Bludgeoning](../../core-rules/damage-types/bludgeoning.md)Applies [Prone](../../conditions/prone.md) |
| [Psionic Pull](../../features/actions/psionic-pull.md) | Action | Bonus Action[Short rest](../../core-rules/resting.md) | 18 m (60 ft) | - |  |
| [Pulling Web](../level-0/pulling-web.md) | Cantrip | Action | 9 m (30 ft) | - | 1d6 [Piercing](../../core-rules/damage-types/piercing.md) |
| [Pushing Attack (Melee)](../../features/actions/pushing-attack-melee.md) | Weapon action | Action + Superiority Die | Weapon | [Attack Roll](../../core-rules/attacks.md)[STR](../../core-rules/abilities/strength.md) [Save](../../core-rules/saving-throws.md) | Normal weapon damage+ [Superiority Die](https://bg3.wiki/wiki/Battlemaster#Superiority_dice) |
| [Pushing Attack (Titanstring Bow)](../../features/actions/pushing-attack-titanstring-bow.md) | Weapon action | Action[Short rest](../../core-rules/resting.md) | Weapon | [Attack Roll](../../core-rules/attacks.md)[STR](../../core-rules/abilities/strength.md) [Save](../../core-rules/saving-throws.md) | Normal weapon damage |
| [Pushing Attack (Ranged)](../../features/actions/pushing-attack-ranged.md) | Weapon action | Action + Superiority Die | Weapon | [Attack Roll](../../core-rules/attacks.md)[STR](../../core-rules/abilities/strength.md) [Save](../../core-rules/saving-throws.md) | Normal weapon damage+ [Superiority Die](https://bg3.wiki/wiki/Battlemaster#Superiority_dice) |
| [Reposition Malefactor (Steel Watcher)](../../features/actions/reposition-malefactor-steel-watcher.md) | Action | Action | 14 m (47 ft) | [DEX](../../core-rules/abilities/dexterity.md) [Save](../../core-rules/saving-throws.md) | 3d8 [Bludgeoning](../../core-rules/damage-types/bludgeoning.md) |
| [Reposition Malefactor](../../features/actions/reposition-malefactor.md) | Weapon action | Action | Weapon | [DEX](../../core-rules/abilities/dexterity.md) [Save](../../core-rules/saving-throws.md) | 1/2 Normal weapon damage |
| [Repulsor (Dror Ragzlin)](../../features/actions/repulsor-dror-ragzlin.md) | Action | Bonus ActionPer turn | Self6 m (20 ft) (Radius) | [STR](../../core-rules/abilities/strength.md) [Save](../../core-rules/saving-throws.md) | 1d6 [Force](../../core-rules/damage-types/force.md) |
| [Repulsor (Illithid Power)](../../features/illithid-powers/repulsor-illithid-power.md) | Action | Action[Short rest](../../core-rules/resting.md) | 6 m (20 ft) | [STR](../../core-rules/abilities/strength.md) [Save](../../core-rules/saving-throws.md) | 2d6 [Force](../../core-rules/damage-types/force.md) |

[View all](https://bg3.wiki/w/index.php?title=Special:ViewData&tables=actions&fields=_pageName%3Dlink%2C%0Atype%2C%0Aname%2C%0Acontroller_icon%2C%0Aspell_level%2C+spell_school%2C%0Acost%2C+hit_cost%2C%0Afeature_range%2C%0Aaoe%2C+aoe_m%2C%0Aattack_roll%2C%0Asave%2C%0Arecharge%2C%0Adamage_1%2C+damage_1_type%2C+damage_1_info%2C%0Adamage_2%2C+damage_2_type%2C+damage_2_info%2C%0Adamage_3%2C+damage_3_type%2C+damage_3_info%2C%0Adamage_4%2C+damage_4_type%2C+damage_4_info%2C%0Aconditions%2C%0Acreatures%2C%0Aarea%2C%0ACONCAT%28%22name%2C+type%2C+cost-recharge%2C+range-aoe%2C+roll%2C+effects%22%29%3Dcolumns%2C&where=spell_flags+HOLDS+%22AddFallDamageOnLand%22&order_by=name&format=template&offset=50&limit=100&intro=%3Ctable+class%3D%22wikitable+sortable%22+style%3D%22width%3A100%25%3B%22%3E%0A%0A%3Ctr%3E%0A%0A%3Cth%3EName%3C%2Fth%3E%3Cth%3EType%3C%2Fth%3E%3Cth%3ECost%2FRecharge%3C%2Fth%3E%3Cth%3ERange%2FArea%3C%2Fth%3E%3Cth%3ERoll%3C%2Fth%3E%3Cth%3EEffect%3C%2Fth%3E%0A%3C%2Ftr%3E&outro=%3C%2Ftable%3E&more+results+text=View+all&template=Action+table%2Frow&named+args=yes)

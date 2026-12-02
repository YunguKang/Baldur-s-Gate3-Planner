---
id: divine-strike
title_en: Divine Strike
section: features/actions
source_url: https://bg3.wiki/wiki/Divine_Strike
source_revision: 447195
source_lastmod: '2026-11-24T01:45:28Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Actions
- Weapon actions
---

# Divine Strike

**Divine Strike** is a [weapon action](weapon-actions.md) available to level 8 [Clerics](../../classes/cleric.md) of the following Domains: [Death](../../classes/subclasses/death-domain.md), [Life](../../classes/subclasses/life-domain.md), [Trickery](../../classes/subclasses/trickery-domain.md), [Nature](../../classes/subclasses/nature-domain.md), [Tempest](../../classes/subclasses/tempest-domain.md), and [War](../../classes/subclasses/war-domain.md). It is usable once per turn and deals 1d8 additional damage upon a weapon strike (either melee or ranged) of a type dependent on the chosen domain.

## Variations

| Domain | Damage | Actions | Reactions |
|---|---|---|---|
| [Death](../../classes/subclasses/death-domain.md) | 1d8 [Necrotic](../../core-rules/damage-types/necrotic.md) | [Divine Strike: Necrotic (Melee)](divine-strike-necrotic-melee.md)<br> [Divine Strike: Necrotic (Ranged)](divine-strike-necrotic-ranged.md) | [Divine Strike: Necrotic](divine-strike-necrotic.md)<br> [Divine Strike on Critical: Necrotic](https://bg3.wiki/wiki/Divine_Strike_on_Critical:_Necrotic) |
| [Life](../../classes/subclasses/life-domain.md) | 1d8 [Radiant](../../core-rules/damage-types/radiant.md) | [Divine Strike: Radiant (Melee)](divine-strike-radiant-melee.md)<br> [Divine Strike: Radiant (Ranged)](divine-strike-radiant-ranged.md) | [Divine Strike: Radiant](divine-strike-radiant.md)<br> [Divine Strike on Critical: Radiant](https://bg3.wiki/wiki/Divine_Strike_on_Critical:_Radiant) |
| [Nature](../../classes/subclasses/nature-domain.md) | 1d8 [Cold](../../core-rules/damage-types/cold.md) | [Divine Strike: Cold (Melee)](divine-strike-cold-melee.md)<br> [Divine Strike: Cold (Ranged)](divine-strike-cold-ranged.md) | [Divine Strike: Cold](https://bg3.wiki/wiki/Divine_Strike:_Cold)<br> [Divine Strike on Critical: Cold](https://bg3.wiki/wiki/Divine_Strike_on_Critical:_Cold) |
| [Nature](../../classes/subclasses/nature-domain.md) | 1d8 [Fire](../../core-rules/damage-types/fire.md) | [Divine Strike: Fire (Melee)](divine-strike-fire-melee.md)<br> [Divine Strike: Fire (Ranged)](divine-strike-fire-ranged.md) | [Divine Strike: Fire](https://bg3.wiki/wiki/Divine_Strike:_Fire)<br> [Divine Strike on Critical: Fire](https://bg3.wiki/wiki/Divine_Strike_on_Critical:_Fire) |
| [Nature](../../classes/subclasses/nature-domain.md) | 1d8 [Lightning](../../core-rules/damage-types/lightning.md) | [Divine Strike: Lightning (Melee)](divine-strike-lightning-melee.md)<br> [Divine Strike: Lightning (Ranged)](divine-strike-lightning-ranged.md) | [Divine Strike: Lightning](https://bg3.wiki/wiki/Divine_Strike:_Lightning)<br> [Divine Strike on Critical: Lightning](https://bg3.wiki/wiki/Divine_Strike_on_Critical:_Lightning) |
| [Tempest](../../classes/subclasses/tempest-domain.md) | 1d8 [Thunder](../../core-rules/damage-types/thunder.md) | [Divine Strike: Thunder (Melee)](divine-strike-thunder-melee.md)<br> [Divine Strike: Thunder (Ranged)](divine-strike-thunder-ranged.md) | [Divine Strike: Thunder](divine-strike-thunder.md)<br> [Divine Strike on Critical: Thunder](https://bg3.wiki/wiki/Divine_Strike_on_Critical:_Thunder) |
| [Trickery](../../classes/subclasses/trickery-domain.md) | 1d8 [Poison](../../core-rules/damage-types/poison.md) | [Divine Strike: Poison (Melee)](divine-strike-poison-melee.md)<br> [Divine Strike: Poison (Ranged)](divine-strike-poison-ranged.md) | [Divine Strike: Poison](divine-strike-poison.md)<br> [Divine Strike on Critical: Poison](https://bg3.wiki/wiki/Divine_Strike_on_Critical:_Poison) |
| [War](../../classes/subclasses/war-domain.md) | 1d8 [Weapon](../../equipment/weapons/weapons.md) | [Divine Strike: Weapon (Melee)](divine-strike-weapon-melee.md)<br> [Divine Strike: Weapon (Ranged)](divine-strike-weapon-ranged.md) | [Divine Strike on Critical: Weapon (Melee)](divine-strike-weapon-melee.md)<br> [Divine Strike on Critical: Weapon (Ranged)](divine-strike-weapon-ranged.md)<br> [Divine Strike on Critical: Weapon (Melee)](divine-strike-weapon-melee.md)<br> [Divine Strike on Critical: Weapon (Ranged)](divine-strike-weapon-ranged.md) |

## Overview

There are two ways of using Divine Strike. The first is to use it directly with the corresponding attack action (e.g. [Divine Strike: Radiant (Melee)](divine-strike-radiant-melee.md)). The second is to make any other weapon attack and trigger Divine Strike as a post-strike reaction upon a hit. Triggering it this way does not cost a [Reaction](../../core-rules/resources.md), but it is configured the same way as other reactions in the [reactions tab](../../core-rules/actions.md).

Using Divine Strike as a reaction means it can be used in conjunction with any attack, such as an off-hand attack, a [weapon action](https://bg3.wiki/wiki/Weapon_action), an attack with a [special arrow](../../items/consumables/arrows.md), or an [Opportunity Attack](../passive/opportunity-attack.md). On the other hand, using the action directly is always equivalent to a basic main hand attack with the bonus damage from Divine Strike. Thus, it is usually better to trigger Divine Strike as a reaction since it works in far more situations.

Divine Strike only works with melee and ranged weapons; it cannot be used with unarmed attacks or thrown weapons, even as a reaction.

## Notes

- War Domain's variant of Divine Strike inherits the damage type of the weapon in the main hand, so it can deal a wide variety of damage types such as [Force](../../core-rules/damage-types/force.md) with the [Ne'er Misser](../../equipment/weapons/neer-misser.md) or [Psychic](../../core-rules/damage-types/psychic.md) with the [Shadow Blade](../../spells/level-2/shadow-blade.md). The main hand weapon's damage type is used even if the triggering attack was made with an offhand weapon.

## Bugs

- The different methods of using Divine Strike (as a post-strike reaction or with the weapon action directly) have independent, once-per-turn cooldowns. Activating Divine Strike directly *does not* prevent triggering it again that turn with a post-strike reaction (and vice versa). This means that Divine Strike can actually be used twice in a turn, provided it is used once with each method.
- Activating Divine Strike directly *does not* trigger on-hit [weapon functors](https://bg3.wiki/wiki/List_of_weapons_with_weapon_functors). But using Divine Strike as a post-strike reaction *does* trigger on-hit weapon functors.
- When playing [Honour mode](../../core-rules/difficulty.md), all Divine Strikes (when used as a post-strike reaction) are changed to not invoke additional [DRS](../../core-rules/damage-mechanics.md) mechanics. However, when activated directly, only Divine Strike from the [Death Domain](../../classes/subclasses/death-domain.md) (added in [Patch 8](https://bg3.wiki/wiki/Guide:Patch_8_preview)) does not invoke additional DRS; all other direct-use variants of Divine Strike continue to invoke DRS. Additionally in Honour Mode, the changed variants of Divine Strike cease to function with effects/passives which trigger when certain kinds of damage are dealt, such as the thunder damage from Tempest Domain and the [Hat of Storm Scion's Power](../../equipment/headwear/hat-of-storm-scions-power.md).
- Melee variants of Divine Strike are not properly tagged with the `DamageType` corresponding to their damage types. Most notably, this means that [Divine Strike: Thunder (Melee)](divine-strike-thunder-melee.md) cannot trigger [Destructive Wrath](../passive/destructive-wrath.md). This issue is not present with the ranged variants.
  - For ranged variants, when wielding two [Hand Crossbows](../../equipment/other/hand-crossbows.md) and Dual Wielding toggle enabled, Divine Strike action will consume both an [Action](../../core-rules/resources.md) and [Bonus Action](../../core-rules/resources.md), but the offhand attack will not be performed.
- This wiki displays the ability icons that each Divine Strike variant is supposed to use; however, each in-game variant (except for Death/Necrotic) displays the default Divine Strike container icon.

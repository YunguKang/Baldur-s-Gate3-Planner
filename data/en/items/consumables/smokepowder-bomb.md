---
id: smokepowder-bomb
title_en: Smokepowder Bomb
section: items/consumables
source_url: https://bg3.wiki/wiki/Smokepowder_Bomb
source_revision: 433728
source_lastmod: '2026-11-24T22:37:11Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Item pages with galleries
- Bugs
- Grenades
- Common items
- Sources of Force damage
uids:
- GRN_Bomb_A
- 278271f9-3fbc-4cf7-a5dc-b36527f521b2
- OBJ_Bomb
---

# Smokepowder Bomb

**Smokepowder Bomb** is a [Consumable](https://bg3.wiki/wiki/Consumable) ([Grenade](grenades.md)) item which can be [thrown](../../features/actions/throw.md) and [explodes](explosives.md) on impact.

This explosive gnomish invention is packed tight with smokepowder.

## Properties

- [Grenades](grenades.md)
- Single Use
- Rarity: Common
- Weight: 0.3 kg (0.6 lb)
- Price: 16 gp
- UID `GRN_Bomb_A` UUID `278271f9-3fbc-4cf7-a5dc-b36527f521b2` Stats `OBJ_Bomb`

### Effect

[Action](../../core-rules/resources.md) - [Throw](../../features/actions/throw.md) a bomb that explodes on impact

- • Range: 18 m (60 ft)<br>• AoE: 4 m (13 ft) Radius<br>• 3d4 + 9 (12~21) [Force](../../core-rules/damage-types/force.md) damage ([DC](../../core-rules/dice-rolls.md) 12 [Dexterity](../../core-rules/abilities/dexterity.md) [Saving Throw](../../core-rules/saving-throws.md) to halve)<br>• Automatically [Critically Hits](../../core-rules/critical-hit.md) objects and environments (unlisted)

## Where to find

- Sold by multiple [traders](../../core-rules/traders.md) in the game:
  - Act 1:
    - [Cyrel](../../creatures/cyrel.md) in the [Risen Road Toll House](../../locations/the-risen-road.md)
    - [Derryth Bonecloak](../../creatures/derryth-bonecloak.md) in the [Myconid Colony](../../locations/ebonlake-grotto.md)
    - [Roah Moonglow](../../creatures/roah-moonglow.md) in the [Shattered Sanctum](../../locations/shattered-sanctum.md)
  - Act 2:
    - [Quartermaster Talli](../../creatures/talli.md) at the [Last Light Inn](../../locations/last-light-inn.md)
  - Act 3:
    - [Entharl Danthelon](../../creatures/entharl-danthelon.md) in [Danthelon's Dancing Axe](../../locations/danthelons-dancing-axe.md)
    - [Bumpnagel](../../creatures/bumpnagel.md) in [Angleiron's Cellar](../../locations/rivington-general.md)
- On the window ledge of the prison cell in the [Worg Pens](../../locations/worg-pens.md) of the Shattered Sanctum; it can be grabbed from inside the cell
- In a trapped and locked wooden chest in the cave north of the [Risen Road](../../locations/the-risen-road.md)
- Carried by [goblins](../../races/goblin.md) if they are killed before they can throw them

## Notes

- The quantity of this item's availability with traders can vary depending on level, however [Quartermaster Talli](../../creatures/talli.md) appears to sell at least 2 Smokepowder Bombs.
- Smokepower Bombs cannot be crafted via [Alchemy](../../core-rules/alchemy.md).
- In most cases, merely placing Smokepowder Bombs does not turn neutral creatures hostile; they can be used to set up challenging opponents for a fall.
- Unlike [Smokepowder Barrels](smokepowder-barrel.md) or [Smokepowder Satchels](smokepowder-satchel.md), the description of Smokepowder Bombs does not mention that it automatically [Critically Hits](../../core-rules/critical-hit.md) objects and environments, despite them all doing so.

## Bugs

- A Smokepowder Bomb detonates and deals its damage when the bomb itself takes damage, regardless of source or type. Normally, this occurs when the thrown bomb hits something (as [Throw](../../features/actions/throw.md) attacks damage the thrown object). However, the bomb is triggered multiple times if it takes damage from multiple sources at the same time. This can be achieved by stacking multiple damage rider effects that apply to [Throw](../../features/actions/throw.md) attacks, such as [Lightning Charges](../../conditions/lightning-charges.md) or [Hunter's Mark](../../spells/level-1/hunters-mark.md). Each such effect causes the bomb to simultaneously explode an additional time. This can be used to devastating effect.
  - An example log of a Smokepowder Bomb triggered multiple times would be:
    - *Character used [Throw](../../features/actions/throw.md) on Cave-In.*
    - *Smokepowder Bomb was hit for 8 [Bludgeoning](../../core-rules/damage-types/bludgeoning.md) damage.*
    - *Smokepowder Bomb was hit for 1 [Lightning](../../core-rules/damage-types/lightning.md) damage.*
    - *Character destroyed Smokepowder Bomb.*
    - *Smokepowder Bomb received 2 [Bludgeoning](../../core-rules/damage-types/bludgeoning.md) damage from falling.*
    - *Smokepowder Bomb received 1 [Lightning](../../core-rules/damage-types/lightning.md) damage from falling.*
    - *Character blasted Cave-In for 32 [Force](../../core-rules/damage-types/force.md) damage.*
    - *Character blasted Cave-In for 0 [Lightning](../../core-rules/damage-types/lightning.md) damage.*
    - *Character blasted Cave-In for 37 [Force](../../core-rules/damage-types/force.md) damage.*
    - *Character blasted Cave-In for 0 [Lightning](../../core-rules/damage-types/lightning.md) damage.*
    - The Smokepowder bomb blasted twice: the first time provoking 32 [Force](../../core-rules/damage-types/force.md) damage, and the second time provoking 37 [Force](../../core-rules/damage-types/force.md) damage.
  - Another consequence of the detonation occurring when the bomb itself takes damage is that dragging a bomb out of an inventory and onto a [Fire](../../core-rules/surfaces/fire-surface.md) surface (or any other surface that deals damage) causes the bomb to detonate immediately. Because dropping items does not use an action, this can be repeated as many times in the same turn as one has bombs (although some careful positioning or [resistances](../../core-rules/resistances.md) may be required to prevent the character moving the bombs from blowing up).
- Unlike other grenades, Smokepowder Bombs do not display an impact radius when targeting a Throw.

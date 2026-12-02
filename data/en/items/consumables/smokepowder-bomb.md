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

**Smokepowder Bomb** is a [Consumable](https://bg3.wiki/wiki/Consumable) ([Grenade](https://bg3.wiki/wiki/Grenades)) item which can be [thrown](https://bg3.wiki/wiki/Throw) and [explodes](https://bg3.wiki/wiki/Explosives) on impact.

This explosive gnomish invention is packed tight with smokepowder.

## Properties

- [Grenades](https://bg3.wiki/wiki/Grenades)
- Single Use
- Rarity: Common
- Weight: 0.3 kg (0.6 lb)
- Price: 16 gp
- UID `GRN_Bomb_A` UUID `278271f9-3fbc-4cf7-a5dc-b36527f521b2` Stats `OBJ_Bomb`

### Effect

[Action](https://bg3.wiki/wiki/Resources#Action) - [Throw](https://bg3.wiki/wiki/Throw) a bomb that explodes on impact

- • Range: 18 m (60 ft)<br>• AoE: 4 m (13 ft) Radius<br>• 3d4 + 9 (12~21) [Force](https://bg3.wiki/wiki/Force) damage ([DC](https://bg3.wiki/wiki/Dice_rolls#Save_DCs) 12 [Dexterity](https://bg3.wiki/wiki/Dexterity) [Saving Throw](https://bg3.wiki/wiki/Saving_Throw) to halve)<br>• Automatically [Critically Hits](https://bg3.wiki/wiki/Critical_Hit) objects and environments (unlisted)

## Where to find

- Sold by multiple [traders](https://bg3.wiki/wiki/Traders) in the game:
  - Act 1:
    - [Cyrel](https://bg3.wiki/wiki/Cyrel) in the [Risen Road Toll House](https://bg3.wiki/wiki/Risen_Road_Toll_House)
    - [Derryth Bonecloak](https://bg3.wiki/wiki/Derryth_Bonecloak) in the [Myconid Colony](https://bg3.wiki/wiki/Myconid_Colony)
    - [Roah Moonglow](https://bg3.wiki/wiki/Roah_Moonglow) in the [Shattered Sanctum](https://bg3.wiki/wiki/Shattered_Sanctum)
  - Act 2:
    - [Quartermaster Talli](https://bg3.wiki/wiki/Talli) at the [Last Light Inn](https://bg3.wiki/wiki/Last_Light_Inn)
  - Act 3:
    - [Entharl Danthelon](https://bg3.wiki/wiki/Entharl_Danthelon) in [Danthelon's Dancing Axe](https://bg3.wiki/wiki/Danthelon%27s_Dancing_Axe)
    - [Bumpnagel](https://bg3.wiki/wiki/Bumpnagel) in [Angleiron's Cellar](https://bg3.wiki/wiki/Angleiron%27s_Cellar)
- On the window ledge of the prison cell in the [Worg Pens](https://bg3.wiki/wiki/Worg_Pens) of the Shattered Sanctum; it can be grabbed from inside the cell
- In a trapped and locked wooden chest in the cave north of the [Risen Road](https://bg3.wiki/wiki/Risen_Road)
- Carried by [goblins](https://bg3.wiki/wiki/Goblin) if they are killed before they can throw them

## Notes

- The quantity of this item's availability with traders can vary depending on level, however [Quartermaster Talli](https://bg3.wiki/wiki/Talli) appears to sell at least 2 Smokepowder Bombs.
- Smokepower Bombs cannot be crafted via [Alchemy](https://bg3.wiki/wiki/Alchemy).
- In most cases, merely placing Smokepowder Bombs does not turn neutral creatures hostile; they can be used to set up challenging opponents for a fall.
- Unlike [Smokepowder Barrels](https://bg3.wiki/wiki/Smokepowder_Barrel) or [Smokepowder Satchels](https://bg3.wiki/wiki/Smokepowder_Satchel), the description of Smokepowder Bombs does not mention that it automatically [Critically Hits](https://bg3.wiki/wiki/Critical_Hit) objects and environments, despite them all doing so.

## Bugs

- A Smokepowder Bomb detonates and deals its damage when the bomb itself takes damage, regardless of source or type. Normally, this occurs when the thrown bomb hits something (as [Throw](https://bg3.wiki/wiki/Throw) attacks damage the thrown object). However, the bomb is triggered multiple times if it takes damage from multiple sources at the same time. This can be achieved by stacking multiple damage rider effects that apply to [Throw](https://bg3.wiki/wiki/Throw) attacks, such as [Lightning Charges](https://bg3.wiki/wiki/Lightning_Charges) or [Hunter's Mark](https://bg3.wiki/wiki/Hunter%27s_Mark). Each such effect causes the bomb to simultaneously explode an additional time. This can be used to devastating effect.
  - An example log of a Smokepowder Bomb triggered multiple times would be:
    - *Character used [Throw](https://bg3.wiki/wiki/Throw) on Cave-In.*
    - *Smokepowder Bomb was hit for 8 [Bludgeoning](https://bg3.wiki/wiki/Bludgeoning) damage.*
    - *Smokepowder Bomb was hit for 1 [Lightning](https://bg3.wiki/wiki/Lightning) damage.*
    - *Character destroyed Smokepowder Bomb.*
    - *Smokepowder Bomb received 2 [Bludgeoning](https://bg3.wiki/wiki/Bludgeoning) damage from falling.*
    - *Smokepowder Bomb received 1 [Lightning](https://bg3.wiki/wiki/Lightning) damage from falling.*
    - *Character blasted Cave-In for 32 [Force](https://bg3.wiki/wiki/Force) damage.*
    - *Character blasted Cave-In for 0 [Lightning](https://bg3.wiki/wiki/Lightning) damage.*
    - *Character blasted Cave-In for 37 [Force](https://bg3.wiki/wiki/Force) damage.*
    - *Character blasted Cave-In for 0 [Lightning](https://bg3.wiki/wiki/Lightning) damage.*
    - The Smokepowder bomb blasted twice: the first time provoking 32 [Force](https://bg3.wiki/wiki/Force) damage, and the second time provoking 37 [Force](https://bg3.wiki/wiki/Force) damage.
  - Another consequence of the detonation occurring when the bomb itself takes damage is that dragging a bomb out of an inventory and onto a [Fire](https://bg3.wiki/wiki/Fire_(surface)) surface (or any other surface that deals damage) causes the bomb to detonate immediately. Because dropping items does not use an action, this can be repeated as many times in the same turn as one has bombs (although some careful positioning or [resistances](https://bg3.wiki/wiki/Resistances) may be required to prevent the character moving the bombs from blowing up).
- Unlike other grenades, Smokepowder Bombs do not display an impact radius when targeting a Throw.

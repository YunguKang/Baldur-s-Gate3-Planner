---
id: runepowder-barrel
title_en: Runepowder Barrel
section: items/consumables
source_url: https://bg3.wiki/wiki/Runepowder_Barrel
source_revision: 447417
source_lastmod: '2026-11-24T22:56:24Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Item pages with galleries
- Bugs
- Consumables
- Very rare items
uids:
- UNI_UND_Runepowder_Barrel
- 79dfb371-cd87-48f3-b542-26db2d39cfe2
- UND_OBJ_Runepowder_Barrel
---

# Runepowder Barrel

> Not to be confused with [Runepowder Bomb](runepowder-bomb.md) and [Runepowder Vial](runepowder-vial.md)

Runepowder Barrel is a very rare [Consumable](consumables.md) that can be [thrown](../../features/actions/throw.md) and [explodes](explosives.md) when broken, dealing devastating damage.

A secret concoction of smokepowder and gnomic mysticism, a single vial of Runepowder is more volatile than a whole barrel of smokepowder. Who knows what this much could do...

## Properties

- [Consumables](consumables.md)
- Single Use
- Rarity: Very rare
- Weight: 16 kg (32 lb)
- Price: 2500 gp
- UID `UNI_UND_Runepowder_Barrel` UUID `79dfb371-cd87-48f3-b542-26db2d39cfe2` Stats `UND_OBJ_Runepowder_Barrel`

### Effect

[Action](../../core-rules/resources.md) - [Throw](../../features/actions/throw.md) a barrel

- If broken, the barrel explodes

## When ignited

[Runepowder Barrel Explosion](../../features/actions/runepowder-barrel-explosion.md)

The runepowder inside explodes when ignited, damaging everything in the vicinity.

Automatically [Critically Hits](../../core-rules/critical-hit.md) objects and environments.

- [DEX](../../core-rules/abilities/dexterity.md) [Save](../../core-rules/saving-throws.md)
- AoE: 18 m (60 ft) Radius
- Pushes: 6 m (20 ft)

## Where to find

- Next to [Philomeen](../../creatures/philomeen.md) in [Grymforge](../../locations/grymforge.md) - 1x
- In [Angleiron's Cellar](../../locations/rivington-general.md) - 2x (possibly 3x, see Notes).

## Usage

- The barrel is inert unless destroyed.
  - Unless its hp are exhausted, the barrel can be placed on a fire surface or thrown off a cliff without exploding.
  - Given its mass, it only takes 1-4 [Bludgeoning](../../core-rules/damage-types/bludgeoning.md) damage from being [thrown](../../features/actions/throw.md).
  - For [Falling damage](../../core-rules/falling-damage.md) to deal the remaining 3 [Bludgeoning](../../core-rules/damage-types/bludgeoning.md) damage, a height of roughly 13 m (43 ft) is required.
- If used in place of the [Runepowder Vial](runepowder-vial.md) to clear the rockfall trapping [Nere](../../creatures/nere.md), the barrel's explosion kills [Barcus Wroot](../../creatures/barcus-wroot.md) and his gnome companions.
- An active [Globe of Invulnerability](../../spells/level-6/globe-of-invulnerability.md) spell will negate damage from this and other exploding barrels. It can be challenging to position the party outside the blast radius due to its size.
- This and other barrels can be used atop the [Netherbrain](../../creatures/the-netherbrain.md). If positioned well, they can kill all the illithids.
- Trivia:
  - According to the Narrator's dialogue, Runepowder has an ashen scent that is acrid, "as if contaminated somehow" or "much, *much* more concentrated."
  - Philomeen claims *"any true Ironhand would trade their life for a 'grain' of this stuff."*

## Notes

- This item is unique, and cannot be bought or crafted via [Alchemy](../../core-rules/alchemy.md).
- Acquisition:
  - In Grymforge, Philomeen never willingly parts with the barrel in her possession.
  - When approached, Philomeen engages the party in dialogue, and depending on the choices made, ignites the barrel. To avoid this:
    - Select a *speaking* and a *thieving* party member, and unlink them.
    - Initiate the dialogue with the speaker.
    - There is a critical threshold just past the top of the stairs. If Philomeen spots the theiving party member crossing it, she ignites the barrel.
    - Once across the threshold the barrel can be safely stolen. Being spotted at this point has no consequences.
    - Being caught stealing the barrel or pick-pocketing Philomeen turns her temporarily hostile. However, she does not ignite the barrel even if it is present.
  - Two barrels in Angleiron's Cellar are there regardless of whether the party steals the initial barrel from Philomeen or not. They stand near the shelves in the room across the forge. If Philomeen successfully left Grymforge with her barrel, she still has it on herself (can be pickpocketed or looted).
    - Angleiron's Cellar is only accessible if the quest [Rescue Wulbren](../../quests/rescue-wulbren.md) is completed.

## Bugs

- Damage rolls are not actually doubled (critical hit) against objects and environments. Instead, an additional 23 [Force](../../core-rules/damage-types/force.md) is dealt.

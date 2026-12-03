---
id: brilliant-retort
title_en: Brilliant Retort
section: items/consumables
source_url: https://bg3.wiki/wiki/Brilliant_Retort
source_revision: 447393
source_lastmod: '2026-11-24T21:39:23Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Bugs
- Grenades
- Rare items
- Sources of Force damage
uids:
- GRN_UNI_BrilliantRetort
- 11f7c9b6-6210-44f2-ae59-2f61f6ad7563
- UNI_BrilliantRetort
---

# Brilliant Retort

Brilliant Retort is a [Consumable](consumables.md)([Grenade](grenades.md)) item that can be [thrown](../../features/actions/throw.md) and [explodes](explosives.md) on impact.

All the bang and the boom of the original, but with an extra surprise.

## Properties

- [Grenades](grenades.md)
- Single Use
- Rarity: Rare
- Weight: 0.3 kg (0.6 lb)
- Price: 120 gp
- UID `GRN_UNI_BrilliantRetort` UUID `11f7c9b6-6210-44f2-ae59-2f61f6ad7563` Stats `UNI_BrilliantRetort`

### Effect

[Action](../../core-rules/resources.md) - [Throw](../../features/actions/throw.md) a bomb that explodes on impact

## When thrown

[Bomb](../../features/actions/bomb-brilliant-retort.md) (Bonus Action)

- [DEX](../../core-rules/abilities/dexterity.md) [Save](../../core-rules/saving-throws.md)
- Range: 18 m (60 ft)
- AoE: 4 m (13 ft) Radius

## Where to find

- Rewarded by [Barcus Wroot](../../creatures/barcus-wroot.md) for [rescuing Wulbren](../../quests/rescue-wulbren.md)

## Notes

- This item is unique, and cannot be bought or crafted via [Alchemy](../../core-rules/alchemy.md).
- Upon obtaining it from Barcus, characters with the [Guild Artisan](../../backgrounds/guild-artisan.md) background are awarded with the [In the Palm of My Hand](../../backgrounds/guild-artisan.md) inspiration.

## Bugs

- Brilliant Retort triggers the same scripting as a [Smokepowder Bomb](smokepowder-bomb.md) does, which results in a second instance of damage being dealt when thrown or destroyed for a total of 6d4+18 [Force](../../core-rules/damage-types/force.md) damage. This same scripting can also result in multiple instances of damage being triggered when the grenade object is destroyed by an attack with multiple damage sources. See [Smokepowder Bomb#bugs](smokepowder-bomb.md) for additional.

---
id: helldusk-boots
title_en: Helldusk Boots
section: equipment/footwear
source_url: https://bg3.wiki/wiki/Helldusk_Boots
source_revision: 419449
source_lastmod: '2026-11-26T18:19:45Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Equipment pages with galleries
- Bugs
- Boots
- Very rare items
- Sources of Fire damage
- Perfect Helldusk set
uids:
- MAG_Infernal_Metal_Boots
- bc82f909-ade5-4ada-9b94-cec7ca1d4a68
- MAG_Infernal_Metal_Boots
- ARM_Demon_A_Footwear
---

# Helldusk Boots

The Helldusk Boots are a very rare pair of [Boots](../other/footwear.md) that allows the wearer to ignore [Difficult Terrain](../../conditions/difficult-terrain.md), and to use a [Reaction](../../core-rules/resources.md) to succeed on a [Saving Throw](../../core-rules/saving-throws.md). It also grants the [Hellcrawler](../../features/actions/hellcrawler.md) bonus action.

No ore takes better to being forged than the infernal iron of [Avernus](../../locations/avernus.md), where the archdevil [Zariel](../../creatures/zariel.md) presides.

## Properties

- [Boots](../other/footwear.md)
- Rarity: Very rare
- Weight: 2 kg (4 lb)
- Price: 450 gp
- UID `MAG_Infernal_Metal_Boots` UUID `bc82f909-ade5-4ada-9b94-cec7ca1d4a68` Stats `MAG_Infernal_Metal_Boots` File `ARM_Demon_A_Footwear`

### Special

The wearer of this item gains:

- **[Hellcrawler](../../features/actions/hellcrawler.md) (Bonus Action)**: Teleport to an area and deal 2d8[Fire](../../core-rules/damage-types/fire.md) damage where you land. The impact blast spreads in a 3 m / 10 ft zone. (Recharge: [Short rest](../../core-rules/resting.md).)

- **[Steadfast](../../features/passive/steadfast.md)**: You cannot be forcibly moved by a foe's spells or actions, and you ignore the effects of [Difficult Terrain](../../conditions/difficult-terrain.md).

- **[Infernal Evasion](../../features/passive/infernal-evasion.md)**: When you fail a [Saving Throw](../../core-rules/saving-throws.md), you may use your [Reaction](../../core-rules/resources.md) to succeed instead.

## Where to find

- [Wyrm's Rock Fortress](../../locations/wyrms-rock-fortress.md) X: -32 Y: 219: in a locked Gilded Chest on the top floor

## Notes

- Taking this item *after* [Gortash's](../../creatures/enver-gortash.md) coronation makes Gortash and all Steel Watchers on this floor permanently hostile.
  - Taking this item *before* the coronation or before Gortash leaves the throne room does not turn them hostile.
  - If Gortash's deal is taken and [Orin](../../creatures/orin.md) is killed, taking this item does not make them hostile.
- Along with the rest of the Helldusk Set, these boots are said to have been made by [Carixim](../../characters/carixim.md).

*Notes included from [Steadfast](../../features/passive/steadfast.md):*

Steadfast prevents the following conditions from applying:

- All conditions in the [Prone](../../conditions/technical/prone-status-group.md) status group
- [Difficult Terrain](../../conditions/difficult-terrain.md)
- [Difficult Terrain: Lava](https://bg3.wiki/wiki/Difficult_Terrain:_Lava_(condition)) from [Lava](../../core-rules/surfaces/lava.md) surfaces
- [Difficult Terrain: Mud](https://bg3.wiki/wiki/Difficult_Terrain:_Mud_(condition)) from [Mud](../../core-rules/surfaces/mud.md) surfaces
- [Difficult Terrain: Vines](../../conditions/difficult-terrain-vines.md) from [Twisting Vines](../../core-rules/surfaces/twisting-vines.md) surfaces
- [Difficult Terrain: Web](https://bg3.wiki/wiki/Difficult_Terrain:_Web_(condition)) from [Web](../../core-rules/surfaces/web-surface.md) surfaces
- [Plant Growth](../../conditions/plant-growth-condition.md) from the [Plant Growth](../../spells/level-3/plant-growth.md) spell

*Notes included from [Infernal Evasion](../../features/passive/infernal-evasion.md):*

- This reaction works internally by adjusting the roll to add +99 to the result.

## Bugs

*Bugs included from [Steadfast](../../features/passive/steadfast.md):*

- Steadfast doesn't prevent [Difficult Terrain: Deep Water](https://bg3.wiki/wiki/Difficult_Terrain:_Deep_Water_(condition)) from [Deep Water](../../core-rules/surfaces/deep-water.md) surfaces.
- While the description of Steadfast specifies the wearer cannot be moved by a *foe's* spells or actions, this also includes allies.

*Bugs included from [Infernal Evasion](../../features/passive/infernal-evasion.md):*

- The description in-game states the reaction can only be used once per Long Rest, when it is set to once per any rest.
- On spells that have both an attack roll and a saving throw roll, such as [Ensnaring Strike](../../spells/level-1/ensnaring-strike.md), the +99 is added to the attacker's attack roll instead of the defender's saving throw.
- This reaction still triggers on saving throws that are already successful, wasting the effect.

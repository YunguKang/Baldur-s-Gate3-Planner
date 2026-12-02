---
id: helmet-of-grit
title_en: Helmet of Grit
section: equipment/headwear
source_url: https://bg3.wiki/wiki/Helmet_of_Grit
source_revision: 419474
source_lastmod: '2026-11-25T16:26:56Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Bugs
- Helmets
- Very rare items
- Low HP set
uids:
- MAG_LowHP_BonusAction_Helmet
- d98595e1-0722-4200-ab73-5e88269519fa
- MAG_LowHP_BonusAction_Helmet
properties:
  _: Consumable by Gale
---

# Helmet of Grit

The Helmet of Grit is a very rare [Helmet](../other/headwear.md). It grants the wearer an additional [Bonus Action](../../core-rules/resources.md) at 50% or lower [Hit Points](../../core-rules/hit-points.md).

At the barest touch, you feel a surge of exuberance and stamina - like you could take on anyone and anything.

## Properties

- [Helmets](../other/headwear.md)
- Required Proficiency: [Light Armour](../armour/armour.md)
- Rarity: Very rare

- [Consumable](https://bg3.wiki/wiki/List_of_Items_consumable_by_Gale) by [Gale](https://bg3.wiki/wiki/Gale)

- Weight: 0.5 kg (1 lb)
- Price: 360 gp
- UID `MAG_LowHP_BonusAction_Helmet` UUID `d98595e1-0722-4200-ab73-5e88269519fa` Stats `MAG_LowHP_BonusAction_Helmet`

### Special

The wearer of this item gains:

- [Dexterity](../../core-rules/abilities/dexterity.md) [Saving Throws](../../core-rules/saving-throws.md) +1

- **[Grit](../../features/passive/grit.md)**: When the wearer has 50% [Hit Points](../../core-rules/hit-points.md) or less, they have an additional [Bonus Action](../../core-rules/resources.md).

## Where to find

- [Szarr Palace](../../locations/szarr-palace.md) X: -1298 Y: 965: in a locked opulent chest, in the room with the cursed corpse of [Victoria](https://bg3.wiki/wiki/Victoria)

## Notes

*Notes included from [Grit](../../features/passive/grit.md):*

- [temporary hit points](../../core-rules/hit-points.md) are included in the calculation of total hit points required to activate Grit, including with the below listed bug.
  - For example, if the wearer has a hit point maximum of 90, Grit activates once their hit points are reduced to 45 or lower. If they are at 45 hit points and then receive 14 temporary hit points, their total hit points are now 59; Grit then deactivates and only reactivates once their total hit points fall to 45 or below once again.
- The additional [Bonus Action](../../core-rules/resources.md) granted by this helmet stacks with those from [other sources](../../lists/list-of-sources-of-additional-resources.md).

## Bugs

*Bugs included from [Grit](../../features/passive/grit.md):*

- Rather than only replenishing once per turn, Grit activates each time the wearer's total hit points are reduced to 50% or lower. Thus, it is possible for the wearer to gain multiple additional [bonus actions](../../core-rules/resources.md) in a turn by being healed above and then reduced again to 50% or less [Hit Points](../../core-rules/hit-points.md).

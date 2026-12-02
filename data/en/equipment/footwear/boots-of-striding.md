---
id: boots-of-striding
title_en: Boots of Striding
section: equipment/footwear
source_url: https://bg3.wiki/wiki/Boots_of_Striding
source_revision: 444693
source_lastmod: '2026-11-26T20:32:08Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Equipment pages with galleries
- Bugs
- Boots
- Uncommon items
uids:
- MAG_Paladin_MomentumOnConcentration_Boots
- 8770f821-38bc-41cc-aae9-02988d46df02
- MAG_Paladin_MomentumOnConcentration_Boots
- ARM_Footwear_Metal_F
properties:
  _: Consumable by Gale
---

# Boots of Striding

The Boots of Striding are an uncommon pair of [Boots](../other/footwear.md) that grants the wearer a burst of speed whenever they begin concentrating on a spell.

The metal of these greaves is comfortably warm against your shins, as though heated by your mere presence.

## Properties

- [Boots](../other/footwear.md)
- Required Proficiency: [Medium Armour](../armour/armour.md)
- Rarity: Uncommon

- [Consumable](https://bg3.wiki/wiki/List_of_Items_consumable_by_Gale) by [Gale](https://bg3.wiki/wiki/Gale)

- Weight: 2 kg (4 lb)
- Price: 90 gp
- UID `MAG_Paladin_MomentumOnConcentration_Boots` UUID `8770f821-38bc-41cc-aae9-02988d46df02` Stats `MAG_Paladin_MomentumOnConcentration_Boots` File `ARM_Footwear_Metal_F`

### Special

The wearer of this item gains:

- [Athletics](../../core-rules/skills/athletics.md) +1

- **[Focused Stride](../../features/passive/focused-stride.md)**: When you cast a spell that requires [Concentration](../../core-rules/concentration.md), you gain [Momentum](../../conditions/momentum.md) for 1 turn. While you are concentrating, you cannot be knocked [Prone](../../conditions/prone.md) or moved against your will.

## Condition: Momentum

**[Momentum](../../conditions/momentum.md)**

Duration: 1 turn

- Spurred on by a sense of urgency. [Movement Speed](../../core-rules/resources.md) increased by 1.5 m (5 ft) per remaining duration of this effect.
- Removed when [Restrained](../../conditions/restrained.md), [Incapacitated](../../conditions/technical/incapacitated-status-group.md), [Prone](../../conditions/technical/prone-status-group.md), or slowed down.
- **Momentum** has a maximum Duration: 5 turns.

## Where to find

- [Shattered Sanctum](../../locations/shattered-sanctum.md) X: 335 Y: 43: Worn by [Minthara](../../creatures/minthara.md)

## Notes

- The [Unmovable](https://bg3.wiki/wiki/Unmovable) condition is not applied if the player character equips the boots while they are already concentrating on a spell such as [Hunter's Mark](../../spells/level-1/hunters-mark.md) or [Protection from Evil and Good](../../spells/level-1/protection-from-evil-and-good.md).

## Bugs

- The [Unmovable](https://bg3.wiki/wiki/Unmovable) condition can be indefinitely applied by equipping the boots, casting a concentration spell, unequipping the boots, and then breaking concentration. The check to remove Unmovable is attached to the boots, and thus if they are not equipped when concentration ends, the effect will persist.

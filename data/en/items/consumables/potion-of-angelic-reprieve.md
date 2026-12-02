---
id: potion-of-angelic-reprieve
title_en: Potion of Angelic Reprieve
section: items/consumables
source_url: https://bg3.wiki/wiki/Potion_of_Angelic_Reprieve
source_revision: 421933
source_lastmod: '2026-11-26T19:00:02Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Item pages with galleries
- Bugs
- Potions
- Rare items
uids:
- ALCH_Solution_Potion_Rest_Lesser
- b0ff8d30-5825-49d4-8cd4-ebf3a3d0a024
- ALCH_Solution_Potion_Rest_Lesser
---

# Potion of Angelic Reprieve

Potion of Angelic Reprieve is a [Consumable](consumables.md) ([Potion](potions.md)). It has a beneficial utility effect.

The motion of the shimmering liquid going back and forth in its vial is somnambulant - you know drinking it will bring the comfort of a warm, enveloping blanket.

## Properties

- [Potions](potions.md)
- Single Use
- Rarity: Rare
- Weight: 0.1 kg (0.2 lb)
- Price: 90 gp
- UID `ALCH_Solution_Potion_Rest_Lesser` UUID `b0ff8d30-5825-49d4-8cd4-ebf3a3d0a024` Stats `ALCH_Solution_Potion_Rest_Lesser`

### Effect

[Bonus Action](../../core-rules/resources.md)

- Consume the potion to apply [Potion of Angelic Relief](https://bg3.wiki/wiki/Potion_of_Angelic_Relief) on yourself.

## Condition: Potion of Angelic Relief

**[Potion of Angelic Relief](https://bg3.wiki/wiki/Potion_of_Angelic_Relief)**

Duration: 2 turns

- Affected entity falls asleep for 2 rounds. When it wakes up, it receives the effects of a [Short Rest](../../core-rules/resting.md) and all 1st and 2nd level spell slots are restored.
- If interrupted before the duration expires, the effects will not apply.

## Where to find

- Sold by:
  - [Lann Tarv](https://bg3.wiki/wiki/Lann_Tarv) at [Moonrise Towers](../../locations/moonrise-towers.md) ([Shadow-Cursed Lands](../../locations/shadow-cursed-lands.md))
  - [Lucretious](https://bg3.wiki/wiki/Lucretious) at the [Circus of the Last Days](../../locations/circus-of-the-last-days.md) ([Rivington](../../locations/rivington.md))

## Notes

- This item can only be purchased, not crafted. Although this item should be able to be crafted via [Alchemy](../../core-rules/alchemy.md) by combining [Essence of Unicorn Horn](../other/essence-of-unicorn-horn.md) (procured from [Unicorn Horn](../other/unicorn-horn.md)) and any [Salt](../../core-rules/alchemy.md), Unicorn Horns are (perhaps somewhat ironically) not to be found in the game.
- This potion is particularly useful for a [Warlock](../../classes/warlock.md), due to the class regaining all spell slots after a [Short Rest](../../core-rules/resting.md).
- Unlike [Potions of Sleep](https://bg3.wiki/wiki/Potion_of_Sleep), this potion works on characters with [Fey Ancestry](../../features/passive/fey-ancestry.md)
- This potion allows [Sorcerers](../../classes/sorcerer.md) to transform their level 1 and 2 spell slots into sorcery points to be used later - for creating more spell slots or metamagic - with the following procedure. The exact number of sorcery points gained varies depending on the number of spell slots spent.

1. Repeatedly [Create Sorcery Points](../../features/actions/create-sorcery-points.md) using [Level 1 Spell Slots](../../spells/spells.md) and [Level 2 Spell Slots](../../spells/spells.md) until all are spent.
2. Consume this potion to restore all level 1 and 2 spell slots.
3. Steps 1 and 2 can be repeated as long as you have potions.
4. Consume the trove of [Sorcery Points](../../core-rules/sorcery-point.md) as desired.

## Bugs

- The potion is not programmed to restore Divination Wizard [prophecies](https://bg3.wiki/wiki/Prophecy), likely an oversight.
- This potion does not restore abilities granted by items which use the `OncePerShortRestPerItem` cooldown type, but *does* restore abilities granted by items which use the `OncePerShortRest` cooldown type, contrary to [Potion of Angelic Slumber](potion-of-angelic-slumber.md) which restores both types of Long and Short Rest-cooldown abilities on items.

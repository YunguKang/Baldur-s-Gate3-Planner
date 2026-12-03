---
id: suspicious-poison
title_en: Suspicious Poison
section: items/other
source_url: https://bg3.wiki/wiki/Suspicious_Poison
source_revision: 447591
source_lastmod: '2026-11-26T18:56:40Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Misc items
- Common items
uids:
- S_FOR_ThayanCellar_FakeHealingPotion
- b6f7f39f-9809-4f08-a2d9-73821e372da5
---

# Suspicious Poison

**Suspicious Poison** is a [Potion](../consumables/potions.md) which is meant to look like a [Potion of Healing](../consumables/potion-of-healing.md) but actually inflicts the [Poisoned](../../conditions/poisoned.md) condition when consumed. When thrown, it inflicts a notably more powerful condition than might be expected.*[See Notes]*

Don't be fooled - this 'potion' will leave you worse for wear.

## Properties

- [Miscellaneous Items](miscellaneous.md)
- Single Use
- Rarity: Common
- Weight: 0.1 kg (0.2 lb)
- Price: 10 gp
- UID `S_FOR_ThayanCellar_FakeHealingPotion` UUID `b6f7f39f-9809-4f08-a2d9-73821e372da5`

### Effect

[Bonus Action](../../core-rules/resources.md)

- Inflicts 3d6 (3~18) [Poison](../../core-rules/damage-types/poison.md) and applies [Poisoned](../../conditions/poisoned.md) for 10 turns if the user fails a [DC](../../core-rules/dice-rolls.md) 13 [Constitution](../../core-rules/abilities/constitution.md) [Saving Throw](../../core-rules/saving-throws.md)
  - Automatically reattempts the save at end of round to remove Poisoned.

**Suspicious Poison** can alternatively be thrown. [Action](../../core-rules/resources.md)

- [Throw](../../features/actions/throw.md) the poison to create a small [Poison Cloud](../../core-rules/surfaces/poison-cloud.md).
  - AoE: 1 m (3 ft) Radius
  - Duration: 1 turn
  - Deals 3d6 (3~18) [Poison](../../core-rules/damage-types/poison.md) damage to all creatures in the [Poison Cloud](../../core-rules/surfaces/poison-cloud.md).
  - Applies [Potion of Poison](../../conditions/potion-of-poison.md) condition on them for 3 turns. In addition, they must make a [DC](../../core-rules/dice-rolls.md) 13 [Constitution](../../core-rules/abilities/constitution.md) [Saving Throw](../../core-rules/saving-throws.md): or receive the [Poisoned](../../conditions/poisoned-suspicious-poison.md) condition for 10 rounds.
  - Creatures affected by the [Poisoned](../../conditions/poisoned-suspicious-poison.md) condition must make a [DC](../../core-rules/dice-rolls.md) 13 [Constitution](../../core-rules/abilities/constitution.md) [Saving Throw](../../core-rules/saving-throws.md) at the start of their turn or take 3d6 (3~18) [Poison](../../core-rules/damage-types/poison.md) damage. This damaging effect lasts for 10 turns or until a successful save is made.

## Condition: Poisoned

**[Poisoned](../../conditions/poisoned.md)**

Duration: 11 turns

- Suffers [Disadvantage](../../core-rules/advantage.md) on [Attack Rolls](../../core-rules/attacks.md) and [Ability Checks](../../core-rules/abilities.md).

## Where to find

- In the [Apothecary's Cellar](../../locations/apothecarys-cellar.md)

## Notes

- The inventory icon is identical to a [Potion of Healing](../consumables/potion-of-healing.md), and shares the `Drink` option as its primary menu action. This deception is presumably intended by the game.
  - The most beneficial use of this item is actually to use it as if it were a (surprisingly powerful) [Grenade](../consumables/grenades.md).
  - It cannot be used as a [Coating](../consumables/coatings.md), despite otherwise sharing common properties with this class of item.
  - It can be used with the Beer Barrel in Grymforge to kill the 2 Duergar harassing [Skickpit](../../creatures/skickpit.md) at the Grymforge Docks without a fight, though it does take a short while for it to kill them.

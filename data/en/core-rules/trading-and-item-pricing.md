---
id: trading-and-item-pricing
title_en: Trading and item pricing
section: core-rules
source_url: https://bg3.wiki/wiki/Trading_and_item_pricing
source_revision: 412967
source_lastmod: '2026-11-10T20:29:38Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Gameplay mechanics
---

# Trading and item pricing

> A calculator is available for this article at Widget:PriceCalculator.

**Trading** is a central [gameplay mechanic](gameplay-mechanics.md) in [Baldur's Gate 3](https://bg3.wiki/wiki/Baldur's_Gate_3) revolving around the sale and barter of [Items](../items/items.md) and [Gold](https://bg3.wiki/wiki/Gold). Depending on which [Character](https://bg3.wiki/wiki/Characters) is talking to a given [Trader](https://bg3.wiki/wiki/Trader), including the trader's [Attitude](attitude.md) to the character, the character's [Persuasion](skills/persuasion.md) value, and the [Difficulty](difficulty.md) setting of the game, a trade price multiplier is calculated. This multiplier is then applied to each item's inherent value, giving the prices for the character.

The price modifier is calculated as:

- P = max(1.0, 2.5 - persuasion modifier - difficulty modifier - attitude modifier)

An item's value is multiplied by the price modifier when buying, and divided by the modifier when selling, i.e., the smaller the total price modifier the better for the trading character.

## Trading discounts

When trading, the percentage discount displayed in the trading interface can be misleading because it is subtracted from a baseline markup, rather than representing a standard percentage off an item's final price. This baseline is determined by the game's difficulty level or custom rules.

Specifically, the difficulty modifier for pricing in [Explorer](difficulty.md) difficulty mode is.05; in [Balanced](difficulty.md) mode it is zero and in [Tactician](difficulty.md) and [Honour](difficulty.md) mode it is 1. This results in 3X pricing in Tactician and Honour mode, meaning that with a net [Persuasion](skills/persuasion.md) skill of zero (0) and [Attitude](attitude.md) of zero, items in Honour and Tactician mode have a mark-up of 200%.

The discount on Tactician and Honour Modes "maxes out" at -200% with +15 persuasion and 100 attitude, where each portion reduces the markup by 150% and 50% respectively. For example, while trading with a discount of -200%, the [Potent Robe](https://bg3.wiki/wiki/Potent_Robe) sells for 1,600 and can be bought back from the merchant for the same amount. In this scenario, a Persuasion score higher than 15 affords no higher discount. However, a character with a score of 16 (the normal maximum known to be achievable in game by also using the [Ring of Geniality](https://bg3.wiki/wiki/Ring_of_Geniality)) and 80 attitude yields the same -200% discount.

## Modifiers

### Persuasion modifier

A character's [Persuasion](skills/persuasion.md) value affects prices. Positive values will make prices more favourable (higher when selling, lower when buying) and vice-versa. On Explorer difficulty, characters have a higher Persuasion value if they are proficient in Persuasion because the [proficiency bonus](https://bg3.wiki/wiki/Proficiency_bonus) is higher on that difficulty. Each Persuasion value point changes the total modifier by 0.1, as detailed below.

- Persuasion modifier = Persuasion value × 0.1

### Game difficulty

Depending on the game difficulty set, the character receives certain advantages or disadvantages.

#### Explorer difficulty

On Explorer difficulty, the difficulty modifier is 0.5.

If a character is proficient in [Persuasion](skills/persuasion.md), they benefit from the higher [Proficiency](proficiency.md) bonus this difficulty provides, depending on their [character level](character-level.md), as detailed in the table below. This, in turn, increases the Persuasion modifier.

| Character level | Bonus (explorer difficulty) |
|---|---|
| 1 – 4 | +4 |
| 5 – 8 | +5 |
| 9 – 12 | +6 |

#### Tactician difficulty

In Tactician difficulty, the difficulty modifier is −0.5, meaning the total modifier is increased, making it more expensive to buy and lowering the sell price.

### Trader attitude

A trader's [Attitude](attitude.md) score represents how friendly a trader NPC is with a certain character. Each point of Attitude changes the total modifier by 0.005, resulting in a maximum attitude modifier of 0.5 at 100 Attitude.

- Attitude modifier = Attitude × 0.005

[Attitude](attitude.md) is visible in the Trading interface under the trader model. Hovering on the meter displays the exact Attitude score. Attitude is per-character, and can be modified by friendly or hostile actions against the NPC (or those nearby). One of easiest ways to gain Attitude is by gifting [Gold](https://bg3.wiki/wiki/Gold) or other items to a trader using the Barter interface. The amount of gold required to gain attitude scales depending on the level of the character.

| Level | Gold required to raise Attitude by 1 | Gold required to raise Attitude from 0 to 100 |
|---|---|---|
| 1 | 4 | 400 |
| 2 | 5 | 500 |
| 3 | 6 | 600 |
| 4 | 8 | 800 |
| 5 | 10 | 1000 |
| 6 | 14 | 1400 |
| 7 | 18 | 1800 |
| 8 | 24 | 2400 |
| 9 | 30 | 3000 |
| 10 | 36 | 3600 |
| 11 | 45 | 4500 |
| 12 | 45 | 4500 |

#### When is it optimal to gift?

Assuming one is only looking to buy once from a trader, calculate the cutoff above which gifting saves more than the value gifted.

- price reduced per gift value = base value / level modifier × 0.005 > 1

If this value is above 1, every gold gifted is worth more in discounts, so the character saves more by raising attitude to 100.

- base value > 200 × level modifier

For example, at level 4, this cutoff is 200 × 8 = 1600. If intending to buy more than 1600 total base value of items, one actually spends *less* total gold by gifting 800 gold to raise the trader's attitude to 100 first. Note that this refers to **base value** of items, not the price one sees at 0 attitude, which is usually more than 2 times the base value (see price modifier at the top of the article).

Another possibility is to respec the character in question with Withers. Then, while still at level 1, visit the relevant merchant and gift them 400 gold. The spend cutoff is then 200 x 4 + 100 x 2 = 1000. The 100 x 2 is because 100 attitude reduces prices by half of base price.

A more detailed breakdown of pricing considerations with discussion on their utility can be found on [reddit](https://www.reddit.com/r/BaldursGate3/comments/15rcyhm/ive_decoded_merchant_pricing/).

## Talking character

The trade price modifier used is based solely on the character who *initiates* dialogue with the trader. Even if the active character is switched in the trader screen, the first character's trade price modifier remains in use. Therefore, it is a good idea (if not somewhat tedious) to initiate all trade dialogues with the character who has the best trade multiplier.

For example: one could keep a [Hireling](https://bg3.wiki/wiki/Hireling) in camp for this specific purpose and have them join the active party roster only for trading. Without respeccing, the best choices are [Brinna Brightsong](https://bg3.wiki/wiki/Brinna_Brightsong) and [Jacelyn](https://bg3.wiki/wiki/Jacelyn) for their high [Charisma](abilities/charisma.md) and [proficiency](proficiency.md) in [Persuasion](skills/persuasion.md). Leaving them at level 1 minimises the cost of getting 100 approval from a trader (400 gold). Conversely, Brinna can get [Expertise](https://bg3.wiki/wiki/Expertise) in Persuasion at Level 3, increase her Charisma at Level 4, and get a higher proficiency bonus at level 5, where 100 approval costs 1000 gold. In light of these facts, one must weigh the various opportunity costs and results.

If the trading party member is [Disguised](../spells/level-1/disguise-self.md) when attitude changes happen, those changes only affect that specific disguise - not the character as a whole. Specifically, if the talking character is disguised while attitude is changed, the changes *only apply while in the form of that particular disguise*, and are not reflected in the character's normal form after the disguise is dismissed. To realize the changes, the same disguise must be reapplied. For example, if disguised as a Femme Dragonborn while donating gold to raise attitude, dismissing the disguise (or applying another disguise) and talking to the trader again with the same character will not show the improved attitude, but that of the undisguised form. Re-acquiring the disguised form of the Femme Dragonborn will once again provide access to the attitude as adjusted while disguised. Put another way, *the game engine keeps a separate attitude score for every aspect (or disguised form) that a character assumes with any merchant, anywhere (forever) - unless changed again in that disguised form.*

## See also

- Widget:PriceCalculator

## References

- [How Merchant and Traders Attitude work and effect Prices in Baldur's Gate 3](https://www.youtube.com/watch?v=GkQ5U7fQeuQ) – GaRy van Thos Gaming
- Annie Shi, *["Baldur’s Gate 3: How To Raise Merchant Attitude"](https://www.thegamer.com/baldurs-gate-3-bg3-how-to-raise-merchant-attitude/). thegamer.com*
- desirecampbell, [I've decoded merchant pricing](https://www.reddit.com/r/BaldursGate3/comments/15rcyhm/ive_decoded_merchant_pricing) reddit.com

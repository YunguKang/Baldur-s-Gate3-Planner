---
id: broken-promises
title_en: Broken Promises
section: items/consumables
source_url: https://bg3.wiki/wiki/Broken_Promises
source_revision: 416786
source_lastmod: '2026-11-24T20:59:17Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Bugs
- Potions
- Common items
uids:
- CONS_Hag_Broken_Promises
- 3575950d-c41a-448d-bb2d-cd08c78c88c6
---

# Broken Promises

**Broken Promises** is one of [Ethel's special potions](https://bg3.wiki/wiki/Ethel's_special_potions) that grants both a positive and harmful effect.

A parasite swims in the bottom of this bottle, fat with strength.

## Properties

- [Potions](potions.md)
- Single Use
- Rarity: Common
- Weight: 0.1 kg (0.2 lb)
- Price: 1 gp
- UID `CONS_Hag_Broken_Promises` UUID `3575950d-c41a-448d-bb2d-cd08c78c88c6`

### Effect

[Bonus Action](../../core-rules/resources.md)

- Consume the potion to inflict [Broken Promises](../../conditions/broken-promises-condition.md) on yourself.

## Condition: Broken Promises

**[Broken Promises](../../conditions/broken-promises-condition.md)**

Duration: Until [long rest](../../core-rules/resting.md)

- [Strength](../../core-rules/abilities/strength.md) is increased by 2 until the next [Long Rest](../../core-rules/resting.md).
- Upon resting, Strength is indefinitely reduced by 1.

## Where to find

- At the end of the [Overgrown Tunnel](../../locations/overgrown-tunnel.md), in the Acrid Workshop

## Notes

- This is the only potion in Auntie Ethel's workshop with a short-term benefit and long-term detriment.
- If the player character wants the potion's short-term benefit, its negative effect can be mitigated with the following strategies:
  - Fixed-value Strength gear ([Club of Hill Giant Strength](../../equipment/weapons/club-of-hill-giant-strength.md), [Handmaiden's Mace](../../equipment/weapons/handmaidens-mace.md), or [Gauntlets of Hill Giant Strength](../../equipment/handwear/gauntlets-of-hill-giant-strength.md)) and elixirs ([Hill Giant](elixir-of-hill-giant-strength.md) or [Cloud Giant](elixir-of-cloud-giant-strength.md)) ignores the penalty.
  - Killing the character who consumed the potion (they must actually be [Dead](../../conditions/dead.md) and not rolling death saves) and reviving them with [Withers](../../creatures/withers.md) or a [Scroll of Revivify](scroll-of-revivify.md) removes the effect.
    - However, this also removes certain other 'permanent' effects, such as [Loviatar's Love](../../conditions/loviatars-love.md).
  - Respec with [Withers](../../creatures/withers.md) into a build which does not utilize strength.
  - If one plans to take a story path which permanently removes one character from the party roster (such as sacrificing someone to [BOOOAL](../../creatures/boooal.md)), this potion can be given to them.
    - Similarly, the potion can be given to a [hireling](../../core-rules/hirelings.md) one plans to later dismiss.
  - Consume the potion after taking the final long rest at the end of the game.
- Drinking the potion grants the [An Acquired Taste](../../backgrounds/guild-artisan.md) to party members with the [Guild Artisan](../../backgrounds/guild-artisan.md) background.

## Bugs

- As the short-term Strength bonus is tagged as [Cursed](../../conditions/technical/cursed-status-group.md), but not the long-term penalty, using [Remove Curse](../../spells/level-3/remove-curse.md) removes only the benefit.

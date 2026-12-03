---
id: fiery-return
title_en: Fiery Return
section: features/passive
source_url: https://bg3.wiki/wiki/Fiery_Return
source_revision: 432561
source_lastmod: '2026-11-28T13:24:35Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Passive item features
- Bugs
- Passive features
uids:
- MAG_Fire_BonusActionOnFireSpell_Passive
properties:
  _: 'Recharge: Per attack'
---

# Fiery Return

**Fiery Return** is a passive feature that grants extra bonus actions when you deal fire damage with a leveled spell.

## Description

When you deal [Fire](../../core-rules/damage-types/fire.md) damage with a levelled spell, you [Burn](../../conditions/burning.md) yourself and gain an additional [Bonus Action](../../core-rules/resources.md) this round.

## Properties

- **Details**

- Recharge: Per attack

## Technical details

UID

`MAG_Fire_BonusActionOnFireSpell_Passive`

Property flags: OncePerAttack

Stats functor context: `OnDamage`

## Condition: Extra Bonus Action

**[Extra Bonus Action](../../conditions/extra-bonus-action.md)**

Duration: 1 turn

- Grants an additional [Bonus Action](../../core-rules/resources.md) on this turn.

## Condition: Burning

**[Burning](../../conditions/burning.md)**

Duration: 2 turns

- Takes 1d4 [Fire](../../core-rules/damage-types/fire.md) damage per turn.

## How to learn

Granted by the equipment:

- [Circlet of Fire](../../equipment/headwear/circlet-of-fire.md) *(legacy)*
- [Pyroquickness Hat](../../equipment/headwear/pyroquickness-hat.md)

## Notes

- The conditions for activating Fiery Return are to deal fire damage with a non-cantrip spell *or* a melee spell attack roll.
  - Attacks with a [Flame Blade](../../spells/level-2/flame-blade.md) conjured by the druid spell count as melee spell attacks, so they trigger Fiery Return. However, this is not true of a Flame Blade summoned by a [mephistopheles tiefling's](https://bg3.wiki/wiki/Mephistopheles_tiefling) racial feature or a permanent Flame Blade acquired through the exploit described [here](../../spells/level-2/flame-blade.md).
  - The [Daredevil Gloves](../../equipment/handwear/daredevil-gloves.md) can turn ranged spell attacks into melee spell attacks, so cantrips like [Fire Bolt](../../spells/level-0/fire-bolt.md) *can* trigger Fiery Return when paired with the gloves.

## Bugs

- If Fiery Return is triggered with a [Bonus Action](../../core-rules/resources.md) (for example, with [Metamagic: Quickened Spell](metamagic-quickened-spell.md)), the extra bonus action granted by this passive is wasted and consumed immediately.
- [Hellcrawler](../actions/hellcrawler.md), a class action granted by the [Helldusk Boots](../../equipment/footwear/helldusk-boots.md), triggers Fiery Return, essentially negating the bonus action cost.
- [Searing Smite](../../spells/level-1/searing-smite.md) does not trigger Fiery Return.

---
id: lay-bare-their-weakness
title_en: Lay Bare Their Weakness
section: features/passive
source_url: https://bg3.wiki/wiki/Lay_Bare_Their_Weakness
source_revision: 432736
source_lastmod: '2026-11-28T13:24:35Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Passive item features
- Passive features
uids:
- MAG_Monk_Magic_Hat_Passive
---

# Lay Bare Their Weakness

**Lay Bare Their Weakness** is a passive feature that increases the difficulty to resist the wearer's spells.

## Description

After dealing damage with an unarmed attack, the wearer gains a +1 bonus to their [spell save DC](../../core-rules/dice-rolls.md) until the end of their turn.

## Technical details

UID

`MAG_Monk_Magic_Hat_Passive`

Stats functor context: `OnDamage`

## Condition: Those Laid Bare

**[Those Laid Bare](https://bg3.wiki/wiki/Those_Laid_Bare)**

Duration: 1 turn

- Affected entity has a +1 bonus to save against [spell DC](../../core-rules/dice-rolls.md).

## How to learn

Granted by the equipment:

- [Hat of Uninhibited Kushigo](../../equipment/headwear/hat-of-uninhibited-kushigo.md)

## Notes

- This only triggers on melee unarmed attacks, not on [Throwing](../actions/throw.md) attacks.
- The effect cannot stack beyond +1 with subsequent unarmed attacks, even if performed on the same turn.
- Though seemingly a great choice for the [Elemental Disciplines](../other/elemental-disciplines.md) of [Way of the Four Elements](../../classes/subclasses/way-of-the-four-elements.md) monks, the effect only lasts until the beginning of the wearer's next turn, limiting its usefulness to scenarios such as the following:
  - A monk could use [Flurry of Blows](../actions/flurry-of-blows.md) (bonus action) before performing an action on the same turn imposing a spell DC saving throw.
  - One could use their action to perform an unarmed attack, then cast a spell with a bonus action, such as via [Metamagic: Quickened Spell](metamagic-quickened-spell.md).
  - One could use some means of gaining additional actions during their turn, such as from being [Hastened](../../conditions/hastened-condition.md) or using an [Elixir of Bloodlust](https://bg3.wiki/wiki/Elixir_of_Bloodlust_(condition)).
  - One could use an action that imposes saving throws throughout multiple turns, such as [Clench of the North Wind](../actions/clench-of-the-north-wind.md). The effect need not be active when the action is first used; the attacker can perform an unarmed attack on a subsequent turn to impose the harder spell save DC for that turn.

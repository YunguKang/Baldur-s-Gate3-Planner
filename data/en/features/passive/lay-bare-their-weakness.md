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

After dealing damage with an unarmed attack, the wearer gains a +1 bonus to their [spell save DC](https://bg3.wiki/wiki/Spell_Save_DC) until the end of their turn.

## Technical details

UID

`MAG_Monk_Magic_Hat_Passive`

Stats functor context: `OnDamage`

## Condition: Those Laid Bare

**[Those Laid Bare](https://bg3.wiki/wiki/Those_Laid_Bare)**

Duration: 1 turn

- Affected entity has a +1 bonus to save against [spell DC](https://bg3.wiki/wiki/Spell_save_DC).

## How to learn

Granted by the equipment:

- [Hat of Uninhibited Kushigo](https://bg3.wiki/wiki/Hat_of_Uninhibited_Kushigo)

## Notes

- This only triggers on melee unarmed attacks, not on [Throwing](https://bg3.wiki/wiki/Throw) attacks.
- The effect cannot stack beyond +1 with subsequent unarmed attacks, even if performed on the same turn.
- Though seemingly a great choice for the [Elemental Disciplines](https://bg3.wiki/wiki/Elemental_Disciplines) of [Way of the Four Elements](https://bg3.wiki/wiki/Way_of_the_Four_Elements) monks, the effect only lasts until the beginning of the wearer's next turn, limiting its usefulness to scenarios such as the following:
  - A monk could use [Flurry of Blows](https://bg3.wiki/wiki/Flurry_of_Blows) (bonus action) before performing an action on the same turn imposing a spell DC saving throw.
  - One could use their action to perform an unarmed attack, then cast a spell with a bonus action, such as via [Metamagic: Quickened Spell](https://bg3.wiki/wiki/Metamagic:_Quickened_Spell).
  - One could use some means of gaining additional actions during their turn, such as from being [Hastened](https://bg3.wiki/wiki/Hastened_(condition)) or using an [Elixir of Bloodlust](https://bg3.wiki/wiki/Elixir_of_Bloodlust_(condition)).
  - One could use an action that imposes saving throws throughout multiple turns, such as [Clench of the North Wind](https://bg3.wiki/wiki/Clench_of_the_North_Wind). The effect need not be active when the action is first used; the attacker can perform an unarmed attack on a subsequent turn to impose the harder spell save DC for that turn.

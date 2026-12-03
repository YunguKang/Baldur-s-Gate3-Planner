---
id: rampage
title_en: Rampage
section: features/passive
source_url: https://bg3.wiki/wiki/Rampage
source_revision: 438259
source_lastmod: '2026-11-28T13:22:17Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Bugs
- Passive features
uids:
- Rampage
---

# Rampage

**Rampage** is a passive feature available to some [Gnolls](https://bg3.wiki/wiki/Gnoll) that gives them the ability to quickly move and bite a foe after downing a creature.

## Description

When a [Gnoll](https://bg3.wiki/wiki/Gnoll) [Downs](https://bg3.wiki/wiki/Downed) a creature with a melee attack, the gnoll can use a [Bonus Action](https://bg3.wiki/wiki/Bonus_Action) to move up to half its [Movement Speed](https://bg3.wiki/wiki/Movement_Speed) and make a bite attack.

## Technical details

UID

`Rampage`

Property flags: Highlighted

Stats functor context: `OnDamage`

## Condition: Rampage

**[Rampage](https://bg3.wiki/wiki/Rampage_(condition))**

Duration: 1 turn

- When a gnoll Downs a creature with a melee attack on its turn, it regains 1 bonus action and half of its [movement speed](https://bg3.wiki/wiki/Movement_speed).

## How to learn

Used by creatures:

- ['Barnabus'](https://bg3.wiki/wiki/%27Barnabus%27), ['Timothy'](https://bg3.wiki/wiki/%27Timothy%27), ['Tomelia'](https://bg3.wiki/wiki/%27Tomelia%27), [Gnoll Fang of Yeenoghu](https://bg3.wiki/wiki/Gnoll_Fang_of_Yeenoghu), [Gnoll Hunter](https://bg3.wiki/wiki/Gnoll_Hunter), [Newborn Gnoll](https://bg3.wiki/wiki/Newborn_Gnoll)

## Bugs

- Despite the description, this features lacks any code to allow a Gnoll to bite using a bonus action.

## Brief preview

When [downing](https://bg3.wiki/wiki/Downed_(condition)) a creature with a melee attack, can use a [bonus action](https://bg3.wiki/wiki/Bonus_action) to move up to half its [movement speed](https://bg3.wiki/wiki/Movement_speed) and [bite](https://bg3.wiki/wiki/Bite_(Gnoll)).

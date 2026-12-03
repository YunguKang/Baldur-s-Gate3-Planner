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

**Rampage** is a passive feature available to some [Gnolls](../../races/gnoll.md) that gives them the ability to quickly move and bite a foe after downing a creature.

## Description

When a [Gnoll](../../races/gnoll.md) [Downs](../../conditions/downed.md) a creature with a melee attack, the gnoll can use a [Bonus Action](../../core-rules/resources.md) to move up to half its [Movement Speed](../../core-rules/resources.md) and make a bite attack.

## Technical details

UID

`Rampage`

Property flags: Highlighted

Stats functor context: `OnDamage`

## Condition: Rampage

**[Rampage](../../conditions/rampage-condition.md)**

Duration: 1 turn

- When a gnoll Downs a creature with a melee attack on its turn, it regains 1 bonus action and half of its [movement speed](../../core-rules/resources.md).

## How to learn

Used by creatures:

- ['Barnabus'](../../creatures/barnabus.md), ['Timothy'](../../creatures/timothy.md), ['Tomelia'](../../creatures/tomelia.md), [Gnoll Fang of Yeenoghu](../../creatures/gnoll-fang-of-yeenoghu.md), [Gnoll Hunter](../../creatures/gnoll-hunter.md), [Newborn Gnoll](../../creatures/newborn-gnoll.md)

## Bugs

- Despite the description, this features lacks any code to allow a Gnoll to bite using a bonus action.

## Brief preview

When [downing](../../conditions/downed.md) a creature with a melee attack, can use a [bonus action](../../core-rules/resources.md) to move up to half its [movement speed](../../core-rules/resources.md) and [bite](../actions/bite-gnoll.md).

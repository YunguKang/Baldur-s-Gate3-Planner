---
id: murder-hungry
title_en: Murder Hungry
section: features/passive
source_url: https://bg3.wiki/wiki/Murder_Hungry
source_revision: 432904
source_lastmod: '2026-11-28T13:23:08Z'
retrieved: '2026-12-03'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Bugs
- Passive features
uids:
- MurderHungry
---

# Murder Hungry

**Murder Hungry** is a passive feature related to the condition [Unstoppable](../../conditions/unstoppable.md). Each time a creature with this feature kills another creature, they gain another charge of Unstoppable.

## Description

Each time you kill a creature, gain 1 charge of Unstoppable.

## Technical details

UID

`MurderHungry`

Property flags: Highlighted

Stats functor context: `OnDamage`

## Condition: Unstoppable

**[Unstoppable](../../conditions/unstoppable.md)**

- Reduce the next damage taken by the entity to 1 and consumes one charge of Unstoppable. Unstoppable creatures cannot be moved by any external forces — mundane or magical.

## How to learn

Used by creatures:

- [Blythe](../../creatures/blythe.md), [Cirian](../../creatures/cirian.md), [Derysia](../../creatures/derysia.md), [Eni](../../creatures/eni.md), [Feona](../../creatures/feona.md), [Fustian](../../creatures/fustian.md), [Glyria](../../creatures/glyria.md), [Kevo Phogge](../../creatures/kevo-phogge.md), [Luke](../../creatures/luke.md), [M'alice](../../creatures/malice.md), [Mitchia](../../creatures/mitchia.md), [Nov Shmoz](../../creatures/nov-shmoz.md), [Rycke](../../creatures/rycke.md), [Spaulder](../../creatures/spaulder.md)

Other ways to learn:

Used by members of the [Cult of Bhaal](https://bg3.wiki/wiki/Cult_of_Bhaal).

## Bugs

- A [druid](../../classes/druid.md) using a [Wild Shape](../actions/wild-shape.md) form that receives enough damage to lose the form triggers this feature.

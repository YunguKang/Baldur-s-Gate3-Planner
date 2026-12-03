---
id: slow-actions
title_en: 'Slow: Actions'
section: features/passive
source_url: https://bg3.wiki/wiki/Slow:_Actions
source_revision: 433162
source_lastmod: '2026-11-28T13:27:03Z'
retrieved: '2026-12-03'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Bugs
- Passive features
uids:
- Slow_ActionPoint
---

# Slow: Actions

**Slow: Actions** is a passive feature applied to a target afflicted with [Slowed](../../conditions/slowed.md) and is a component of the Slow effect.

## Description

You can't take both an action and a bonus action. If you take an action, you lose a bonus action, and vice versa.

You also can't make more than 1 attack per turn.

## Technical details

UID

`Slow_ActionPoint`

Stats functor context: `OnCast`

## How to learn

Other ways to learn:

- Applied to creatures afflicted with [Slowed](../../conditions/slowed.md).

## Notes

- The resource limitation component of this effect does not function exactly as described. Instead, a single resource of one type will be removed *after* consuming all the resources of the other type. For example, a [Thief](../../classes/subclasses/thief.md) with 1 [Action](../../core-rules/resources.md) and 2 [Bonus Actions](../../core-rules/resources.md) will not lose the action point until consuming both bonus actions. Conversely, using the action will only remove a single bonus action. Also, since the the resources are not removed until afterwards, consuming both resources simultaneously such as with [Searing Smite](../../spells/level-1/searing-smite.md) will bypass this effect.

## Bugs

- This passive does not prevent a creature from making multiple attacks unless they somehow receive it between attacks on their own turn.

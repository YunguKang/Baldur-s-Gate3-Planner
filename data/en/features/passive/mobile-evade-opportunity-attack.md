---
id: mobile-evade-opportunity-attack
title_en: 'Mobile: Evade Opportunity Attack'
section: features/passive
source_url: https://bg3.wiki/wiki/Mobile:_Evade_Opportunity_Attack
source_revision: 439296
source_lastmod: '2026-11-28T13:22:52Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Bugs
- Passive features
uids:
- Mobile_CounterAttackOfOpportunity
---

# Mobile: Evade Opportunity Attack

> See also: [Mobile](mobile.md) and [Mobile: Evade Difficult Terrain](mobile-evade-difficult-terrain.md)

**Mobile: Evade Opportunity Attack** is a [passive feature](../../core-rules/passive-feature.md) granted by the [Mobile](../../feats/feats.md) feat. It lets a creature move away from a target without provoking an [Opportunity Attack](opportunity-attack.md), after they have made a melee attack against that target.

## Description

If you move after making a melee attack, you don't provoke [Opportunity Attacks](opportunity-attack.md) from your target.

This effect still works if your attack misses.

## Technical details

UID

`Mobile_CounterAttackOfOpportunity`

Property flags: Highlighted

Stats functor context: `OnAttack`

## Condition: Sluggardly

**[Sluggardly](../../conditions/sluggardly.md)**

Duration: 1 turn

- Can't make an [Opportunity Attack](opportunity-attack.md) against its most recent attacker.

## How to learn

Granted by the feats: [Mobile (feat)](../../feats/feats.md)

Used by creatures:

- [Dadger](../../creatures/dadger.md), [Erus](../../creatures/erus.md), [Faona](../../creatures/faona.md), [Galleass](../../creatures/galleass.md), [Gurira](../../creatures/gurira.md), [Heen](../../creatures/heen.md), [Helenia](../../creatures/helenia.md), [Jacko](../../creatures/jacko.md), [Loretta](../../creatures/loretta.md), [Morra](../../creatures/morra.md), [Smathers](../../creatures/smathers.md), [Thamberg](../../creatures/thamberg.md), [The Warden](../../creatures/the-warden.md), [Theoda](../../creatures/theoda.md), [Triava](../../creatures/triava.md), [Yonni](../../creatures/yonni.md)

## Notes

- This feature triggers on melee spell attacks.

## Bugs

- Due to a coding error, a creature affected by [Sluggardly](../../conditions/sluggardly.md) cannot make an Opportunity Attack against a target with this passive who inflicted Sluggardly to a different creature during the turn.

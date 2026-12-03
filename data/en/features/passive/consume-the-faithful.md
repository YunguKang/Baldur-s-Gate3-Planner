---
id: consume-the-faithful
title_en: Consume the Faithful
section: features/passive
source_url: https://bg3.wiki/wiki/Consume_the_Faithful
source_revision: 440559
source_lastmod: '2026-11-28T13:23:08Z'
retrieved: '2026-12-03'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Passive features
uids:
- ConsumeTheFaithful
- ConsumeTheFaithful_Hardcore
properties:
  Details: 'Cost: Reaction'
---

# Consume the Faithful

**Consume the Faithful** is a passive feature used by the [Apostle of Myrkul](../../creatures/apostle-of-myrkul.md). This feature consumes a [Necromite](../../creatures/necromite.md) that is using [For the Lord of Bones!](../actions/for-the-lord-of-bones.md) on it. Allows the Apostle to cast [Finger of Death](../../spells/level-7/finger-of-death.md) once per Necromite.

## Description

Consume a [necromite](../../creatures/necromite.md)'s soul to gain the ability to cast [Finger of Death](../../spells/level-7/finger-of-death.md).

**(Tactician and above)** Heals the caster for 8d8 [Hit Points](../../core-rules/hit-points.md).

## Properties

- **Details**: Cost: [Reaction](../../core-rules/resources.md)

## Technical details

UIDs

`ConsumeTheFaithful`

`ConsumeTheFaithful_Hardcore`

Tactician and above difficulty

Property flags: Highlighted

Stats functor context: `OnAttacked`, `OnCast`

## Condition: Reaper's Rewards

**[Reaper's Rewards](../../conditions/reapers-rewards.md)**

Duration: 1 turn

- Consumed a necromite's soul and gained the ability to cast [Finger of Death](../../spells/level-7/finger-of-death.md).

## How to learn

Used by creatures:

- [Apostle of Myrkul](../../creatures/apostle-of-myrkul.md)

## Notes

- Consume the Faithful manually triggers and consumes a [Reaction](../../core-rules/resources.md) resource when a [Necromite](../../creatures/necromite.md) uses [For the Lord of Bones!](../actions/for-the-lord-of-bones.md).

## Brief preview

Consume a [necromite](../../creatures/necromite.md) to gain [Finger of Death](../../spells/level-7/finger-of-death.md). On [Tactician](../../core-rules/difficulty.md) and above: Also heals caster for 8d8 [HP](https://bg3.wiki/wiki/HP).

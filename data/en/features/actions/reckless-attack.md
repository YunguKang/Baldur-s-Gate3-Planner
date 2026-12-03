---
id: reckless-attack
title_en: Reckless Attack
section: features/actions
source_url: https://bg3.wiki/wiki/Reckless_Attack
source_revision: 433722
source_lastmod: '2026-11-28T13:22:03Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Weapon actions
- Melee weapon attacks
- Actions
uids:
- Target_RecklessAttack
properties:
  Cost: Action
  Damage: Normal weapon damage
  Details:
  - Melee Weapon Attack Roll
  - 'Range: Normal weapon range'
---

# Reckless Attack

> For the passive feature that grants this class action, see [Reckless Attack (passive feature)](../passive/reckless-attack-passive-feature.md).

**Reckless Attack** is a [Barbarian](../../classes/barbarian.md) weapon action that grants [advantage](../../core-rules/advantage.md) on melee and throw attacks for 1 round, but makes all incoming attacks targetting the barbarian also have advantage for the same duration.

It can alternatively be triggered as a free post-strike reaction on a miss (provided the attack was not already benefiting from advantage).

## Description

Until your next turn, you have [Advantage](../../core-rules/advantage.md) on [Attack Rolls](../../core-rules/attacks.md), but enemies also have advantage on attack rolls against you.

## Properties

- **Cost**: [Action](../../core-rules/resources.md)
- **Damage**: Normal weapon damage
- **Details**
  - Melee Weapon [Attack Roll](../../core-rules/attacks.md)
  - Range: Normal weapon range

## Technical details

UID

`Target_RecklessAttack`

Spell flags

[IsHarmful](../../spells/technical/isharmful-spell-flag.md), [IsMelee](../../spells/technical/ismelee-spell-flag.md)

## Condition: Reckless Attack

**[Reckless Attack](../../conditions/reckless-attack-condition.md)**

Duration: 1 turn

- Affected entity has [Advantage](../../core-rules/advantage.md) on Melee and Throwing [Attack Rolls](../../core-rules/attacks.md). Enemies have Advantage on Attack Rolls against it.

## How to learn

Classes:

- Class level 2: [Barbarian](../../classes/barbarian.md)

Used by creatures: [Abby](../../creatures/abby.md), [Arthus](../../creatures/arthus.md), [Baff Elkhorn](../../creatures/baff-elkhorn.md), [Bearclaw](../../creatures/bearclaw.md), [Bedi](../../creatures/bedi.md), [Bombasto](../../creatures/bombasto.md), [Bor](../../creatures/bor.md), [Dror Ragzlin](../../creatures/dror-ragzlin.md), [Garmor](../../creatures/garmor.md), [Gleeful Clong](../../creatures/gleeful-clong.md), [Haseid](../../creatures/haseid.md), [Inku Neza](../../creatures/inku-neza.md), [Lady Flux](../../creatures/lady-flux.md), [Lobo Denysse](../../creatures/lobo-denysse.md), [Lord Jannath's Bodyguard](../../creatures/lord-jannaths-bodyguard.md), [Mask of Vengeance (The Blushing Mermaid)](../../creatures/mask-of-vengeance-the-blushing-mermaid.md), [Morgya](../../creatures/morgya.md), [Shiv Dahlia](../../creatures/shiv-dahlia.md), [Skoona](../../creatures/skoona.md), [Somi](../../creatures/somi.md), [Tairn](../../creatures/tairn.md), [Thudd](../../creatures/thudd.md), [Tusgront](../../creatures/tusgront.md), [Ulma](../../creatures/ulma.md), and [Vol](../../creatures/vol.md)

## Notes

- While Reckless Attack (both the action and post-strike reaction) must be made with a melee weapon attack, *all* subsequent melee and throwing attacks for the turn gain [Advantage](../../core-rules/advantage.md).

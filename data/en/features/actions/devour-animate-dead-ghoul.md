---
id: devour-animate-dead-ghoul
title_en: Devour (Animate Dead Ghoul)
section: features/actions
source_url: https://bg3.wiki/wiki/Devour_(Animate_Dead_Ghoul)
source_revision: 440809
source_lastmod: '2026-11-28T13:26:34Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Actions with unspecified attack roll type
- Class actions
- Actions
- Sources of Slashing damage
uids:
- Target_Devour_Ghoul_AnimateDead
properties:
  Cost: Action
  'Damage: 3~30 + modifiers': 3d10 + Strength or Dexterity modifier Slashing
  'Healing: 3~30': 3d10 Healing
  Details:
  - Attack Roll
  - 'Melee: 1.5 m (5 ft)'
  - 'Targets: 1 Knocked Out, Prone, or Sleeping target'
---

# Devour (Animate Dead Ghoul)

> This article is about the version of the ability available to ghouls raised with Animate Dead. For other uses, see [Devour (disambiguation)](https://bg3.wiki/wiki/Devour_(disambiguation)).

**Devour** is a class action used by [ghouls](../../races/ghoul.md) raised via [Animate Dead](../../spells/level-3/animate-dead.md) or [Danse Macabre](../../spells/level-5/danse-macabre.md). This ability allows these ghouls to bite disabled opponents, inflicting great damage and healing themselves.

## Description

Bite a knocked down, prone, or sleeping target, and deal 3d10 + Strength Modifier [Slashing](../../core-rules/damage-types/slashing.md) damage. Heal that many hit points.

## Properties

- **Cost**: [Action](../../core-rules/resources.md)
- **Damage: 3~30 + modifiers**: 3d10 + [Strength or Dexterity modifier](../../equipment/weapon-properties/finesse.md) [Slashing](../../core-rules/damage-types/slashing.md)
- **Healing: 3~30**: 3d10 [Healing](../../core-rules/healing.md)
- **Details**
  - [Attack Roll](../../core-rules/attacks.md)
  - Melee: 1.5 m (5 ft)
  - Targets: 1 [Knocked Out](../../conditions/knocked-out.md), [Prone](../../conditions/prone.md), or [Sleeping](../../conditions/sleeping.md) target

## Technical details

UID

`Target_Devour_Ghoul_AnimateDead`

Spell flags

[IsEnemySpell](../../spells/technical/isenemyspell-spell-flag.md), [IsHarmful](../../spells/technical/isharmful-spell-flag.md), [IsMelee](../../spells/technical/ismelee-spell-flag.md)

## How to learn

Used by creatures: [Ghoul (Animate Dead)](../../creatures/ghoul-animate-dead.md) and [Ghoul (Danse Macabre)](../../creatures/ghoul-danse-macabre.md)

## Notes

- This action cannot target [undeads](../../races/undead.md).

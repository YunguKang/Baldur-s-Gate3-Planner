---
id: psionic-visage
title_en: Psionic Visage
section: features/actions
source_url: https://bg3.wiki/wiki/Psionic_Visage
source_revision: 431410
source_lastmod: '2026-11-28T13:27:52Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Honour mode
- Class actions
- Sources of Psychic damage
- Legendary actions
uids:
- Shout_UND_Nere_PsychicMirror
properties:
  Details:
  - 'Range: Self'
  - 'AoE: 6 m (20 ft) Radius'
  - 'Recharge: Per turn'
  - 'Duration: 1 turn'
---

# Psionic Visage

This page is about content exclusive to [Honour mode](../../core-rules/difficulty.md).

**Psionic Visage** is a legendary reaction available to [Nere](../../creatures/nere.md) in Honour mode.

When attacked, Nere can cast Psionic Visage to protect himself from [Physical](../../core-rules/damage.md) damage with 3 psionic copies of himself.

## Description

Summon 3 psychic copies of yourself to protect you. As long as one of those copies remain, you are [Immune](../../core-rules/resistances.md) to [Bludgeoning](../../core-rules/damage-types/bludgeoning.md), [Piercing](../../core-rules/damage-types/piercing.md), and [Slashing](../../core-rules/damage-types/slashing.md) damage.

When the caster is struck, a Psionic Visage will [Detonate](shatter-visage.md).

## Properties

Damage: 2~122d6 [Psychic](../../core-rules/damage-types/psychic.md) (Per visage detonation)

- **Details**
  - Range: Self
  - AoE: 6 m (20 ft) Radius
  - Recharge: Per turn
  - Duration: 1 turn

## Technical details

UID

`Shout_UND_Nere_PsychicMirror`

Action triggered by reaction

## Condition: Psionic Visages

**[Psionic Visages](../../conditions/psionic-visages.md)**

Duration: 1 turn

- Affected entity is [Immune](../../core-rules/resistances.md) to [Bludgeoning](../../core-rules/damage-types/bludgeoning.md), [Piercing](../../core-rules/damage-types/piercing.md), and [Slashing](../../core-rules/damage-types/slashing.md) damage while a Psionic Visage stands.
- When the caster is struck, a visage will [Shatter](shatter-visage.md), striking the attacker directly.

## How to learn

Used by creatures: [Nere](../../creatures/nere.md)

## Notes

- This legendary action will trigger from many offensive actions that do not require an attack roll. Examples include [Command](../../spells/level-1/command.md), [Create Water](../../spells/level-1/create-water.md), and area of effect damage from throwables (but not from a [Spiked Bulb](../../items/consumables/spiked-bulb.md)).
- The visages will disappear at the start of Nere's next turn if they are not destroyed.
- Nere can only trigger this reaction while he has the condition [Legendary Action: Psionic Visage](../../conditions/legendary-action-psionic-visage-condition.md).

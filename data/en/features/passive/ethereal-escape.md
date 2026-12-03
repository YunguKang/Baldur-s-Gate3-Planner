---
id: ethereal-escape
title_en: Ethereal Escape
section: features/passive
source_url: https://bg3.wiki/wiki/Ethereal_Escape
source_revision: 442820
source_lastmod: '2026-11-28T13:22:32Z'
retrieved: '2026-12-03'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Passive features
uids:
- EtherealEscape_Incubus
properties:
  Details: 'Cost: Reaction'
---

# Ethereal Escape

**Ethereal Escape** is a passive feature/reaction that grants the creature the ability to automatically disappear when damaged. It is similar to the effect of [Blink](../../conditions/blink-condition.md), except this effect is guaranteed.

## Description

When damaged, the Incubus escapes to the Ethereal Plane. He returns to the battlefield at the start of his next turn.

## Properties

- **Details**: Cost: [Reaction](../../core-rules/resources.md)

## Technical details

UID

`EtherealEscape_Incubus`

Property flags: Highlighted

Stats functor context: `OnDamaged`

## Condition: Ethereal Escape

**[Ethereal Escape](../../conditions/ethereal-escape-condition.md)**

Duration: 1 turn

- As a [Reaction](../../core-rules/resources.md) to receiving damage, the incubus has travelled to the Ethereal Plane and can't be damaged or targeted until it returns at the start of its next turn.

## How to learn

Used by creatures:

- [Haarlep](../../creatures/haarlep.md)

## Notes

- Inhibited by some reaction blocking conditions such as [Stunned](../../conditions/stunned.md) or [Prone](../../conditions/prone.md), but **not** [Shocking Grasp](../../conditions/shocking-grasp-condition.md).

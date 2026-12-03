---
id: shadow-arts-pass-without-trace
title_en: 'Shadow Arts: Pass Without Trace'
section: features/actions
source_url: https://bg3.wiki/wiki/Shadow_Arts:_Pass_Without_Trace
source_revision: 423039
source_lastmod: '2026-11-28T13:25:20Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Class actions
- Actions
- Ki actions
uids:
- Shout_PassWithoutTrace_Monk
properties:
  Cost: Action + 2 Ki Points
  Details:
  - 'Range: Self'
  - 'AoE: 10 m (33 ft) Radius'
  - Concentration
  - 'Duration: Until long rest'
---

# Shadow Arts: Pass Without Trace

> This article is about the Way of Shadow monk action. For the Abjuration spell, see [Pass Without Trace](../../spells/level-2/pass-without-trace.md).

**Shadow Arts: Pass Without Trace** is a [Way of Shadow](../../classes/subclasses/way-of-shadow.md) monk class action that grants a stealth bonus to the caster and nearby allies.

## Description

Call forth a veil of shadow and silence that gives you and nearby allies a +10 bonus to [Stealth](../../core-rules/skills/stealth.md) [checks](../../core-rules/abilities.md).

## Properties

- **Cost**: [Action](../../core-rules/resources.md) + 2 [Ki Points](../other/ki-point.md)
- **Details**
  - Range: Self
  - AoE: 10 m (33 ft) Radius
  - [Concentration](../../core-rules/concentration.md)
  - Duration: Until [long rest](../../core-rules/resting.md)

## Technical details

UID

`Shout_PassWithoutTrace_Monk`

Spell flags

[HasSomaticComponent](../../spells/technical/hassomaticcomponent-spell-flag.md), [Invisible](../../spells/technical/invisible-spell-flag.md), [IsConcentration](../../spells/technical/isconcentration-spell-flag.md)

## Condition: Pass Without Trace Aura

**[Pass Without Trace Aura](../../conditions/pass-without-trace-aura.md)**

Duration: Until [long rest](../../core-rules/resting.md)

- This entity and nearby allies have a +10 bonus to [Stealth](../../core-rules/skills/stealth.md) [Checks](../../core-rules/abilities.md).

## How to learn

Classes:

- Class level 3: [Way of Shadow](../../classes/subclasses/way-of-shadow.md)

## Notes

- Contrary to the remaining Way of Shadow actions which emulate a spell, this action lacks a `HasVerbalComponent` flag and can be used while [Silenced](../../conditions/silenced.md).

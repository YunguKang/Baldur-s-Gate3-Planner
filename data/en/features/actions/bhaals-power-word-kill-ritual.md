---
id: bhaals-power-word-kill-ritual
title_en: Bhaal's Power Word Kill Ritual
section: features/actions
source_url: https://bg3.wiki/wiki/Bhaal's_Power_Word_Kill_Ritual
source_revision: 416435
source_lastmod: '2026-11-28T13:24:51Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Class actions
- Actions
uids:
- Shout_LOW_BhaalCultist_PowerWordKill_Ritual_Start
- Shout_LOW_BhaalCultist_PowerWordKill_Ritual_Start_Hardcore
- Shout_LOW_BhaalCultist_PowerWordKill_Ritual_Start_EasyMode
properties:
  Cost: Action
---

# Bhaal's Power Word Kill Ritual

> See also: [Power Word Kill](../../spells/level-9/power-word-kill.md)

**Bhaal's Power Word Kill Ritual** is a unique spell cast by [Farslayer of Bhaal Ghislev](https://bg3.wiki/wiki/Farslayer_of_Bhaal_Ghislev) which casts [Power Word Kill](../../spells/level-9/power-word-kill.md) on a target after completing a multi-turn ritual. Upon completion, the target of the ritual dies instantly if below 101 [hit points](../../core-rules/hit-points.md).

## Description

Begin a ritual that will end in you casting [Power Word Kill](../../spells/level-9/power-word-kill.md) upon the next eligible target you see.

## Properties

- **Cost**: [Action](../../core-rules/resources.md)

## Technical details

UIDs

`Shout_LOW_BhaalCultist_PowerWordKill_Ritual_Start`

Version used in Balanced with a 6 turn ritual time

`Shout_LOW_BhaalCultist_PowerWordKill_Ritual_Start_Hardcore`

Version used in Tactician and above with a 5 turn ritual time

`Shout_LOW_BhaalCultist_PowerWordKill_Ritual_Start_EasyMode`

Version used in Explorer with a 7 turn ritual time

Spell flags

[HasSomaticComponent](https://bg3.wiki/wiki/HasSomaticComponent_(spell_flag)), [HasVerbalComponent](https://bg3.wiki/wiki/HasVerbalComponent_(spell_flag))

## Condition: Ritual Chant: Bhaal's Power Word Kill

**[Ritual Chant: Bhaal's Power Word Kill](https://bg3.wiki/wiki/Ritual_Chant:_Bhaal's_Power_Word_Kill)**

Duration: 5 turns

- As part of the challenge to enter the temple, the [Farslayer](https://bg3.wiki/wiki/Ghislev) has begun chanting. It can cast Bhaal's Power Word Kill once its profane ritual ends. Exiting the Farslayer's chanting range of 55 m (183 ft) makes its enemies invulnerable to the effect. Slaying the Farslayer stops the ritual and wins the conflict.

## How to learn

Used by creatures: [Ghislev](https://bg3.wiki/wiki/Ghislev)

## Notes

- The duration of the ritual depends on the difficulty:
  - On Explorer, it will be complete after 7 rounds.
  - On Balanced, it will be complete after 6 rounds.
  - On Tactician and above, it will be complete after 5 rounds.
- While this spell is not [concentration](../../core-rules/concentration.md), the ritual can be interrupted in a number of ways similar to concentration spells. For example, [Silencing](../../conditions/silenced.md), [Stunning](../../conditions/stunned.md), or knocking Ghislev [Prone](../../conditions/prone.md) will all cancel the ritual. More generally, inflicting any condition from the following groups will also interrupt the ritual:
  - [Incapacitated (status group)](../../conditions/technical/incapacitated-status-group.md)
  - [Unconscious (status group)](../../conditions/technical/unconscious-status-group.md)
  - [Frightened (status group)](../../conditions/technical/frightened-status-group.md)
  - [Fleeing (status group)](../../conditions/technical/fleeing-status-group.md)
  - [Petrified (status group)](../../conditions/technical/petrified-status-group.md)
  - [Stunned (status group)](../../conditions/technical/stunned-status-group.md)
  - [Prone (status group)](../../conditions/technical/prone-status-group.md)
- While performing the ritual, Ghislev is unable to perform any other action.

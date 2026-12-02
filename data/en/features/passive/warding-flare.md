---
id: warding-flare
title_en: Warding Flare
section: features/passive
source_url: https://bg3.wiki/wiki/Warding_Flare
source_revision: 441914
source_lastmod: '2026-11-28T13:26:50Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Reactions defined in other pages
- Passives that gain benefits at higher levels
- Bugs
- Class features
- Passive features
uids:
- WardingFlare
- Interrupt_WardingFlare
---

# Warding Flare

**Warding Flare** is a [Light Domain](../../classes/subclasses/light-domain.md) Cleric passive feature/reaction that allows the [cleric](../../classes/cleric.md) to briefly flash an enemy, potentially causing the attack to miss.

## Description

Shield yourself with divine light. Use your [Reaction](../../core-rules/resources.md) to impose [Disadvantage](../../core-rules/advantage.md) on an attacker, possibly causing their attack to miss.

An attacker that can't be Blinded is immune to this effect.

## At higher levels

At level 6 Light Domain Clerics get [Improved Warding Flare](improved-warding-flare.md) which enables them to use **Warding Flare** on allies

## Technical details

UID

`WardingFlare`

## Reaction: Warding Flare

Warding Flare (Reaction)

Impose [Disadvantage](../../core-rules/advantage.md) on an attacker, possibly causing their attack to miss.

Has no effect on creatures that can't be [Blinded](../../conditions/blinded.md).

- Targets: An attacker
- Ask
- UID `Interrupt_WardingFlare`

## How to learn

Classes:

- Class level 1: [Light Domain](../../classes/subclasses/light-domain.md)

Used by creatures:

- [Lora Bergauz](https://bg3.wiki/wiki/Lora_Bergauz), [Zenith Feur'sel](../../creatures/zenith-feursel.md)

## Bugs

- Although this reaction states it "Has no effect on creatures that can't be Blinded", no such restriction exists in the code.
- If the attacker rolls two 20s in a roll, the resulting attack will still be a critical hit even if the player character is [immune to critical hits](../../core-rules/critical-hit.md).

---
id: soul-branding
title_en: Soul Branding
section: features/actions
source_url: https://bg3.wiki/wiki/Soul_Branding
source_revision: 449329
source_lastmod: '2026-11-28T13:24:51Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Class actions
- Bonus actions
- Bugs
- Unique actions
uids:
- Target_GOB_DrowCommander_Buff
properties:
  Cost: Bonus Action
  Details:
  - 'Range: 12 m (40 ft)'
  - 'Targets: 1 ally wielding a weapon'
---

# Soul Branding

**Soul Branding** is a bonus action exclusive to [Minthara](https://bg3.wiki/wiki/Minthara). It grants an ally additional [movement speed](https://bg3.wiki/wiki/Movement_speed) and ignites their weapon, causing its next hit to deal bonus [Fire](https://bg3.wiki/wiki/Fire) damage.

## Description

Bestow the Absolute's flames on a creature. Its movement speed increases by 5 m (17 ft) and its next attack deals an additional 2d4 + 1 [Fire](https://bg3.wiki/wiki/Fire) damage.

This condition ends upon landing a successful attack.

## Properties

- **Cost**: [Bonus Action](https://bg3.wiki/wiki/Resources#Bonus_Action)
- **Details**
  - Range: 12 m (40 ft)
  - Targets: 1 ally wielding a weapon

## Technical details

UID

`Target_GOB_DrowCommander_Buff`

Spell flags

[HasVerbalComponent](https://bg3.wiki/wiki/HasVerbalComponent_(spell_flag))

## Condition: Soul Branding

**[Soul Branding](https://bg3.wiki/wiki/Soul_Branding_(condition))**

Duration: 3 turns

- Creature's movement speed is increased by 1.5 m (5 ft), and its next weapon attack deals an additional 2d4 + 1 [Fire](https://bg3.wiki/wiki/Fire) damage. This condition ends upon landing a successful weapon attack.

## How to learn

Used by creatures: [Minthara](https://bg3.wiki/wiki/Minthara)

## Notes

- The in-game tooltip does not specify that this buff can only be given to an ally who is wielding weapons.
- The target's equipped weapon receives the same visual effect as if it were [dipped](https://bg3.wiki/wiki/Dip) in a [Fire](https://bg3.wiki/wiki/Fire_(surface)) surface.

## Bugs

- The in-game tooltip states the effect provides a movement speed bonus of 1.5 m (5 ft), but it is actually 5 m (17 ft).
- When applied to a weapon with the [Thrown](https://bg3.wiki/wiki/Thrown) property, the effect is not lost on hitting an enemy with a [Throw](https://bg3.wiki/wiki/Throw) attack, and remains for the full duration. The damage is still added.
  - Similarly, the effect is not lost if an initial ranged attack misses but then hits due to [Curving Shot](https://bg3.wiki/wiki/Curving_Shot).

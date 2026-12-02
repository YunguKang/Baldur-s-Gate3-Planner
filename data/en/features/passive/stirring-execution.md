---
id: stirring-execution
title_en: Stirring Execution
section: features/passive
source_url: https://bg3.wiki/wiki/Stirring_Execution
source_revision: 433292
source_lastmod: '2026-11-28T13:23:33Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Passive item features
- Bugs
- Passive features
uids:
- MAG_WYRM_Commander_Longsword_Passive
---

# Stirring Execution

**Stirring Execution** is a passive feature which grants allies temporary hit points based on their respective [Charisma](https://bg3.wiki/wiki/Charisma) modifiers when the wielder of [Duke Ravengard's Longsword](https://bg3.wiki/wiki/Duke_Ravengard%27s_Longsword) kills an enemy.

## Description

When you kill an enemy, allies within 9 m (30 ft) gain [temporary hit points](https://bg3.wiki/wiki/Temporary_Hit_Points) equal to your*[See: Bugs]* Charisma [Modifier](https://bg3.wiki/wiki/Ability_Modifier) (minimum 1).

## Technical details

UID

`MAG_WYRM_Commander_Longsword_Passive`

Stats functor context: `OnDamage`

## Condition: Temporary Hit Points (Stirring Execution)

**[Temporary Hit Points](https://bg3.wiki/wiki/Temporary_Hit_Points_(Stirring_Execution))**

- Affected entity has gained Charisma modifier [temporary hit points](https://bg3.wiki/wiki/Temporary_Hit_Points).

## How to learn

Granted by the weapons:

- [Duke Ravengard's Longsword](https://bg3.wiki/wiki/Duke_Ravengard%27s_Longsword)

Used by creatures:

- [Ulder Ravengard](https://bg3.wiki/wiki/Ulder_Ravengard)

## Bugs

- The temporary hit points are actually based on the Charisma modifiers of the characters *receiving* them, not the character delivering the killing blow with this sword. The minimum of 1 still applies.

- The temporary hit points only have a `StackPriority` of 1, and as such are overridden by any other source of temporary hit points which have a `StackPriority` of 1 or higher, even if the new source is of a lesser value.

## Brief preview

Upon killing an enemy, allies within 9 m (30 ft) gain [temporary HP](https://bg3.wiki/wiki/Temporary_Hit_Points) based on [CHA](https://bg3.wiki/wiki/CHA).

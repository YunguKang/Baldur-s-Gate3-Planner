---
id: psionic-backlash
title_en: Psionic Backlash
section: features/illithid-powers
source_url: https://bg3.wiki/wiki/Psionic_Backlash
source_revision: 441490
source_lastmod: '2026-11-28T13:26:51Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Reactions defined in other pages
- Bugs
- Passive features
- Illithid Powers
uids:
- TAD_PsionicBacklash
- Interrupt_TAD_PsionicBacklash
---

# Psionic Backlash

**Psionic Backlash** is a passive feature/reaction and [Illithid Power](https://bg3.wiki/wiki/Illithid_Power). This feature allows a character to, when a nearby enemy casts a spell, use their [Reaction](../../core-rules/resources.md) to deal 1d4 [Psychic](../../core-rules/damage-types/psychic.md) damage for every level of that spell.

## Description

When an enemy within 9 m (30 ft) casts a spell, you can use your reaction to inflict 1d4 Psychic damage to the caster per the spell's level.

## Technical details

UID

`TAD_PsionicBacklash`

Property flags: Highlighted

## Reaction: Psionic Backlash

Psionic Backlash (Reaction)

When a nearby enemy casts a spell, you use your reaction to deal 1d4 [Psychic](../../core-rules/damage-types/psychic.md) for every level of that spell.

- Targets: Nearby enemy
- Ask
- UID `Interrupt_TAD_PsionicBacklash`

## How to learn

Used by creatures:

- [Full-illithid](../../races/full-illithid.md), [Minthara](../../creatures/minthara.md), [Orpheus](../../creatures/orpheus.md), [Pactsplitter](https://bg3.wiki/wiki/Pactsplitter), [Z'rell](../../creatures/zrell.md)

Other ways to learn:

- Unlock from the [illithid power](illithid-powers.md) skill tree with a [Mind Flayer Parasite Specimen](../../items/consumables/mind-flayer-parasite-specimen.md) after obtaining the following:
  - [Concentrated Blast](concentrated-blast.md)

## Notes

- This is particularly useful against enemies casting a [concentration](../../core-rules/concentration.md)-type spell such as some form of buff or debuff, as it does induce a Concentration check and could potentially break the spell the instant it is cast.
- In the French translation the damage is said to be 1d4 + the spell level but the actual damage dealt is correct.

## Bugs

- The internal spell that actually applies the damage, `Target_TAD_PsionicBacklash`, misses the [IsHarmful](https://bg3.wiki/wiki/IsHarmful_(spell_flag)) spell flag. This causes it, for example, not to break the [Charmed](../../conditions/charmed.md) condition.

## Brief preview

When an enemy casts a spell, can use a [reaction](../../core-rules/resources.md) to deal 1d4 [Psychic](../../core-rules/damage-types/psychic.md) per spell level.

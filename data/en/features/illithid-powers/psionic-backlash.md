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

**Psionic Backlash** is a passive feature/reaction and [Illithid Power](https://bg3.wiki/wiki/Illithid_Power). This feature allows a character to, when a nearby enemy casts a spell, use their [Reaction](https://bg3.wiki/wiki/Resources#Reaction) to deal 1d4 [Psychic](https://bg3.wiki/wiki/Psychic) damage for every level of that spell.

## Description

When an enemy within 9 m (30 ft) casts a spell, you can use your reaction to inflict 1d4 Psychic damage to the caster per the spell's level.

## Technical details

UID

`TAD_PsionicBacklash`

Property flags: Highlighted

## Reaction: Psionic Backlash

Psionic Backlash (Reaction)

When a nearby enemy casts a spell, you use your reaction to deal 1d4 [Psychic](https://bg3.wiki/wiki/Psychic) for every level of that spell.

- Targets: Nearby enemy
- Ask
- UID `Interrupt_TAD_PsionicBacklash`

## How to learn

Used by creatures:

- [Full-illithid](https://bg3.wiki/wiki/Full-illithid), [Minthara](https://bg3.wiki/wiki/Minthara), [Orpheus](https://bg3.wiki/wiki/Orpheus), [Pactsplitter](https://bg3.wiki/wiki/Pactsplitter), [Z'rell](https://bg3.wiki/wiki/Z%27rell)

Other ways to learn:

- Unlock from the [illithid power](https://bg3.wiki/wiki/Illithid_powers) skill tree with a [Mind Flayer Parasite Specimen](https://bg3.wiki/wiki/Mind_Flayer_Parasite_Specimen) after obtaining the following:
  - [Concentrated Blast](https://bg3.wiki/wiki/Concentrated_Blast)

## Notes

- This is particularly useful against enemies casting a [concentration](https://bg3.wiki/wiki/Concentration)-type spell such as some form of buff or debuff, as it does induce a Concentration check and could potentially break the spell the instant it is cast.
- In the French translation the damage is said to be 1d4 + the spell level but the actual damage dealt is correct.

## Bugs

- The internal spell that actually applies the damage, `Target_TAD_PsionicBacklash`, misses the [IsHarmful](https://bg3.wiki/wiki/IsHarmful_(spell_flag)) spell flag. This causes it, for example, not to break the [Charmed](https://bg3.wiki/wiki/Charmed) condition.

## Brief preview

When an enemy casts a spell, can use a [reaction](https://bg3.wiki/wiki/Reaction) to deal 1d4 [Psychic](https://bg3.wiki/wiki/Psychic) per spell level.

---
id: cull-the-weak
title_en: Cull the Weak
section: features/illithid-powers
source_url: https://bg3.wiki/wiki/Cull_the_Weak
source_revision: 432452
source_lastmod: '2026-11-28T23:33:08Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Bugs
- Passive features
- Toggleable passive features
- Illithid Powers
uids:
- TAD_CullTheWeak
properties:
  _: Toggleable
---

# Cull the Weak

> For the passive feature used by Kar'niss, see [Cull the Weak (Drider)](https://bg3.wiki/wiki/Cull_the_Weak_(Drider)).

**Cull the Weak** is a toggleable passive feature and [Illithid Power](https://bg3.wiki/wiki/Illithid_Power). When a character with this passive active brings a creature down to fewer [Hit Points](https://bg3.wiki/wiki/Hit_Points) than the character's number of evolved Illithid Powers, the creature dies and all nearby creatures take 1~4 [Psychic](https://bg3.wiki/wiki/Psychic) damage.

## Description

When you bring a creature down to fewer hit points than your number of evolved illithid powers, it dies and all nearby creatures take 1~4 [Psychic](https://bg3.wiki/wiki/Psychic) damage.

## Properties

- **Details**

- Toggleable

## Technical details

UID

`TAD_CullTheWeak`

Property flags: Highlighted, IsToggled, ToggledDefaultOn

Stats functor context: `OnDamage`

## How to learn

Used by creatures:

- [Full-illithid](https://bg3.wiki/wiki/Full-illithid), [Orpheus](https://bg3.wiki/wiki/Orpheus)

Other ways to learn:

- Unlock from the [Illithid Power](https://bg3.wiki/wiki/Illithid_Power) skill tree with a [Mind Flayer Parasite Specimen](https://bg3.wiki/wiki/Mind_Flayer_Parasite_Specimen) after obtaining the following:
  - [Concentrated Blast](https://bg3.wiki/wiki/Concentrated_Blast)

## Notes

- Although the description says "all nearby creatures", the damage actually only applies to enemies.
- As this inevitably kills the creature that triggers it, this passive and [Non-Lethal Attacks](https://bg3.wiki/wiki/Non-Lethal_Attacks) are mutually exclusive. Enabling either one will disable the other automatically.
- This can be triggered multiple times on a single creature in rapid succession, if the effect that brings it below the hit point threshold has multiple distinct sources of damage (e.g. if the creature is hit by more than one dart from a single casting of [Magic Missile](https://bg3.wiki/wiki/Magic_Missile)).
- On kill effects like [Elixir of Bloodlust](https://bg3.wiki/wiki/Elixir_of_Bloodlust) and [The Deathstalker Mantle](https://bg3.wiki/wiki/The_Deathstalker_Mantle) will not trigger if killed by this power.

## Bugs

- Cull the Weak may inadvertantly "kill" a creature that was both damaged and [Banished](https://bg3.wiki/wiki/Banished) by [Banishing Smite](https://bg3.wiki/wiki/Banishing_Smite), causing the creature to return from banishment with 0 hit points and remain unkillable.
- Cull the Weak triggers for each dead enemy creature within range of an ability that lacks restrictions preventing it from targeting dead creatures, such as [Acid Breath](https://bg3.wiki/wiki/Acid_Breath) and [Frenzied Charge](https://bg3.wiki/wiki/Frenzied_Charge).

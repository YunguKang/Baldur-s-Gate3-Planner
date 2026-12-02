---
id: lesser-infernal-touch
title_en: Lesser Infernal Touch
section: features/passive
source_url: https://bg3.wiki/wiki/Lesser_Infernal_Touch
source_revision: 433641
source_lastmod: '2026-11-28T13:25:52Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Damage Rider As Source
- Passive item features
- Bugs
- Passive features
uids:
- MAG_Lesser_Infernal_Metal_Gloves_FireDamage_Passive
---

# Lesser Infernal Touch

> See also: [Infernal Touch](https://bg3.wiki/wiki/Infernal_Touch)

**Lesser Infernal Touch** is a passive feature that deals extra fire damage if armed or extra necrotic damage if unarmed.

## Description

Your weapon attacks deal an additional 1d4 [Fire](https://bg3.wiki/wiki/Fire) damage. Your unarmed attacks deal an additional 1d4 [Necrotic](https://bg3.wiki/wiki/Necrotic) damage, and can possibly inflict [Bleeding](https://bg3.wiki/wiki/Bleeding).

## Technical details

UID

`MAG_Lesser_Infernal_Metal_Gloves_FireDamage_Passive`

Stats functor context: `OnDamage`

## Condition: Bleeding

**[Bleeding](https://bg3.wiki/wiki/Bleeding)**

Duration: 2 turns

[CON](https://bg3.wiki/wiki/Constitution) [Save](https://bg3.wiki/wiki/Saving_throws) ([DC](https://bg3.wiki/wiki/DC) 13)

- Takes 2 [Slashing](https://bg3.wiki/wiki/Slashing)[DRS](https://bg3.wiki/wiki/Damage_rider_as_source) damage at the start of each turn and has [Disadvantage](https://bg3.wiki/wiki/Disadvantage) on [Constitution](https://bg3.wiki/wiki/Constitution) [Saving Throws](https://bg3.wiki/wiki/Saving_Throw).
- Removed by healing.

## How to learn

Granted by the equipment:

- [Flawed Helldusk Gloves](https://bg3.wiki/wiki/Flawed_Helldusk_Gloves)

## Bugs

- On Thrown weapon attacks, Lesser Infernal Touch applies both the extra Fire damage meant for weapon attacks and the [Bleeding](https://bg3.wiki/wiki/Bleeding) condition meant for unarmed attacks.
- The target's [DC](https://bg3.wiki/wiki/Dice_rolls#Save_DCs) 13 [Constitution](https://bg3.wiki/wiki/Constitution) [Saving Throw](https://bg3.wiki/wiki/Saving_Throw) to resist the Bleeding condition from Lesser Infernal Touch does not appear in the combat log.

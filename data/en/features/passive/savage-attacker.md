---
id: savage-attacker
title_en: Savage Attacker
section: features/passive
source_url: https://bg3.wiki/wiki/Savage_Attacker
source_revision: 438901
source_lastmod: '2026-11-28T13:22:21Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Passive features
uids:
- SavageAttacker
---

# Savage Attacker

> Not to be confused with [Savage Attacks](https://bg3.wiki/wiki/Savage_Attacks)

**Savage Attacker** is a [passive feature](https://bg3.wiki/wiki/Passive_feature) granted by the [feat](https://bg3.wiki/wiki/Feat) of the same name. It grants a higher level of melee weapon damage than usual.

## Description

When making melee weapon attacks, you roll your damage dice twice and use the highest result.

## Technical details

UID

`SavageAttacker`

Property flags: Highlighted

## How to learn

Granted by the feats: [Savage Attacker (feat)](https://bg3.wiki/wiki/Savage_Attacker_(feat))

Used by creatures:

- [Bao'ek'nuk](https://bg3.wiki/wiki/Bao%27ek%27nuk), [Bugbear (creature)](https://bg3.wiki/wiki/Bugbear_(creature)), [Chop](https://bg3.wiki/wiki/Chop), [Fyodor](https://bg3.wiki/wiki/Fyodor), [Gilded Minotaur](https://bg3.wiki/wiki/Gilded_Minotaur), [Grukkoh](https://bg3.wiki/wiki/Grukkoh), [Hairy Henry](https://bg3.wiki/wiki/Hairy_Henry), [Holli Dylford](https://bg3.wiki/wiki/Holli_Dylford), [Lady Ague](https://bg3.wiki/wiki/Lady_Ague), [Lady Flux](https://bg3.wiki/wiki/Lady_Flux), [Lady Quinsy](https://bg3.wiki/wiki/Lady_Quinsy), [Minotaur](https://bg3.wiki/wiki/Minotaur), [Scrawny Bugbear](https://bg3.wiki/wiki/Scrawny_Bugbear), [Severn](https://bg3.wiki/wiki/Severn), [Stimk](https://bg3.wiki/wiki/Stimk), [Teghun](https://bg3.wiki/wiki/Teghun)

## Notes

- When used in combination with [Great Weapon Fighting](https://bg3.wiki/wiki/Great_Weapon_Fighting), Great Weapon Fighting is applied before selecting the highest damage roll with this feat: Great Weapon Fighting will do a first roll and reroll if it is a 1 or 2, while Savage Attacker will then roll one more time for each roll and use the highest result.
- When making a melee [attack roll](https://bg3.wiki/wiki/Attack_roll), this Passive Feature is known to affect damage riders (see [Damage Mechanics](https://bg3.wiki/wiki/Damage_Mechanics)) such as [Divine Smite](https://bg3.wiki/wiki/Divine_Smite). Specifically, damage rolls for these damage riders are rolled twice for the higher result. Unknown if this mechanic interaction is bugged or intended.
- As of patch 7 this feat does now apply to [Sneak Attacks](https://bg3.wiki/wiki/Sneak_Attack), [Blade Flourishes](https://bg3.wiki/wiki/Blade_Flourish), and [Manoeuvres](https://bg3.wiki/wiki/Manoeuvres).
- Each damage die is rolled twice independently, even for weapons that deal 2d6 damage.
  - For example if a 2d6 weapon rolls 1 and 5 rerolled respectively into 3 and 4, the total damage would be 3 + 5 = 8 and not 7.
- This feat essentially means you have [Advantage](https://bg3.wiki/wiki/Advantage) on your damage rolls. The average bonus to your damage becomes, depending on what dice the weapon uses (for the math, see [the math section on the advantage page](https://bg3.wiki/wiki/Advantage#Application:_Savage_Attacker)):
  - Weapon deals 1d4 damage: average bonus damage is 0.625 (+25.0%)
  - Weapon deals 1d6 damage: average bonus damage is 0.972 (+27.8%)
  - Weapon deals 1d8 damage: average bonus damage is 1.313 (+29.2%)
  - Weapon deals 1d10 damage: average bonus damage is 1.650 (+30.0%)
  - Weapon deals 1d12 damage: average bonus damage is 1.986 (+30.6%)
  - Weapon deals 2d6 damage: average bonus damage is 1.944 (+27.8%)
  - For example, the [Halberd of Vigilance](https://bg3.wiki/wiki/Halberd_of_Vigilance) (1d10 slashing damage and 1d4 force damage) which was [dipped in fire](https://bg3.wiki/wiki/Dip#Condition:_Dipped_in_Fire) (1d4 fire damage) will, on average, do 1.65 + 0.625 + 0.625 = 2.9 (+27.6%) more damage with Savage Attacker.
- When throwing weapons with the [Thrown](https://bg3.wiki/wiki/Thrown) property, Savage Attacker will apply to the roll for the base weapon damage, but not any additional damage riders such as [Ring of Flinging](https://bg3.wiki/wiki/Ring_of_Flinging).

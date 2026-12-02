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

> Not to be confused with [Savage Attacks](savage-attacks.md)

**Savage Attacker** is a [passive feature](../../core-rules/passive-feature.md) granted by the [feat](../../feats/feats.md) of the same name. It grants a higher level of melee weapon damage than usual.

## Description

When making melee weapon attacks, you roll your damage dice twice and use the highest result.

## Technical details

UID

`SavageAttacker`

Property flags: Highlighted

## How to learn

Granted by the feats: [Savage Attacker (feat)](../../feats/feats.md)

Used by creatures:

- [Bao'ek'nuk](https://bg3.wiki/wiki/Bao'ek'nuk), [Bugbear (creature)](https://bg3.wiki/wiki/Bugbear_(creature)), [Chop](https://bg3.wiki/wiki/Chop), [Fyodor](https://bg3.wiki/wiki/Fyodor), [Gilded Minotaur](../../creatures/gilded-minotaur.md), [Grukkoh](https://bg3.wiki/wiki/Grukkoh), [Hairy Henry](https://bg3.wiki/wiki/Hairy_Henry), [Holli Dylford](https://bg3.wiki/wiki/Holli_Dylford), [Lady Ague](https://bg3.wiki/wiki/Lady_Ague), [Lady Flux](../../creatures/lady-flux.md), [Lady Quinsy](https://bg3.wiki/wiki/Lady_Quinsy), [Minotaur](../../creatures/minotaur.md), [Scrawny Bugbear](https://bg3.wiki/wiki/Scrawny_Bugbear), [Severn](https://bg3.wiki/wiki/Severn), [Stimk](https://bg3.wiki/wiki/Stimk), [Teghun](https://bg3.wiki/wiki/Teghun)

## Notes

- When used in combination with [Great Weapon Fighting](great-weapon-fighting.md), Great Weapon Fighting is applied before selecting the highest damage roll with this feat: Great Weapon Fighting will do a first roll and reroll if it is a 1 or 2, while Savage Attacker will then roll one more time for each roll and use the highest result.
- When making a melee [attack roll](../../core-rules/attacks.md), this Passive Feature is known to affect damage riders (see [Damage Mechanics](https://bg3.wiki/wiki/Damage_Mechanics)) such as [Divine Smite](../actions/divine-smite.md). Specifically, damage rolls for these damage riders are rolled twice for the higher result. Unknown if this mechanic interaction is bugged or intended.
- As of patch 7 this feat does now apply to [Sneak Attacks](../../disambiguation/sneak-attack-disambiguation.md), [Blade Flourishes](../actions/blade-flourish.md), and [Manoeuvres](../other/manoeuvres.md).
- Each damage die is rolled twice independently, even for weapons that deal 2d6 damage.
  - For example if a 2d6 weapon rolls 1 and 5 rerolled respectively into 3 and 4, the total damage would be 3 + 5 = 8 and not 7.
- This feat essentially means you have [Advantage](../../core-rules/advantage.md) on your damage rolls. The average bonus to your damage becomes, depending on what dice the weapon uses (for the math, see [the math section on the advantage page](../../core-rules/advantage.md)):
  - Weapon deals 1d4 damage: average bonus damage is 0.625 (+25.0%)
  - Weapon deals 1d6 damage: average bonus damage is 0.972 (+27.8%)
  - Weapon deals 1d8 damage: average bonus damage is 1.313 (+29.2%)
  - Weapon deals 1d10 damage: average bonus damage is 1.650 (+30.0%)
  - Weapon deals 1d12 damage: average bonus damage is 1.986 (+30.6%)
  - Weapon deals 2d6 damage: average bonus damage is 1.944 (+27.8%)
  - For example, the [Halberd of Vigilance](../../equipment/weapons/halberd-of-vigilance.md) (1d10 slashing damage and 1d4 force damage) which was [dipped in fire](../actions/dip.md) (1d4 fire damage) will, on average, do 1.65 + 0.625 + 0.625 = 2.9 (+27.6%) more damage with Savage Attacker.
- When throwing weapons with the [Thrown](../../equipment/weapon-properties/thrown.md) property, Savage Attacker will apply to the roll for the base weapon damage, but not any additional damage riders such as [Ring of Flinging](../../equipment/rings/ring-of-flinging.md).

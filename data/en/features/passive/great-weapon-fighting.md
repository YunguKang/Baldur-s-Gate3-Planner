---
id: great-weapon-fighting
title_en: Great Weapon Fighting
section: features/passive
source_url: https://bg3.wiki/wiki/Great_Weapon_Fighting
source_revision: 432608
source_lastmod: '2026-11-28T13:22:46Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Bugs
- Class features
- Passive features
- Fighting styles
uids:
- FightingStyle_GreatWeaponFighting
---

# Great Weapon Fighting

**Great Weapon Fighting** is a [Fighting Style](../other/fighting-style.md) passive feature.

## Description

When you roll a 1 or 2 on a damage die for an attack with a [Two-Handed](../../equipment/weapon-properties/two-handed.md) melee weapon, that die is rerolled once.

## Technical details

UID

`FightingStyle_GreatWeaponFighting`

Property flags: Highlighted

## How to learn

Classes:

- Class level 1: [Fighter](../../classes/fighter.md)
- Class level 2: [Paladin](../../classes/paladin.md)

Used by creatures:

- [Arden](../../creatures/arden.md), [Arensen](../../creatures/arensen.md), [Azari](../../creatures/azari.md), [Baretha](../../creatures/baretha.md), [Bella (Bloomridge Park)](../../creatures/bella-bloomridge-park.md), [Bennel](../../creatures/bennel.md), [Beorn Wunterbrood](../../creatures/beorn-wunterbrood.md), [Bradi'ith](../../creatures/bradiith.md), [Brandella](../../creatures/brandella.md), [Brelal'reth](../../creatures/brelalreth.md), [Brinn](../../creatures/brinn.md), [Broadhorn](../../creatures/broadhorn.md), [Ch'guth](../../creatures/chguth.md), [Corlos](../../creatures/corlos.md), [Crosse](../../creatures/crosse.md), [Dead Whitburn Servant](../../creatures/dead-whitburn-servant.md), [Dor'il](../../creatures/doril.md), [Dresten](../../creatures/dresten.md), [Duddamoor](../../creatures/duddamoor.md), [Ebber](../../creatures/ebber.md), [Elda (Flaming Fist)](../../creatures/elda-flaming-fist.md), [Elthira Gossen](../../creatures/elthira-gossen.md), [Ernestus](../../creatures/ernestus.md), [Falcäo](../../creatures/falcao.md), [Falla](../../creatures/falla.md), [Fernhollow](../../creatures/fernhollow.md), [Fist Attacker](../../creatures/fist-attacker.md), [Fry](../../creatures/fry.md), [Goodge](../../creatures/goodge.md), [Granitdatter](../../creatures/granitdatter.md), [Gyordi](../../creatures/gyordi.md), [Halfar](../../creatures/halfar.md), [Hextra](../../creatures/hextra.md), [Iogar](../../creatures/iogar.md), [Ith'dul](../../creatures/ithdul.md), [Jerbold](../../creatures/jerbold.md), [Jimi Borleas](../../creatures/jimi-borleas.md), [Karoline](../../creatures/karoline.md), [Kepso](../../creatures/kepso.md), [Khunaruth](../../creatures/khunaruth.md), [Klaas](../../creatures/klaas.md), [Klen](../../creatures/klen.md), [Krizt](../../creatures/krizt.md), [Kuthbert](../../creatures/kuthbert.md), [Lae'zel](../../creatures/laezel.md), [Lewis Morell](../../creatures/lewis-morell.md), [Leythim](../../creatures/leythim.md), [Liara Portyr](../../creatures/liara-portyr.md), [Lochan](../../creatures/lochan.md), [Ma'aryk](../../creatures/maaryk.md), [Ma'athal](../../creatures/maathal.md), [Malik (zealot)](../../creatures/malik-zealot.md), [Matthew](../../creatures/matthew.md), [Miller](../../creatures/miller.md), [Munish](../../creatures/munish.md), [Nadi](../../creatures/nadi.md), [Nateen](../../creatures/nateen.md), [Nephel](../../creatures/nephel.md), [Nestor](../../creatures/nestor.md), [Ni'ima](../../creatures/niima.md), [Niram](../../creatures/niram.md), [Oathbreaker Knight](../../creatures/oathbreaker-knight.md), [Oriona](../../creatures/oriona.md), [Pantella](../../creatures/pantella.md), [Patrick](../../creatures/patrick.md), [Preyn](../../creatures/preyn.md), [Qen](../../creatures/qen.md), [Qirahe](../../creatures/qirahe.md), [Quickstitch](../../creatures/quickstitch.md), [Renan](../../creatures/renan.md), [Rylveth](../../creatures/rylveth.md), [Samwell Staxford](../../creatures/samwell-staxford.md), [Saunder](../../creatures/saunder.md), [Serrik](../../creatures/serrik.md), [Shargil](../../creatures/shargil.md), [Silena](../../creatures/silena.md), [Soreni](../../creatures/soreni.md), [Starrlet](../../creatures/starrlet.md), [Taraji](../../creatures/taraji.md), [Teth'ka](../../creatures/tethka.md), [Thauniel Rusk](../../creatures/thauniel-rusk.md), [Togarr](../../creatures/togarr.md), [Ulder Ravengard](../../creatures/ulder-ravengard.md), [Virry](../../creatures/virry.md), [Vu'un](../../creatures/vuun.md), [Watcher Guardian](../../creatures/watcher-guardian.md), [Xon'ar'as](../../creatures/xonaras.md), [Yeva](../../creatures/yeva.md), [Yr'rk](../../creatures/yrrk.md), [Zira](../../creatures/zira.md)

## Notes

- This also applies to [Versatile](../../equipment/weapon-properties/versatile.md) weapons when off-hand is empty.
- Unlike in 5th Edition rules, added damage dice from sources like [Superiority Die](../other/superiority-die.md), [Divine Smite](../actions/divine-smite.md), and a [Fire](../../core-rules/surfaces/fire-surface.md) or [Simple Toxin](../../core-rules/surfaces/simple-toxin-surface.md)-dipped weapon may also be rerolled.
- This feature increases the average of a dice with x sides by 1−2x, e.g. by 0.5 for a d4, by 0.666... for a d6, and so on.
- When used in combination with [Savage Attacker](savage-attacker.md) (Or [Brace (Melee)](../actions/brace-melee.md)), Great Weapon Fighting is applied before selecting the highest damage roll. So on the first roll any 1 or 2 is rerolled, then each dice is rolled one more time and uses the highest result. If used with both Brace and Savage Attacker, the dice are rolled one more time at the end and the highest result is chosen.
  - The tooltip is showing 3-4 rolls but it appears to be a bug as of patch 6.

## Bugs

- While a two-handed melee weapon is equipped and the melee weapon slot is active, this passive also triggers damage rerolls on all [Throw](../actions/throw.md) attacks using weapons with the [Thrown](../../equipment/weapon-properties/thrown.md) property that are not equipped (i.e., in the character's inventory, in a container, or on the ground).

## Brief preview

When rolling [two-handed](../../equipment/weapon-properties/two-handed.md) melee damage, any die rolling 1 or 2 is rerolled once.

## Math

### Average bonus damage of Great Weapon Fighting alone

| Damage dice | Average bonus damage | Average damage roll |
|---|---|---|
| 1d4 | 0.50 | 3 |
| 1d6 | 0.67 | 4.17 |
| 1d8 | 0.75 | 5.25 |
| 1d10 | 0.8 | 6.30 |
| 1d12 | 0.83 | 7.33 |
| 2d6 | 1.33 | 8.33 |

If we compare to the 2 bonus damage of [Duelling](duelling.md) fighting style, at least a few damage dice need to be rolled for this feat to be equivalent or better. For example using the [Halberd of Vigilance](../../equipment/weapons/halberd-of-vigilance.md) dipped in fire, this feat would on average add 2 x 0.5 + 0.8 = 1.8 bonus damage. If it is a critical hit it would add 3.6 bonus damage on average.

### Average bonus damage of Great Weapon Fighting with Savage Attacker (or Brace)

| Damage dice | Average bonus damage | Average damage roll | Average bonus damage added by Great Weapon Fighting | Average bonus damage added by Savage Attacker |
|---|---|---|---|---|
| 1d4 | 0.88 | 3.38 | 0.25 | 0.38 |
| 1d6 | 1.27 | 4.77 | 0.30 | 0.60 |
| 1d8 | 1.63 | 6.13 | 0.31 | 0.88 |
| 1d10 | 1.97 | 7.47 | 0.32 | 1.17 |
| 1d12 | 2.31 | 8.81 | 0.32 | 1.48 |
| 2d6 | 2.54 | 9.54 | 0.59 | 1.20 |

Comparing with the 2 bonus damage of the Duelling fighting style, at least 6 damage dice need to be rolled to be equivalent or better.

This fighting style is less efficient when used in combination with [Savage Attacker](savage-attacker.md) (Or [Brace (Melee)](../actions/brace-melee.md)) but it can still be worth taking if:

- Many damage dice are rolled, which can be achieved with e.g., [Divine Strike](../actions/divine-strike.md) or when building characters based on [critical hits](../../core-rules/critical-hit.md).
- Someone wants to take a feat other than Savage Attacker, whose efficiency is slightly reduced by using Great Weapon Fighting instead (0.25 to 0.5 less bonus average damage, or 50% to 25% less bonus average damage for a d4 to d12 die)
- There are no better fighting styles to pick anyway.

### Average bonus damage of Great Weapon Fighting with Savage Attacker and Brace

The average bonus damage is even lower when used with Brace and Savage Attacker: ~0.16 damage/die. However, Brace can only be used once per short rest so it could still be worth taking.

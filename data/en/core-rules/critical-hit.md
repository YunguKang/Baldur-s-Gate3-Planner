---
id: critical-hit
title_en: Critical hit
section: core-rules
source_url: https://bg3.wiki/wiki/Critical_hit
source_revision: 448036
source_lastmod: '2026-11-27T22:22:27Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Gameplay mechanics
---

# Critical hit

> For the achievement, see [Critical Hit](../unsorted/achievements.md).

**Critical hits** occur when an attacker [rolls a natural 20](dice-rolls.md) on their [attack roll](attacks.md). Critical hits automatically land regardless of the target's [armour class](armour-class.md), and the attacker also rolls twice the normal number of dice to determine damage dealt.

While initially a stochastic game mechanic, a number of features, abilities, and items allow one to manipulate the odds of scoring a critical hit. Combined with effects that make critical hits themselves stronger, building around critical hits can be a valid strategic option.

## Mechanics

Any ability which uses an attack roll, including spell attacks, is capable of landing a critical hit. Any dice that are rolled for damage, including additional dice such as those from [smites](../features/actions/divine-smite.md) or [combat manoeuvres](../classes/subclasses/battle-master.md), are rolled twice. Abilities with multiple attack rolls like [Slashing Flourish](../features/actions/slashing-flourish-ranged.md) or [Scorching Ray](../spells/level-2/scorching-ray.md) can have multiple critical hits, with each attack rolling independently of the other.

Flat modifiers and bonuses to damage – including one's relevant [ability score modifier](abilities.md) and [proficiency bonus](proficiency.md) – are not doubled. Attacks that deal a flat amount of damage rather than a die roll, such as [Familiars](../spells/level-1/find-familiar.md), can roll critical hits but do not deal extra damage on doing so.

## Reducing critical threshold

Some feats, passive features, and items reduce the critical hit threshold by 1, allowing the attacker to land critical hits by rolling either 19 or 20 on attack rolls. Multiple sources of this effect stack, allowing the critical hit threshold to go lower than 19.

### Equipment

#### Weapons

- [Bloodthirst](../equipment/weapons/bloodthirst.md) → [Improved Critical](../features/passive/improved-critical.md)
- [Duellist's Prerogative](../equipment/weapons/duellists-prerogative.md) → [Elegant Duellist](../features/passive/elegant-duellist.md) *(while off-hand is empty)*
- [Knife of the Undermountain King](../equipment/weapons/knife-of-the-undermountain-king.md) → [Organ Rearranger](../features/passive/organ-rearranger.md)
- [The Dead Shot](../equipment/weapons/the-dead-shot.md) → [Improved Critical](../features/passive/improved-critical.md)[1]
- [Unseen Menace](../equipment/weapons/unseen-menace.md) *(while the weapon is [invisible](../conditions/invisible-weapon-condition.md))*

#### Cloaks

- [Shade-Slayer Cloak](../equipment/cloaks/shade-slayer-cloak.md) → [Stealthy Critical](../features/passive/stealthy-critical.md) *(while [Hiding](../features/actions/hide.md))*

#### Armour and headgear

- [Covert Cowl](../equipment/headwear/covert-cowl.md) → [Covert Critical](../features/passive/covert-critical.md) *(while [Obscured](obscurity.md))*
- [Dark Justiciar Helmet](../equipment/headwear/dark-justiciar-helmet.md) → [Covert Critical](../features/passive/covert-critical.md) *(while [Obscured](obscurity.md))*
- [Sarevok's Horned Helmet](../equipment/headwear/sarevoks-horned-helmet.md) → [Deathbringer's Sight](../features/passive/deathbringers-sight.md)

### Conditions

- [A Most Bloody Inheritance](../conditions/a-most-bloody-inheritance.md) - Critical threshold reduced by 2, available only to the [The Dark Urge](../creatures/the-dark-urge-origin.md) origin.

### Consumables

- [Elixir of Viciousness](../items/consumables/elixir-of-viciousness.md) - Reduces the number needed to roll a [Critical Hit](critical-hit.md) by 1.

### Class features

- [Improved Critical Hit](../features/passive/improved-critical-hit.md) - Level 3 passive for the [Champion](../classes/subclasses/champion.md) [Fighter](../classes/fighter.md) subclass.
- [Hexblade's Curse](../conditions/hexblades-curse-condition.md) - Reduces critical threshold by 1; this can be applied through two [Hexblade](../classes/subclasses/the-hexblade.md) level 1 features:
  - [Hexblade's Curse](../features/actions/hexblades-curse.md) - Directly apply [Hexblade's Curse](../conditions/hexblades-curse-condition.md) for 10 turns with a [Bonus Action](resources.md) (Recharge: [Short rest](resting.md))
  - [Bind Hexed Weapon](../features/actions/bind-hexed-weapon.md) - 20% chance to apply [Hexblade's Curse](../conditions/hexblades-curse-condition.md) for 10 turns when landing an attack with a [Hexed Weapon](../conditions/hexed-weapon.md).

### Feats

- [Spell Sniper](../features/passive/spell-sniper.md) - Spell attacks only.

### Illithid Powers

- [Fierce Perilous Stakes](../features/illithid-powers/fierce-perilous-stakes.md) - Target's critical threshold is reduced by 5, but this also makes the caster vulnerable to all damage. Multiple applications of this feature stack.

## Maximising critical hit value

### Increasing likelihood of critical hits

Any effect that triggers a re-roll of an attack die increases the likelihood of landing a critical hit. Attacking with [Advantage](advantage.md) almost doubles the likelihood of rolling a critical.[2] Features that allow for situational rerolls, like [Halfling Luck](../features/passive/halfling-luck.md), similarly increase the odds. Reducing the critical threshold increases chances of scoring a critical hit accordingly; taking into account advantage and multiple attacks, the odds of hitting at least one critical with a character in one round of combat are as follows:[3]

| Critical Hit Threshold | Chance without Advantage | Chance with Advantage | Two attacks with advantage | Three attacks with advantage |
|---|---|---|---|---|
| 20 | 5% | 9.75% | 18.55% | 26.49% |
| 19 | 10% | 19% | 34.39% | 46.86% |
| 18 | 15% | 27.75% | 47.8% | 62.29% |
| 17 | 20% | 36% | 59.04% | 73.79% |
| 16 | 25% | 43.75% | 68.36% | 82.20% |
| 15 | 30% | 51% | 75.99% | 88.24% |
| 14 | 35% | 57.75% | 82.15% | 92.46% |

### Additional effects on critical hit

On the other side of things, some effects add an additional value to critical hits when they occur.

#### Passives

- [Brutal Critical](../features/passive/brutal-critical.md) and [Savage Attacks](../features/passive/savage-attacks.md) add an extra damage die to the damage of the attack, i.e. an attack dealing 1d10 [Bludgeoning](damage-types/bludgeoning.md) will critically deal 2d10 + 1d10 [Bludgeoning](damage-types/bludgeoning.md). Additional damage dice, like those from battle manoeuvres, are not subject to this additive bonus, with the exception of [Divine Smite](../features/actions/divine-smite.md).
- [Great Weapon Fighting](../features/passive/great-weapon-fighting.md) rerolls damage die for two-handed melee weapons, when rolling a 1 or 2.
- [Great Weapon Master: Bonus Attack](../features/passive/great-weapon-master-bonus-attack.md) enables an attack using a bonus action, after a critical hit.
- [Mortal Reminder](../features/passive/mortal-reminder.md) possibly frightens enemies on critical hit.
- [Savage Attacker](../features/passive/savage-attacker.md) rerolls all damage die twice.

#### Actions and spells

- [Paralysing Critical](../features/passive/paralysing-critical.md) paralyzes a target on critical hit, once per long rest.

#### Equipment

- [Blightbringer](../equipment/weapons/blightbringer.md) inflicts [Slowed](../conditions/slowed.md) on critical hit.
- [Clown Hammer](../equipment/weapons/clown-hammer.md) inflicts [Hideous Laughter](../conditions/hideous-laughter.md) on both target and user on critical hit.
- [Craterflesh Gloves](../equipment/handwear/craterflesh-gloves.md) adds 1d6 [Force](damage-types/force.md) to critical hits, itself doubled as it is adding an additional damage die.
- [Dolor Amarus](../equipment/weapons/dolor-amarus.md) adds a flat damage boost of 7 to critical hits.
- [Intransigent Warhammer](../equipment/weapons/intransigent-warhammer.md) knocks creatures prone in a radius on critical hit.
- [Spellthief](../equipment/weapons/spellthief.md) restores a level 1 spell slot on critical hit.
- [Sword of Life Stealing](../equipment/weapons/sword-of-life-stealing.md) adds a flat damage boost to critical hits and adds [temporary hit points](hit-points.md).
- [Vicious Battleaxe](../equipment/weapons/vicious-battleaxe.md) adds a flat damage boost of 7 to critical hits.
- [Vicious Shortbow](../equipment/weapons/vicious-shortbow.md) adds a flat damage boost of 7 to critical hits.

### Guaranteed critical hits

There are also several ways to guarantee a critical hit.

- [Assassinate: Ambush](../features/passive/assassinate-ambush.md) against [Surprised](../conditions/surprised.md) creatures
- [Exposing Bite](../conditions/exposing-bite-condition.md), on the next attack made from within melee range
- [Killer's Sweetheart](../equipment/rings/killers-sweetheart.md) once per [Long Rest](resting.md) after killing a creature
- [Luck of the Far Realms](../features/illithid-powers/luck-of-the-far-realms.md) once per [Long Rest](resting.md)
- Melee-range attacks against [Paralysed](../conditions/paralysed.md) or [Sleeping](../conditions/sleeping.md) targets
  - [Clench of the North Wind](../features/actions/clench-of-the-north-wind.md)
  - [Hold Monster](../spells/level-5/hold-monster.md)
  - [Hold Person](../spells/level-2/hold-person.md)
- [Scarlet Saturation](../features/actions/scarlet-saturation.md) once per [Long Rest](resting.md) after consuming the +3 bonus from [Scarlet Remittance](../conditions/scarlet-remittance-plus-3.md)
- [Wild Magic: Enchant Weapons](../features/actions/wild-magic-enchant-weapons.md)

## Negating critical hits

Some equipment prevent attackers from landing critical hits when worn. In these instances, when [a natural 20 is rolled](dice-rolls.md) against the wearer, instead of automatically landing, the roll is simply treated as a 20. All [attack roll](attacks.md) modifiers are applied, and the roll is compared against the wearer's [armour class](armour-class.md) as with any other attack roll. Therefore, while wearing equipment that prevents critical hits, a high enough armour class makes it possible to *always be missed* by attack rolls, even if a natural 20 is rolled.

Guaranteed critical hits are also affected by these equipment items.[*verify*] Conditions such as [Sleeping](../conditions/sleeping.md) and [Hold Person](../conditions/hold-person-condition.md), which would normally provide a critical hit on any attack roll, will no longer do so. However, [Luck of the Far Realms](../features/illithid-powers/luck-of-the-far-realms.md) still allows for a critical hit if the attack lands.

### Equipment

#### Armour and headgear

- [Adamantine Scale Mail](../equipment/armour/adamantine-scale-mail.md)
- [Adamantine Splint Armour](../equipment/armour/adamantine-splint-armour.md)
- [Grymskull Helm](../equipment/headwear/grymskull-helm.md)
- [Helldusk Helmet](../equipment/headwear/helldusk-helmet.md)
- [Helm of Balduran](../equipment/headwear/helm-of-balduran.md)

#### Shields

- [Adamantine Shield](../equipment/shields/adamantine-shield.md)

## See also

- [Advantage](advantage.md) - For more on the calculations behind critical successes, misses, and advantage.

## Notes

- Enemy critical hits can be disabled with a [Custom Difficulty](difficulty.md) setting.
- Enemy critical hits are always disabled while on the [Nautiloid](../locations/nautiloid.md) (regardless of difficulty settings).

## Footnotes and references

1. ↑ Both [The Dead Shot](../equipment/weapons/the-dead-shot.md) and [Bloodthirst](../equipment/weapons/bloodthirst.md) grant the same passive, but are still able to stack.
2. ↑ [https://statmodeling.stat.columbia.edu/2014/07/12/dnd-5e-advantage-disadvantage-probability/](https://statmodeling.stat.columbia.edu/2014/07/12/dnd-5e-advantage-disadvantage-probability/)
3. ↑ [Guide:Book's Guide to Crits](https://bg3.wiki/wiki/Guide:Book's_Guide_to_Crits)

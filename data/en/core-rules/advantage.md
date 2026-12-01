---
id: advantage
title_en: Advantage
section: core-rules
source_url: https://bg3.wiki/wiki/Advantage
source_revision: 415831
source_lastmod: '2026-11-26T21:47:36Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Gameplay mechanics
---

# Advantage

> For a comprehensive summary of the mechanics behind all rolls and modifiers, see: [Dice Rolls](https://bg3.wiki/wiki/Dice_Rolls)

**Advantage** and **[Disadvantage](https://bg3.wiki/wiki/Disadvantage)** are terms used for two different gameplay mechanics that can greatly affect the success of dice rolls. First they are used for rolling two dice, second they are used for contesting ability checks.

## Used with two dice

A number of situations and conditions give creatures advantage or disadvantage on d20 rolls. A creature that makes a roll with advantage rolls two d20 dice separately, and uses the higher of the two results. If they have disadvantage, they choose the lower of the two.

Creatures receive no additional benefit or penalty from having multiple sources of advantage or disadvantage on a dice roll, and still only roll twice. Likewise, creatures that have *both* advantage and disadvantage on a roll only roll a single die, even if they have multiple sources of either.

For an exhaustive list of sources of advantage and disadvantage, see the following pages:

- For attack rolls: [Advantage](../lists/list-of-sources-of-advantage-and-disadvantage-on-attack-rolls.md) and [Disadvantage](../lists/list-of-sources-of-advantage-and-disadvantage-on-attack-rolls.md)
- For saving throws: [Advantage](../lists/list-of-features-and-items-that-affect-saving-throws.md) and [Disadvantage](../lists/list-of-features-and-items-that-affect-saving-throws.md)

Rolling two dice only applies to d20 rolls: [Attack Rolls](attacks.md), [Saving Throws](https://bg3.wiki/wiki/Saving_Throw), and [Ability Checks](abilities.md). They never apply to [Damage Rolls](https://bg3.wiki/wiki/Damage_Roll), though other features and effects can make a character re-roll damage dice in other ways.

### Advantage

When you roll with Advantage, you roll two dice and use the **higher** result. You either have advantage or you don't: it doesn't stack to grant more than a second die, regardless of how many sources of advantage you have.

Example: You roll two d20 for an Attack Roll, the results are 16 and 4. Your effective result is 16.

**Having advantage raises the average of your roll by 3.325 to 13.825.** (For the math, see below.)

Examples of situations that grant Advantage on attack rolls:

- Attacking an enemy that is under these conditions: [Restrained](https://bg3.wiki/wiki/Restrained), [Prone](../conditions/prone.md), [Sleeping](../conditions/sleeping.md), [Entangled](https://bg3.wiki/wiki/Entangled), [Paralysed](../conditions/paralysed.md), [Off Balance](https://bg3.wiki/wiki/Off_Balance), [Enwebbed](../conditions/enwebbed.md), [Blinded](../conditions/blinded.md).
- Attacking an enemy while being [Hidden](../features/actions/hide.md), [invisible](https://bg3.wiki/wiki/Invisible), or from [Obscurity](obscurity.md) with [Darkvision](../features/passive/darkvision.md) while the enemy lacks Darkvision (i.e. "Attacking from shadows").
- Armour, Weapons, and Spells that grant advantage when attacking enemies of a specific [Race](../races/races.md).

### Disadvantage

When you roll with [Disadvantage](https://bg3.wiki/wiki/Disadvantage), you roll two dice and use the **lower** result. As with advantage, you either have disadvantage or you don't: it doesn't stack to force you to roll more than a second die, regardless of how many sources of disadvantage you have.

Example: You roll two d20 for an Attack Roll. The results are 16 and 4. Your effective result is 4.

**On a D20, having disadvantage lowers the average of your roll by 3.325 to 7.175.** (For the math, see below.)

Examples of situations that grant [Disadvantage](https://bg3.wiki/wiki/Disadvantage) on attack rolls:

- Trying to make a [ranged attack](../features/actions/ranged-attack.md) against an enemy while you are [Threatened](../conditions/threatened.md).
- Trying to make a ranged attack against an enemy that is within 3 m (10 ft) (i.e. "Target is too close").
- Trying to make a ranged attack without Darkvision against an enemy that is [Heavily Obscured](https://bg3.wiki/wiki/Heavily_Obscured) and does have Darkvision (i.e. "Too dark").
- Various spells and abilities that grant Disadvantage.

### Advantage and Disadvantage

Having both Advantage and [Disadvantage](https://bg3.wiki/wiki/Disadvantage) means they cancel each other out, and you roll one die as if you had neither. Because neither advantage or disadvantage stack, having multiple sources of either doesn't change this: even if you have three sources of Advantage, a single source of Disadvantage will cancel it, and vice versa.

### Math

#### Chances of succeeding a specific roll

The benefits of rolling with advantage (or the detriments of rolling with disadvantage) change depending on the target number you need on the 1d20 roll to succeed. The bonus from advantage can be as large as 24-25% when needing a 9, 10, 11, 12, or 13 on the 1d20 roll, and as small as 9% if one needs to roll a 19.

| Target on 1d20 | Normal Roll | Roll With Advantage | Roll With Disadvantage | Gap between Normal and (Dis)advantage |
|---|---|---|---|---|
| 1 | 100% | 100% | 100% | 0% |
| 2 | 95% | 99.75% | 90.25% | 4.75% |
| 3 | 90% | 99% | 81% | 9% |
| 4 | 85% | 97.75% | 72.25% | 12.75% |
| 5 | 80% | 96% | 64% | 16% |
| 6 | 75% | 93.75% | 56.25% | 18.75% |
| 7 | 70% | 91% | 49% | 21% |
| 8 | 65% | 87.75% | 42.25% | 22.75% |
| 9 | 60% | 84% | 36% | 24% |
| 10 | 55% | 79.75% | 30.25% | 24.75% |
| 11 | 50% | 75% | 25% | 25% |
| 12 | 45% | 69.75% | 20.25% | 24.75% |
| 13 | 40% | 64% | 16% | 24% |
| 14 | 35% | 57.75% | 12.25% | 22.75% |
| 15 | 30% | 51% | 9% | 21% |
| 16 | 25% | 43.75% | 6.25% | 18.75% |
| 17 | 20% | 36% | 4% | 16% |
| 18 | 15% | 27.75% | 2.25% | 12.75% |
| 19 | 10% | 19% | 1% | 9% |
| 20 | 5% | 9.75% | 0.25% | 4.75% |

#### Effects on the average of dice rolls

A more general way of looking at advantage/disadvantage is calculating the effect on the average of dice rolls. On average, the bonus/penalty is +/-3.325. This makes it more broadly applicable than looking at specific rolls and makes it easier to compare to other bonuses and penalties which may apply to a roll.

For this we first need to clarify the notations used below: Dn represents an n-sided die, P(i) is the probability that a variable has value i, 𝔼 denotes the average or expected value of a roll, and ∑i=abxi denotes the sum of a series of numbers x over an index i with i going from a through b.

The formula to calculate the expected value, 𝔼[x], of a variable x is equal to the sum of every possible value of x multiplied by the chance for x to have that value. In the case of an n-sided die, Dn, this becomes:

𝔼[Dn]=∑i=1n(i⋅P(i))

For a regular dice roll the probability distribution is uniform, which means P(i)=1/n for any i, and using ∑i=1ni=12n(n+1), we get

𝔼[Dn]=∑i=1n(i⋅P(i))=1n(n(n+1)2)=n+12

For a dice roll with advantage the chance to roll the number i is equal to the chance that the first die rolls i multiplied by the chance that the second die rolls i or less, multiplied by 2 (because the 2 dice are interchangeable), minus the chance of both dice rolling i (because we counted that possibility twice by multiplying by 2). This gives

Padv(i)=2P(i)∑j=1iP(j)−P(i)2=21n⋅in−1n2=2i−1n2

Applying that to the formula of an average of a die Dn we get

𝔼[Dn with advantage]=∑i=1ni⋅2i−1n2=2n2⋅∑i=1ni2−1n2⋅∑i=1ni

Here we can use that the sum of squares is ∑i=1ni2=16n(n+1)(2n+1), which gives

𝔼[Dn with advantage]=2n2(n(n+1)(2n+1)6)−1n2(n(n+1)2)=2n3+1+13n−12−12n=2n3+12−16n

To know what bonus having advantage gives to our roll, we calculate

𝔼[Dn with advantage]−𝔼[Dn]=2n3+12−16n−n+12=16(n−1n)

When we apply this expression to a d20 we get that having advantage is equivalent to an average bonus of +3.325.

Because of symmetry, having disadvantage instead of advantage means we can simply make the permutation of {1,…,n}→{n,…,1} for the values of dice rolls and all the calculations will remain the same. Therefore the size of the bonus of advantage is equal to the size of the penalty of disadvantage.

#### Effects on critical successes and failures

When making an ability check, attack roll or saving throw, a 1 or a 20 will *always* be treated as a critical failure or success, respectively, regardless of the results after any potential modifiers are added. On a dice roll without advantage or disadvantage, this effectively means there is a 1/20 (or 5%) chance of either a critical success or failure.

Having advantage or disadvantage can drastically increase or reduce the chance of critical successes and Failures. For example, when rolling with advantage, the only way to get a Critical Failure is to roll *two* 1s at the same time. The odds of this result is 1/20⋅1/20=1/400 (or 0.25%). Conversely, rolling a Critical Success is far more likely - out of the 400 possible dice roll outcomes, 39 will result in a 20 (rolling 20 on the first die and 1, 2, 3,... 20 on the second die, plus rolling 20 on the second die and 1, 2, 3,... 20 on the first die, minus one so that the result of two 20s is not doubly-counted). The odds of this result is 39/400 (or 9.75%). The opposite is true for rolling with Disadvantage: a Critical Success has a 0.25% chance and a Critical Failure has a 9.75% chance.

Effectively, rolling with advantage means that critical failures are 20 times *less* likely and critical successes are almost *twice* as likely, and the inverse is true for disadvantage.

| Outcome | Normal Roll | Roll With Advantage | Roll With Disadvantage |
|---|---|---|---|
| Critical Failure (1) | 5% | 0.25% | 9.75% |
| Critical Success (20) | 5% | 9.75% | 0.25% |

### Similar effects

While advantage and disadvantage only apply to d20 rolls, some character features can grant a similar bonus to other rolls. The clearest example is [Savage Attacker](https://bg3.wiki/wiki/Savage_Attacker), a [feat](https://bg3.wiki/wiki/Feat) which has a character roll all melee damage dice twice, taking the highest result. This is effectively advantage on melee [damage rolls](https://bg3.wiki/wiki/Damage_rolls), though none of the advantage rules apply: the effect can stack with others that double damage dice, and there is no similar negative effect that gives you the equivalent of disadvantage on damage.

Using the result of the calculations above to see what the average bonus to our damage becomes, depending on what dice the weapon uses.

| Damage Die | Average Bonus Damage | Average Bonus % |
|---|---|---|
| 1d4 | 0.625 | +25.0% |
| 1d6 | 0.972 | +27.8% |
| 1d8 | 1.313 | +29.2% |
| 1d10 | 1.650 | +30.0% |
| 1d12 | 1.986 | +30.6% |
| 2d6 | 1.944 | +27.8% |

Note that Savage Attacker also applies to *all* additional damage dice from *any* source added to a weapon, including [Sneak Attacks](https://bg3.wiki/wiki/Sneak_Attack), [Blade Flourishes](https://bg3.wiki/wiki/Blade_Flourish) and [Manoeuvres](https://bg3.wiki/wiki/Manoeuvres) (as of [Patch 7](https://bg3.wiki/wiki/Patch_7)).

For example, the [Halberd of Vigilance](https://bg3.wiki/wiki/Halberd_of_Vigilance) (1d10 slashing damage and 1d4 force damage) which was [dipped in fire](../features/actions/dip.md) (1d4 fire damage) will, on average, do 1.65 + 0.625 + 0.625 = 2.9 (+27.6%) more damage with Savage Attacker.

## Used with contesting ability checks

A contest is a special type of ability check where one creature rolls an ability check against another creature's skill. Rather than rolling, the opposing creature uses a *passive skill* value given by 10 + skill bonus with Advantage on the relevant skill check adding 5 or [Disadvantage](https://bg3.wiki/wiki/Disadvantage) subtracting 5. The passive skill value serves as the [Difficulty Class](https://bg3.wiki/wiki/Difficulty_Class) (DC) of the skill check.

- An example of this with [Shove](../features/actions/shove.md). The creature attempting the shove makes an [Athletics](skills/athletics.md) check versus the target's passive Athletics *or* [Acrobatics](skills/acrobatics.md), whichever is higher. Another example is with [Hide](../features/actions/hide.md) where the sneaking creature makes a [Stealth](skills/stealth.md) check against an enemy's passive [Perception](skills/perception.md) while in their cone of vision to avoid being detected.

## See Also

- [List of sources of advantage and disadvantage on attack rolls](../lists/list-of-sources-of-advantage-and-disadvantage-on-attack-rolls.md)

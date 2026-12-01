---
id: death-saving-throw
title_en: Death saving throw
section: core-rules
source_url: https://bg3.wiki/wiki/Death_saving_throw
source_revision: 439193
source_lastmod: '2026-11-28T23:41:06Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Gameplay mechanics
---

# Death saving throw

A **death saving throw** is a special type of [saving throw](https://bg3.wiki/wiki/Saving_throw) that a [Downed](../conditions/downed.md) creature must make to avoid dying. Typically, death saving throws are only performed by player characters, [companions](https://bg3.wiki/wiki/Companion), and certain notable [non-player characters](https://bg3.wiki/wiki/Non-Player_Characters). Most enemy creatures simply die when reduced to 0 [hit points](hit-points.md) from [damage](damage.md) that is not [non-lethal](https://bg3.wiki/wiki/Non-Lethal_Damage).

## Rolling death saving throws

When an eligible creature is reduced to 0 [hit points](hit-points.md), they fall unconscious and become downed. While downed, the creature must use their full turn to roll one death saving throw per round.

The die rolled is a d20 and the [Difficulty Class](https://bg3.wiki/wiki/Difficulty_Class) of the roll is 10. A roll of 9 or lower results in one failed save, and 10 or higher results in one successful save. A "critical failure", a roll of 1, results in failure regardless of the modifiers to the roll.

- Bonuses to saving throws from conditions (e.g. [Bless](https://bg3.wiki/wiki/Bless) or [Aura of Protection](https://bg3.wiki/wiki/Aura_of_Protection)) and bonuses from items that specifically add to death saving throw (e.g. [Family Ring](https://bg3.wiki/wiki/Family_Ring)) are added to this roll.
- [Proficiency bonus](https://bg3.wiki/wiki/Proficiency_bonus) is *not* added to the roll, as characters cannot be proficient in death saving throws.
- [Ability score modifiers](abilities.md) are *not* added to the roll as a death saving throw is not tied to any [ability score](abilities.md).
- As of Hotfix #6, bonuses to generic saving throws from items (e.g. [Safeguard Shield](https://bg3.wiki/wiki/Safeguard_Shield)) are *not* added to the roll.

If the Downed creature rolls a total of three failures, they die. If the creature rolls three successes *before* rolling three failures, they become **Stable** - though still unconscious - and no longer need to make death saving throws.

Note that stabilised creatures retain their current failed save count. This means, for example, if they have one failed save and three successes, two more failures will cause death even while stabilised. Death saving throw values are reset upon healing or Helping the stabilised creature.

## Healing a downed creature

At any time while downed, if a character is [Helped](../features/actions/help.md) or healed by another creature they immediately lose the Downed condition. The character returns to consciousness and no longer makes death saving throws. However, for the round in which they are healed they may only take [Bonus Actions](resources.md).

Note that granting a creature [temporary hit points](hit-points.md) is not the same as healing them, and does not remove the Downed condition.

## Receiving damage when downed

Whilst downed, if a creature receives ranged damage (either magical or martial), they automatically fail one death saving throw per damage application (for example, outside of [Death Ward](https://bg3.wiki/wiki/Death_Ward), 3 separate [Magic Missile](../spells/level-1/magic-missile.md) hits cause the target to fail 3 saves and die instantly).

A critical hit against a Downed target results in 2 failed saves. Further, melee attacks are always critical against a Downed target.

## Reviving the dead

[Dead](https://bg3.wiki/wiki/Dead) creatures cannot be healed by normal means, but dead player characters and companions can be resurrected with powerful magic including:

- [Revivify](../spells/level-3/revivify.md)
- [Scroll of Revivify](../items/consumables/scroll-of-revivify.md)
- [Scroll of True Resurrection](https://bg3.wiki/wiki/Scroll_of_True_Resurrection)
- Revival through [Withers'](../creatures/withers.md) services for 200 gold

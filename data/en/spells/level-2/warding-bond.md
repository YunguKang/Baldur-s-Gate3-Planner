---
id: warding-bond
title_en: Warding Bond
section: spells/level-2
source_url: https://bg3.wiki/wiki/Warding_Bond
source_revision: 445665
source_lastmod: '2026-11-29T20:01:12Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Spells that last until long rest
- Spells
- Level 2 Spells
- Abjuration spells
- Actions
- Bugs
uids:
- Target_WardingBond
properties:
  Cost: Action + Level 2 Spell Slot
  Details: 'Melee: 1.5 m (5 ft)'
---

# Warding Bond

**Warding Bond** is a [level 2 abjuration spell](../spells.md). It allows spellcasters to bolster an ally's defenses while also sharing any damage they receive.

## Description

Ward an ally. They gain [resistance](../../core-rules/resistances.md) to all damage, and a +1 bonus to their [Armour Class](../../core-rules/armour-class.md) and [Saving Throws](../../core-rules/saving-throws.md).

## Properties

- **Cost**: [Action](../../core-rules/resources.md) + [Level 2 Spell Slot](../spells.md)
- **Details**: Melee: 1.5 m (5 ft)

## At higher levels

Casting this spell at a higher level grants no additional benefit.

## Technical details

UID

`Target_WardingBond`

Spell flags

[HasSomaticComponent](https://bg3.wiki/wiki/HasSomaticComponent_(spell_flag)), [HasVerbalComponent](https://bg3.wiki/wiki/HasVerbalComponent_(spell_flag)), [IsMelee](https://bg3.wiki/wiki/IsMelee_(spell_flag)), [IsSpell](https://bg3.wiki/wiki/IsSpell_(spell_flag))

## Condition: Warding Bond (condition, target)

**[Warding Bond](https://bg3.wiki/wiki/Warding_Bond_(condition,_target))**

Duration: Until [long rest](../../core-rules/resting.md)

- Affected entity has a +1 bonus to [Armour Class](../../core-rules/armour-class.md) and [Saving Throws](../../core-rules/saving-throws.md), and [Resistance](../../core-rules/resistances.md) to all damage.
- Each time it takes damage, the spellcaster takes the same amount of damage.

## Condition: Warding Bond (condition, source)

**[Warding Bond](https://bg3.wiki/wiki/Warding_Bond_(condition,_source))**

Duration: Until [long rest](../../core-rules/resting.md)

- Creature is bound to an ally. Each time the ally takes damage, the creature takes the same amount of damage.

## How to learn

Classes:

- Class level 3: [Cleric](../../classes/cleric.md)
- Class level 5: [Oath of the Crown](../../classes/subclasses/oath-of-the-crown.md) (Oath Spell)

Granted by items:

- [Viconia's Walking Fortress](https://bg3.wiki/wiki/Viconia's_Walking_Fortress) (Recharge: [Long rest](../../core-rules/resting.md))

Other ways to learn:

- Also granted by the ring [True Love's Embrace](../../equipment/rings/true-loves-embrace.md). The spell can only be cast once per [Long Rest](../../core-rules/resting.md), and the target must be wearing the matching ring, [True Love's Caress](../../equipment/rings/true-loves-caress.md).

## Notes

- This spell can be active on multiple allies at once. In such cases, the caster redirects damage from *all* allies who have received Warding Bond from them.
- Damage redirected by Warding Bond triggers a [Concentration](../../core-rules/concentration.md) [Saving Throw](../../core-rules/saving-throws.md) if the caster is concentrating on another spell.
- Damage redirected by Warding Bond can be reduced by the caster's [resistances](../../core-rules/resistances.md) (if any).
- Warding Bond remains active on the target party member if the caster is [Downed](../../conditions/downed.md), but is removed if the caster [dies](../../conditions/dead.md).
- Warding Bond has no effect on a party member who has already cast Warding Bond.
  - If multiple party members cast Warding Bond on each other, Warding Bond will not activate for either party member (Resistances and bonuses to Armour Class and Saving Throws are removed, and damage is not redirected).
  - If a party member casts Warding Bond on another party member, and that party member then casts Warding Bond on a third party member, Warding Bond only remains active for the third party member (who has not cast Warding Bond).
- Warding Bond persists if the caster is dismissed from the party back to camp. In such a case, the caster continues to receive damage redirected from their bonded target, and will be damaged (or potentially dead) while at camp.
- This spell must remain [prepared](../spells.md) by the caster; removing it from the caster's Prepared Spells removes the condition from the caster and target. This can be used to remove an instance of Warding Bond, even if originating from an item granting the spell, without needing a long rest.
- If a damage source ignoring [resistances](../../core-rules/resistances.md) (such as [Hellfire](../../core-rules/surfaces/hellfire.md) and related attacks) damages a creature protected by Warding Bond, the creature receives full damage, yet the caster of Warding Bond also receives equal damage. This means the total damage is effectively doubled, making Warding Bond disadvantageous in such cases.

## Bugs

- If the target party member is in [Wild Shape](../../features/actions/wild-shape.md) and has the [Tavern Brawler](../../features/passive/tavern-brawler.md) feat, damage shared to the caster will be increased according to the Tavern Brawler bonus, resulting in high extra damage taken for the caster.
- Warding Bond places a passive on the caster. The text as it appears under "Notable Features" states, among other text, that the spell ends if *"...you and the target become separated by more than."* Despite the lack of a stated distance here, no such mechanic exists in the game.
- If a party member casts Warding Bond on an NPC, the NPC will permanently gain the protective effect, while the party member who cast it will lose the damage sharing effect after a long rest and suffer no negative consequences.[*verify*]

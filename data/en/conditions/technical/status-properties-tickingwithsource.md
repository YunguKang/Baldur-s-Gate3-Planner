---
id: status-properties-tickingwithsource
title_en: Status properties/TickingWithSource
section: conditions/technical
source_url: https://bg3.wiki/wiki/Status_properties/TickingWithSource
source_revision: 330648
source_lastmod: '2026-11-26T22:45:30Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Status properties
---

# Status properties/TickingWithSource

> See also [Status properties](../../core-rules/conditions.md).

**TickingWithSource** is a [status property](https://bg3.wiki/wiki/Status_property). An effect with this property will "tick" (i.e. apply its effects and reduce its remaining duration by 1 turn) on the turn of the condition's source. Normally, this would happen on the affected creature's turn instead. For example, a target affected by [Spirit Guardians](../spirit-guardians-condition.md) (which has the TickingWithSource property) will take damage on the caster's turn, while a target affected by [Burning](../burning.md) (which does not have the property) will take damage on its turn.

This property is also particularly important for some 1 turn duration effects like [Bone Chilled](../bone-chilled.md) or [Ray of Frost](../ray-of-frost-condition.md). Without this property, these effects would tick down at the start of the target's turn, ending immediately without applying the debuff for even a single turn.

## List of conditions with TickingWithSource

| Condition | Effects |
|---|---|
| [Abjure Enemy: Frightened](../abjure-enemy-frightened.md) | • The affected creature cannot move. Frightened creatures also have [Disadvantage](../../core-rules/advantage.md) on [Ability Checks](../../core-rules/abilities.md) and [Attack Rolls](../../core-rules/attacks.md). |
| [Aegis of the Absolute](../aegis-of-the-absolute-condition.md) | • The Netherbrain is [Immune](../../core-rules/resistances.md) to all types of damage it took in the previous round until the start of its next turn. |
| [Animalistic Vitality](../animalistic-vitality.md) | • Affected entity regains 2d8 [Hit Points](../../core-rules/hit-points.md) of health every round when below 60 HP. It also receives an additional 3.5 m (12 ft) of movement speed. *[[See: Bugs](../animalistic-vitality.md)]* |
| [Bhaalist Ritual Target](../bhaalist-ritual-target.md) | • As part of the challenge to enter the temple, the affected entity has become the target of a chanting cultist, the Farslayer, who can cast [Bhaal's Power Word Kill](../../features/actions/bhaals-power-word-kill-ritual.md) once its profane ritual ends. Exiting the Farslayer's chanting range of 55 m (183 ft) makes you invulnerable to the effect. Slaying the Farslayer stops the ritual and wins the conflict. |
| [Blinded](../blinded-sunbeam.md) | • Has [Disadvantage](../../core-rules/advantage.md) on [Attack Rolls](../../core-rules/attacks.md). Range of attacks and spells reduced to 3 m (10 ft).<br>• Attack Rolls against Blinded creatures have [Advantage](../../core-rules/advantage.md). |
| [Bone Chilled](../bone-chilled.md) | • Can not regain [hit points](../../core-rules/hit-points.md).<br>• Cannot help [Downed](../downed.md) characters.<br>• If Undead, has [Disadvantage](../../core-rules/advantage.md) on [Attack Rolls](../../core-rules/attacks.md). |
| [Brittle](../brittle.md) | • Affected entity has been rapidly cooled while aflame, making it [Vulnerable](../../core-rules/resistances.md) to [Thunder](../../core-rules/damage-types/thunder.md) and [Bludgeoning](../../core-rules/damage-types/bludgeoning.md) damage.<br>• Takes 2d6 [Cold](../../core-rules/damage-types/cold.md) damage at the start of their turn. |
| [Chain of Tyranny](../chain-of-tyranny.md) | • Affected entity has only half its movement speed. When the chain breaks, it takes 8d8 [Force](../../core-rules/damage-types/force.md) damage. |
| [Constricted](../constricted.md) | • Affected entity can't move. [Attack Rolls](../../core-rules/attacks.md) against it have [Advantage](../../core-rules/advantage.md), while its attack rolls and [Dexterity](../../core-rules/abilities/dexterity.md) [Saving Throws](../../core-rules/saving-throws.md) have [Disadvantage](../../core-rules/advantage.md).<br>• The entity takes 2d6+2 [Piercing](../../core-rules/damage-types/piercing.md) and 1d4 [Necrotic](../../core-rules/damage-types/necrotic.md) per turn.<br>• Can be removed by [Help](../../features/actions/help.md). |
| [Curse of the Dire Raven](../curse-of-the-dire-raven.md) | • Marked by the feather of a dire raven. [Attack Rolls](../../core-rules/attacks.md) against the affected entity have [Advantage](../../core-rules/advantage.md). |
| [Cursed: Additional Damage](../cursed-additional-damage.md) | • Receives an additional 1d8 [Necrotic](../../core-rules/damage-types/necrotic.md) damage from the spellcaster's attacks or spells. |
| [Cursed: Attack Disadvantage](../cursed-attack-disadvantage.md) | • Has [Disadvantage](../../core-rules/advantage.md) on [Attack Rolls](../../core-rules/attacks.md) against the source of the curse. |
| [Cursed: Charisma](../cursed-charisma.md) | • Has [Disadvantage](../../core-rules/advantage.md) on [Ability Checks](../../core-rules/abilities.md) and [Saving Throws](../../core-rules/saving-throws.md) using [Charisma](../../core-rules/abilities/charisma.md). |
| [Cursed: Constitution](../cursed-constitution.md) | • Has [Disadvantage](../../core-rules/advantage.md) on [Ability Checks](../../core-rules/abilities.md) and [Saving Throws](../../core-rules/saving-throws.md) using [Constitution](../../core-rules/abilities/constitution.md). |
| [Cursed: Dexterity](../cursed-dexterity.md) | • Has [Disadvantage](../../core-rules/advantage.md) on [Ability Checks](../../core-rules/abilities.md) and [Saving Throws](../../core-rules/saving-throws.md) using [Dexterity](../../core-rules/abilities/dexterity.md). |
| [Cursed: Intelligence](../cursed-intelligence.md) | • Has [Disadvantage](../../core-rules/advantage.md) on [Ability Checks](../../core-rules/abilities.md) and [Saving Throws](../../core-rules/saving-throws.md) using [Intelligence](../../core-rules/abilities/intelligence.md). |
| [Cursed: Strength](../cursed-strength.md) | • Has [Disadvantage](../../core-rules/advantage.md) on [Ability Checks](../../core-rules/abilities.md) and [Saving Throws](../../core-rules/saving-throws.md) using [Strength](../../core-rules/abilities/strength.md). |
| [Cursed: Wisdom](../cursed-wisdom.md) | • Has [Disadvantage](../../core-rules/advantage.md) on [Ability Checks](../../core-rules/abilities.md) and [Saving Throws](../../core-rules/saving-throws.md) using [Wisdom](../../core-rules/abilities/wisdom.md). |
| [Deadly Orders](../deadly-orders-condition.md) | • Affected entity was ordered to attack a specific enemy.<br>• It is more likely to target this enemy, and [Attack Rolls](../../core-rules/attacks.md) against the enemy have [Advantage](../../core-rules/advantage.md). |
| [Devoured Intellect](../devoured-intellect.md) | • [Intelligence](../../core-rules/abilities/intelligence.md) has been reduced by 1 per turn. |
| [Distracted](../distracted.md) | Not paying any attention to their surroundings. The distractor's allies have [Advantage](../../core-rules/advantage.md) on their next Attack Roll against the creature. |
| [Exploding Flumph](../exploding-flumph.md) | • This spirit will explode at the end of the turn. Each creature within 2 m (7 ft) must succeed a Dexterity [Saving Throw](../../core-rules/saving-throws.md) or take 1d6 [Force](../../core-rules/damage-types/force.md). |
| [Explosion Imminent!](../explosion-imminent.md) | • The freezing sphere will explode, casting [Otiluke's Freezing Sphere](../../spells/level-6/otilukes-freezing-sphere-launch.md). |
| [Exposing Bite](../exposing-bite-condition.md) | • Creature is distracted. The next attack against the creature from within 2 m (7 ft) is guaranteed to be a critical hit. |
| [Frightened](../frightened.md) | • Cannot move. Frightened entities also have [Disadvantage](../../core-rules/advantage.md) on [Ability Checks](../../core-rules/abilities.md) and [Attack Rolls](../../core-rules/attacks.md). |
| [Grappled](../grappled-shadow-creeper.md) | • Affected entity is [incapacitated](incapacitated-status-group.md) and cannot be damaged while held within the grapple. [Help](../../features/actions/help.md) it to free it! |
| [Grappled](../grappled.md) | • Affected entity is [incapacitated](incapacitated-status-group.md) and cannot be damaged while held within the grapple. [Help](../../features/actions/help.md) it to free it! |
| [Guiding Bolt](../guiding-bolt-condition.md) | • The next [Attack Roll](../../core-rules/attacks.md) made against this creature has [Advantage](../../core-rules/advantage.md). |
| [Heat Metal](../heat-metal-condition.md) | • Heats up a metal weapon or armour on a creature with no save (weapon is automatically prioritized).<br>• Metal weapons are dropped if the creature holding it fails their initial [Saving Throw](../../core-rules/saving-throws.md).<br>• If the creature is touching the heated metal item, they receive [Disadvantage](../../core-rules/advantage.md) on [Attack Rolls](../../core-rules/attacks.md) and [Ability Checks](../../core-rules/abilities.md).<br>• Each subsequent turn, if the creature is still touching the metal, the spellcaster can use [Reapply Heat Metal](../../spells/level-2/heat-metal-reapply-damage.md) to deal another 2d8 [Fire](../../core-rules/damage-types/fire.md) damage, forcing the creature to pass a Saving Throw again or drop the item (if it is a metal weapon). |
| [Heat Metal: Disadvantage](../heat-metal-disadvantage.md) | • Has [Disadvantage](../../core-rules/advantage.md) on [Attack Rolls](../../core-rules/attacks.md) and [Ability Checks](../../core-rules/abilities.md) until the start of the caster's next Turn. |
| [Horde Breaker](../horde-breaker-target-condition.md) | • Creature is open to a follow-up attack. |
| [Hypnotic Gaze](../hypnotic-gaze-condition.md) | • Can't move or take actions, bonus actions, or reactions.<br>• Spellcaster has [Advantage](../../core-rules/advantage.md) on [Ability Checks](../../core-rules/abilities.md) in dialogue.<br>• Removed upon taking damage.<br>• Duration can be extended with [Maintain Hypnotic Gaze](../../features/actions/maintain-hypnotic-gaze.md) |
| [Hypnotised](../hypnotised.md) | • Can't [Move](../../core-rules/resources.md) or take [Actions](../../core-rules/resources.md), [Bonus Actions](../../core-rules/resources.md), or [Reactions](../../core-rules/resources.md).<br>• Removed by taking damage, being [Shoved](../../features/actions/shove.md), or [Helped](../../features/actions/help.md). |
| [Lured](../lured.md) | • The affected entity is attracted to a harpy's luring melody and uses its turn to move closer to the harpy, possibly provoking opportunity attacks from the other harpies.<br>• The affected entity must pass a [DC](../../core-rules/dice-rolls.md) 13 [Wisdom](../../core-rules/abilities/wisdom.md) [Saving Throw](../../core-rules/saving-throws.md) at the start of their turn or remain lured.<br>• Taking damage or being [Shoved](../../features/actions/shove.md) removes the condition. |
| [Mobile Flourish Target](../mobile-flourish-target-condition.md) | • Targeted by a bard's fluid attack. The bard can teleport next to the creature. |
| [Paranoid Dreams](../paranoid-dreams.md) | • When this Spectator is struck, it dreams in fear.<br>• After 5 Paranoid Dreams, it will spend a Legendary Action to cast [Ocular Nightmare](../../features/actions/ocular-nightmare.md).<br>• If the Spectator uses one of its Eye Rays, it loses one Paranoid Dream. |
| [Prime Target](../prime-target.md) | • You have drawn [Grym](../../creatures/grym.md)'s ire.<br>• Grym will attempt to attack this creature if possible. |
| [Ray of Frost](../ray-of-frost-condition.md) | • [Movement Speed](../../core-rules/resources.md) is reduced by 3 m (10 ft). |
| [Regeneration](../regeneration-condition.md) | • The [Wood Woad](../../creatures/wood-woad.md) regains 10 [Hit Points](../../core-rules/hit-points.md) if it walks through a vine surface, unless it recently took [Fire](../../core-rules/damage-types/fire.md) damage. |
| [Revitalising Gore](../revitalising-gore.md) | • Affected entity is drenched in its enemies' blood. It regains 2d6 [Hit Points](../../core-rules/hit-points.md) per turn.<br>• At level 10, the healing is increased to 4d6 [Hit Points](../../core-rules/hit-points.md) per turn. |
| [Septic](../septic.md) | • Affected entity has its [Constitution](../../core-rules/abilities/constitution.md) reduced by 1, and has [Disadvantage](../../core-rules/advantage.md) on Constitution [Saving Throws](../../core-rules/saving-throws.md) |
| [Shredded Armour](../shredded-armour.md) | • [Armour Class](../../core-rules/armour-class.md) has been reduced by 2.<br>• Removed by healing. |
| [Soulnumbed](../soulnumbed.md) | • Can't take [Bonus Actions](../../core-rules/resources.md) or [Reactions](../../core-rules/resources.md). |
| [Spirit Guardians](../spirit-guardians-condition.md) | • Spirits assail the affected entity, damaging it every turn and halving its [movement speed](../../core-rules/resources.md).<br>• Damage taken is 3d8 [Radiant](../../core-rules/damage-types/radiant.md) or 3d8 [Necrotic](../../core-rules/damage-types/necrotic.md) plus 1d8 per [upcast](../../core-rules/upcasting.md) level.<br>• Damage is halved on a successful [Wisdom](../../core-rules/abilities/wisdom.md) [Saving Throw](../../core-rules/saving-throws.md). |
| [Stricken with Eldritch Inertia](../stricken-with-eldritch-inertia.md) | • Affected entity has [Disadvantage](../../core-rules/advantage.md) on its next [Saving Throw](../../core-rules/saving-throws.md) against a spell cast by the source of the condition. |
| [Surgeon's Chosen](../surgeons-chosen.md) | • Carrying the implement requested by the Surgeon to complete its surgery.<br>• The nurse gains a +4 bonus to [Armour Class](../../core-rules/armour-class.md). |
| [True Strike](../true-strike-condition.md) | • The spellcaster has [Advantage](../../core-rules/advantage.md) on [Attack Rolls](../../core-rules/attacks.md) against this creature. |
| [Untenable Secret](../untenable-secret-condition.md) | • Ravaged by a monstrous secret. Affected entity must cast [Share Untenable Secret](../../spells/level-4/share-untenable-secret.md) on an ally or suffer debilitating [Psychic](../../core-rules/damage-types/psychic.md) damage. |
| [Vampire Regeneration](../vampire-regeneration-condition.md) | • The vampire regains 20 [hit points](../../core-rules/hit-points.md) at the start of its turn, unless it is in sunlight, or has taken radiant damage or damage from holy water. |
| [Witch Bolt](../witch-bolt-condition.md) | • The spellcaster can use an [Action](../../core-rules/resources.md) each turn to activate the arc linking it to this creature to automatically deal 1d12 [Lightning](../../core-rules/damage-types/lightning.md) damage. |

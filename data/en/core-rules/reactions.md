---
id: reactions
title_en: Reactions
section: core-rules
source_url: https://bg3.wiki/wiki/Reactions
source_revision: 429142
source_lastmod: '2026-11-26T21:30:44Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Resources
- Gameplay mechanics
---

# Reactions

**Reactions** are actions taken in response to a trigger, and can be taken even if triggered on another creature's turn.

Some reactions require the acting creature to expend a [Reaction](resources.md) resource, whereas other reactions do not. Those that do not are generally class features which use the reaction system, such as [Divine Smite](../features/actions/divine-smite.md), [Reckless Attack](../features/actions/reckless-attack.md), or [Sneak Attack](../disambiguation/sneak-attack-disambiguation.md).[1]

## The Reactions tab

Reactions are managed for each character through the *Reactions tab*, located on the spellbook page of a character sheet. The tab can also be accessed immediately by pressing on one of the active reactions on the hotbar, or by pressing a hotkey (default: L).

Reactions can be set to be taken automatically, or the game can be set to prompt the player first.

If taking a reaction expends any resources, they are listed under the reaction's name.

## Limitations

A character cannot apply more than one reaction to the same event if any of them prompt for confirmation; the UI prevents selecting more than one reaction per character.

The set of reactions triggered by an event are determined before any of them take effect. This means an attack roll or saving throw that would normally ignore a reaction (e.g., because the roll succeeded and the reaction is a roll bonus from an ally) ignores that reaction even if the roll outcome is changed by another reaction.

Consider these examples:

1. A character in range of an enemy casting a spell has both [Counterspell](../spells/level-3/counterspell.md) and [Psionic Backlash](../features/illithid-powers/psionic-backlash.md) set to prompt for confirmation. Because both trigger on the same spellcasting event and require user input, the game engine forces a choice between them: the character cannot use Counterspell to negate the spell and Psionic Backlash to deal damage for the same event.
2. An ally rolls 16 against a DC 15 saving throw. Because the roll succeeds initially, a reaction that assists failed saves – such as a Wild Magic Sorcerer's [Bend Luck](../features/actions/bend-luck.md) – is excluded from the reaction queue. If an enemy Bard then uses [Cutting Words](../features/passive/cutting-words.md) to lower the roll to 13, causing a failure, Bend Luck still cannot be used because the set of available reactions was locked before any were resolved.

### Events ignored by reactions

Reactions that trigger on damage or saving throws generally only trigger on the immediate, built-in effects of an action.[2] Damage and saving throws are ignored by the reaction system if they originate from:

- Conditions, including surface and other [area](areas.md) effects (e.g., [Burning](../conditions/burning.md) damage and saves to avoid slipping on ice or to end [Hold Person](../spells/level-2/hold-person.md) early are ignored)
- Explosions from grenades, barrels, or other items, excluding arrows and launched fireworks
- Most reactions that are not attacks or spells (e.g., [Opportunity Attack](../features/passive/opportunity-attack.md) and [Hellish Rebuke](../spells/level-1/hellish-rebuke.md) can trigger reactions, but not [Tenacity](../features/passive/tenacity.md) damage)[3]
- Passive features (except as noted below)
- Special weapon hit effects ("weapon functors"), such as the save against [Silenced](../conditions/silenced.md) from [Sussur weapons](../quests/finish-the-masterwork-weapon.md)

[Concentration](concentration.md) saves and [death saves](death-saving-throw.md) are ignored.

Saving throws of passive features are ignored except for the following:

- [Reverberation](../conditions/reverberation.md)[4]
- [Oil of Bane](../items/consumables/oil-of-bane.md) and [Oil of Diminution](../items/consumables/oil-of-diminution.md) coatings[4]
- [Simple](../items/consumables/simple-toxin.md), [Serpent Fang](../items/consumables/serpent-fang-toxin.md), [Wyvern](../items/consumables/wyvern-toxin.md), and [Purple Worm](../items/consumables/purple-worm-toxin.md) toxin coatings[4]
- Passive features granted by the following equipment:

- [Cindermoth Cloak](../equipment/cloaks/cindermoth-cloak.md)
- [Clown Hammer](../equipment/weapons/clown-hammer.md)
- [Dark Displacement Gloves](../equipment/handwear/dark-displacement-gloves.md)
- [Flawed Helldusk Armour](../equipment/armour/flawed-helldusk-armour.md)
- [Gontr Mael](../equipment/weapons/gontr-mael.md)
- [Ichorous Gloves](../equipment/handwear/ichorous-gloves.md)
- [Justiciar's Scimitar](../equipment/weapons/justiciars-scimitar.md)
- [Markoheshkir](../equipment/weapons/markoheshkir.md) ([Acidic](../conditions/adrip-with-kereskas-acid.md))
- [Mourning Frost](../equipment/weapons/mourning-frost.md)
- [Nature's Snare](../equipment/weapons/natures-snare.md)
- [Poisoner's Gloves](../equipment/handwear/poisoners-gloves.md)

- The following NPC passive features:

- [BOOOAL's Faithful](../conditions/boooals-faithful-condition.md)
- [Caustic Strikes](../features/passive/caustic-strikes.md)
- [Dazzling Blows](../features/passive/dazzling-blows.md)
- [Fishfolk Faithful](../features/passive/fishfolk-faithful.md)
- [Form of Dread](../features/actions/form-of-dread.md)[4]
- [Grasp of the Forest](../features/passive/grasp-of-the-forest.md)
- [Infectious Madness](../features/passive/infectious-madness.md)
- [Infested](../features/passive/infested.md)
- [Tanglevine Form](../features/passive/tanglevine-form.md)

### Preventing reactions

Creatures can be prevented from taking many reactions, even [legendary actions](../features/honour-mode/legendary-actions.md), by a number of conditions. These include:[5]

- Any [fleeing condition](../conditions/technical/fleeing-status-group.md) such as [Fearful](../conditions/fearful.md)
- Any [incapacitating condition](../conditions/technical/incapacitated-status-group.md) such as [Hold Person](../conditions/hold-person-condition.md)
- Any [invisibility condition](../conditions/technical/invisible-status-group.md), which prevents all reactions besides [Accursed Spectre](../features/actions/accursed-spectre-reaction.md), [Blinding Ambush](../features/actions/blinding-ambush-melee.md), and [Weird Magic Surge](../features/actions/weird-magic-surge.md)
- Any [polymorph condition](../conditions/technical/polymorphed-status-group.md) besides [disguises](../conditions/technical/sg-disguise.md) and [Starry Forms](../features/passive/starry-form.md) *[See: Bugs]*
- Any [restraining condition](../conditions/technical/restrained-status-group.md) such as [Ensnared](../conditions/ensnared.md)
- Any [stunning condition](../conditions/technical/stunned-status-group.md), namely [Stunned](../conditions/stunned.md)
- Any [unconscious condition](../conditions/technical/unconscious-status-group.md) such as [Prone](../conditions/prone.md)

Other conditions prevent creatures from spending [Reaction](resources.md) resources. These include:

- [Arms of Hadar](../conditions/arms-of-hadar-condition.md)
- [Dazed](../conditions/dazed.md)
- [Shocking Grasp](../conditions/shocking-grasp-condition.md)
- [Slowed](../conditions/slowed.md)
- [Surprised](../conditions/surprised.md)

This latter set of conditions does not prevent affected creatures from taking reactions which do not consume the [Reaction](resources.md) resource. Such reactions notably include [Legendary actions](../features/honour-mode/legendary-actions.md) performed by bosses in [Honour mode](difficulty.md). These actions are triggered like reactions but use a different resource making them unaffected by these conditions.

## List of all reactions

| Reaction | Cost | Effects |
|---|---|---|
| [Absorb Elements](../features/passive/absorb-elements.md) | Reaction | Absorb elemental damage once per [Short Rest](resting.md). Take half damage from the next elemental attack targetting you, and deal an additional 1d6 of that element type on your next attack. |
| [Accursed Spectre](../features/actions/accursed-spectre-reaction.md) | Reaction | Raise an Accursed Spectre from the soul of a fallen [cursed](../conditions/hexblades-curse-condition.md) target to fight by your side. The size of the fallen creature will determine whether you raise a [Feeble Spectre](../creatures/feeble-spectre.md), [Mundane Spectre](../creatures/mundane-spectre.md), or [Primordial Spectre](../creatures/primordial-spectre.md). |
| [Adamantine Reverberation](../conditions/legendary-action-adamantine-reverberation-condition.md) |  | Vibrate after being struck, providing 10 [temporary hit points](hit-points.md) and doubling your movement speed while the temporary hit points are present. |
| [Armour of Hexes](../features/passive/armour-of-hexes.md) | Reaction | When a creature you cursed with [Hexblade's Curse](../conditions/hexblades-curse-condition.md) attacks you, potentially nullify the attack. This has a 50% chance of succeeding. |
| [Bardic Attack](../features/actions/bardic-attack.md) | Bardic Inspiration | Add a +1d6 bonus to your [Attack Roll](attacks.md). |
| [Bardic Defence](../features/actions/bardic-defence.md) | Bardic Inspiration | Add a +1d6 bonus to your [Saving Throw](saving-throws.md). |
| [Beguiling Rebuke](../features/actions/beguiling-rebuke-reaction.md) |  | [Beguile](../conditions/beguiled.md) your attacker and its nearby allies, possibly preventing them from attacking you again. |
| [Bend Luck](../features/passive/bend-luck-passive-feature.md) | Reaction + 2 Sorcery Point | When an ally makes an [Attack Roll](attacks.md) or [Saving Throw](saving-throws.md), it receives a +1d4 bonus. |
| [Bend Luck](../features/passive/bend-luck-passive-feature.md) | Reaction + 2 Sorcery Point | When an enemy makes an [Attack Roll](attacks.md) or [Saving Throw](saving-throws.md), it receives a -1d4 penalty. |
| [Blinding Ambush](../conditions/legendary-action-blinding-ambush-condition.md) |  | Try to [Blind](../conditions/blinded.md) and deal 5d10 [Radiant](damage-types/radiant.md) to a [Hunted](../conditions/hunted.md) creature when it attacks or casts a spell against you. |
| [Bulwark Rebuke](../features/passive/rebuke-of-the-mighty.md) | Reaction | When a creature damages you, deal it 2d4 [Force](damage-types/force.md) and possibly knock it [Prone](../conditions/prone.md). |
| [Call Consort](../conditions/legendary-action-call-consort-condition.md) |  | [Summon your mate](../features/actions/call-consort.md) to protect you in battle. |
| [Charm](../features/passive/charm.md) | Reaction | [Charm](../conditions/charmed.md) an enemy that attacks you, preventing them from attacking you until their next turn. |
| [Cloud of Jellyfish: Attack](../features/actions/cloud-of-jellyfish-attack.md) |  | Use your swarm to attack the same target and deal 1d6 [Lightning](damage-types/lightning.md) damage. |
| [Cloud of Jellyfish: Mighty Shocking Sting](../features/actions/cloud-of-jellyfish-mighty-shocking-sting.md) |  | Use your swarm to [Shock](../conditions/shocked.md) and [Disarm](../conditions/disarmed.md) your target. |
| [Cloud of Jellyfish: Mighty Teleport](../features/actions/cloud-of-jellyfish-mighty-teleport.md) |  | Use your swarm to [Teleport](../features/actions/cloud-of-jellyfish-mighty-teleport-class-action.md) to a new location within 5 m (17 ft) and gain a temporary +2 bonus to your [Armour Class](armour-class.md). |
| [Cloud of Jellyfish: Shocking Sting](../features/actions/cloud-of-jellyfish-shocking-sting.md) |  | Use your swarm [Shock](../conditions/shocked.md) your target. |
| [Cloud of Jellyfish: Teleport](../features/actions/cloud-of-jellyfish-teleport.md) |  | Use your swarm to [Teleport](../features/actions/cloud-of-jellyfish-teleport-class-action.md) you to a new location. |
| [Controlled Chaos](../features/passive/controlled-chaos.md) | Reaction | Induce a [Wild Magic Surge](../features/passive/wild-magic-passive-feature.md) on the nearby spellcaster. |
| [Corpulent Rage](../features/passive/berserk.md) |  | As your health diminishes, let out a bone-quaking roar that pushes back anyone near you, and go [Berserk](../conditions/berserk-condition.md). |
| [Cosmic Omen of Weal: Attack Roll](../features/actions/cosmic-omen-of-weal-attack-roll.md) | Reaction + Cosmic Omen | Add a +1d6 bonus to an [Attack Roll](attacks.md). |
| [Cosmic Omen of Weal: Saving Throw](../features/actions/cosmic-omen-of-weal-saving-throw.md) | Reaction + Cosmic Omen | Add a +1d6 bonus to a [Saving Throw](saving-throws.md). |
| [Cosmic Omen of Woe: Attack Roll](../features/actions/cosmic-omen-of-woe-attack-roll.md) | Reaction + Cosmic Omen | Subtract 1d6 from an [Attack Roll](attacks.md). |
| [Cosmic Omen of Woe: Saving Throw](../features/actions/cosmic-omen-of-woe-saving-throw.md) | Reaction + Cosmic Omen | Subtract 1d6 from a [Saving Throw](saving-throws.md). |
| [Counterspell](../spells/level-3/counterspell.md) | Reaction + Level 3 Spell Slot | Stop a spell from being cast. If it is higher level than the [spell slot](../spells/spells.md) used to Counterspell, you must roll to prevent it. |
| [Cunning Combo](../features/passive/cunning-combo.md) | Reaction | "When you shoot a target at close range, you can make an additional melee attack against it as a [Reaction](resources.md). |
| [Curving Shot](../features/passive/curving-shot.md) | Bonus Action | Use a [Bonus Action](resources.md) to attack the next closest target with the same attack. |
| [Cutting Words](../features/passive/cutting-words.md) | Reaction + Bardic Inspiration | The target receives a -1d6 penalty to [Attack Rolls](attacks.md), [Ability Checks](abilities.md) or damage dealt. |
| [Dampen Elements](../features/passive/dampen-elements.md) | Reaction | When you or an ally gets hit with Acid, Cold, Fire, Lightning, or Thunder damage, you can use your reaction to halve the attack's damage. |
| [Defensive Attack](../features/passive/defensive-attack.md) |  | At the start of a round, you can reduce the weapon's additional attack bonus by 1 to increase your [Armour Class](armour-class.md) and [Saving Throws](saving-throws.md) by 1. |
| [Defensive Duellist](../features/passive/defensive-duellist.md) | Reaction | When attacked with a melee attack, add your [Proficiency Bonus](proficiency.md) to your [Armour Class](armour-class.md), possibly causing attacks to miss. |
| [Deflect Missiles](../features/passive/deflect-missiles.md) | Reaction | Reduce the damage from a ranged weapon attack by 1d10 + your Dexterity [modifier](abilities.md) + your monk level.If the damage is reduced to 0, you can use a [Ki Point](../features/other/ki-point.md) to [Deflect the Missile](../features/actions/deflect-missiles-redirect.md). |
| [Deflect Missiles: Redirect](../features/passive/deflect-missiles.md) | Ki Point | Catch a projectile from a ranged weapon attack and shoot it back at your attacker using [Deflect Missiles: Redirect](../features/actions/deflect-missiles-redirect.md). |
| [Destructive Wrath](../features/passive/destructive-wrath.md) | Channel Divinity Charge | When you roll Thunder or Lightning damage, you can use your [Channel Divinity Charge](../features/other/channel-divinity-charge.md) to deal maximum damage instead. |
| [Divine Allegiance](../features/passive/divine-allegiance.md) | Reaction | When an ally within 1.5 m (5 ft) of you takes damage, you can use your [Reaction](resources.md) to magically substitute your own health for your ally's, healing them by 2 × (Paladin level) [Hit Points](hit-points.md) at the cost of taking 2 × (Paladin level) [Radiant](damage-types/radiant.md) damage yourself. |
| [Divine Retaliation](../features/actions/divine-retaliation.md) |  | Strike back at the enemy that attacked you or your ally. |
| [Divine Smite](../features/actions/divine-smite-reaction.md) | Level 1 Spell Slot | Your weapon deals an additional 2d8 [Radiant](damage-types/radiant.md) damage, increased by 1d8 [Radiant](damage-types/radiant.md) damage when attacking [Fiends](../races/fiend.md) or [Undead](../races/undead.md). |
| [Divine Smite on Critical Hit](../features/actions/divine-smite-on-critical-hit.md) | Level 1 Spell Slot | Your weapon deals an additional 4d8 [Radiant](damage-types/radiant.md) damage, increased by 2d8 [Radiant](damage-types/radiant.md) damage when attacking [Fiends](../races/fiend.md) or [Undead](../races/undead.md). |
| [Divine Strike on Critical: Cold](../features/actions/divine-strike-on-critical-cold.md) |  | Deal an additional 2d8 [Cold](damage-types/cold.md). |
| [Divine Strike on Critical: Fire](../features/actions/divine-strike-on-critical-fire.md) |  | Deal an additional 2d8 [Fire](damage-types/fire.md). |
| [Divine Strike on Critical: Lightning](../features/actions/divine-strike-on-critical-lightning.md) |  | Deal an additional 2d8 [Lightning](damage-types/lightning.md). |
| [Divine Strike on Critical: Necrotic](../features/actions/divine-strike-on-critical-necrotic.md) |  | Deal an additional 2d8 [Necrotic](damage-types/necrotic.md). |
| [Divine Strike on Critical: Poison](../features/actions/divine-strike-on-critical-poison.md) |  | Deal an additional 2d8 [Poison](damage-types/poison.md). |
| [Divine Strike on Critical: Radiant](../features/actions/divine-strike-on-critical-radiant.md) |  | Deal an additional 2d8 [Radiant](damage-types/radiant.md). |
| [Divine Strike on Critical: Thunder](../features/actions/divine-strike-on-critical-thunder.md) |  | Deal an additional 2d8 [Thunder](damage-types/thunder.md). |
| [Divine Strike on Critical: Weapon (Melee)](../features/actions/divine-strike-weapon-melee.md) |  | Deal an additional 2d8 [Weapon](../equipment/weapons/weapons.md). |
| [Divine Strike on Critical: Weapon (Ranged)](../features/actions/divine-strike-weapon-ranged.md) |  | Deal an additional 2d8 [Weapon](../equipment/weapons/weapons.md). |
| [Divine Strike: Cold](../features/actions/divine-strike-cold.md) |  | Deal an additional 1d8 [Cold](damage-types/cold.md). |
| [Divine Strike: Fire](../features/actions/divine-strike-fire.md) |  | Deal an additional 1d8 [Fire](damage-types/fire.md). |
| [Divine Strike: Lightning](../features/actions/divine-strike-lightning.md) |  | Deal an additional 1d8 [Lightning](damage-types/lightning.md). |
| [Divine Strike: Necrotic](../features/actions/divine-strike-necrotic.md) |  | Deal an additional 1d8 [Necrotic](damage-types/necrotic.md). |
| [Divine Strike: Poison](../features/actions/divine-strike-poison.md) |  | Deal an additional 1d8 [Poison](damage-types/poison.md). |
| [Divine Strike: Radiant](../features/actions/divine-strike-radiant.md) |  | Deal an additional 1d8 [Radiant](damage-types/radiant.md). |
| [Divine Strike: Thunder](../features/actions/divine-strike-thunder.md) |  | Deal an additional 1d8 [Thunder](damage-types/thunder.md). |
| [Divine Strike: Weapon (Melee)](../features/actions/divine-strike-weapon-melee.md) |  | Deal an additional 1d8 [Weapon](../equipment/weapons/weapons.md). |
| [Divine Strike: Weapon (Ranged)](../features/actions/divine-strike-weapon-ranged.md) |  | Deal an additional 1d8 [Weapon](../equipment/weapons/weapons.md). |
| [Drunkard's Luck](../features/passive/drunkards-luck.md) | 2 Ki Point | When you make an [Ability Check](abilities.md), [Attack Roll](attacks.md), or [Saving Throw](saving-throws.md) and have [Disadvantage](advantage.md) on the roll, you can spend 2 [Ki Points](../features/other/ki-point.md) to negate the Disadvantage for that roll. |
| [Elemental Affinity: Resistance](../features/passive/elemental-affinity-resistance.md) | Sorcery Point | When you cast a spell that deals damage matching your draconic ancestry, you can spend 1 [Sorcery Point](sorcery-point.md) to gain [Resistance](resistances.md) to that damage type. |
| [Elemental Retort](../features/passive/elemental-retort-passive-feature.md) | Reaction | When attacked, the affected entity can draw on Siphoned magic to cast [Elemental Retort](../spells/level-5/elemental-retort.md). |
| [Entropic Ward](../features/passive/entropic-ward.md) | Reaction | Impose [Disadvantage](advantage.md) on an [Attack Roll](attacks.md) against you.If the attack misses, you gain [Advantage](advantage.md) on your next Attack Roll against the attacker for 1 turn. |
| [Executioner](../conditions/executioner-condition.md) |  | Once per [Long Rest](resting.md) when you kill a creature, your next [Attack Roll](attacks.md) will be a [Critical Hit](critical-hit.md). |
| [Fanatic Retaliation](../conditions/legendary-action-fanatic-retaliation-condition.md) |  | Avenge a fallen [Spindleweb Fanatic](../conditions/spindleweb-fanatic.md) with a psionic barrage that can [Silence](../conditions/silenced.md) its killer. |
| [Flurry of Moths: Attack](../features/actions/flurry-of-moths-attack.md) |  | Use your swarm to attack the same target and deal 1d6 [Psychic](damage-types/psychic.md) damage. |
| [Flurry of Moths: Blinding Swarm](../features/actions/flurry-of-moths-blinding-swarm.md) |  | Use your swarm to [Blind](../conditions/blinded.md) your target. |
| [Flurry of Moths: Mighty Blinding Swarm](../features/actions/flurry-of-moths-mighty-blinding-swarm.md) |  | Use your swarm to [Blind](../conditions/blinded.md) and [Slow](../conditions/slowed.md) your target. |
| [Flurry of Moths: Mighty Teleport](../features/actions/flurry-of-moths-mighty-teleport.md) |  | Use your swarm to [Teleport](../features/actions/flurry-of-moths-mighty-teleport-class-action.md) you to a new location within 5 m (17 ft) and gain a temporary +2 bonus to your [Armour Class](armour-class.md). |
| [Flurry of Moths: Teleport](../features/actions/flurry-of-moths-teleport.md) |  | Use your swarm to [Teleport](../features/actions/flurry-of-moths-teleport-class-action.md) you to a new location. |
| [Fungal Infestation](../features/actions/fungal-infestation-reaction.md) | Reaction + Fungal Infestation Charge | When an enemy dies, turn their corpse into a mildewed, mould-encrusted zombie. |
| [Galvanise](../conditions/legendary-action-devoted-galvanism-condition.md) |  | [Bestow](../features/actions/galvanise.md) all minions within 5 m (17 ft) with an [Action Surge](../conditions/action-surge-condition.md) when an enemy targets one of its allies with a spell or ability. |
| [Gaze of the Dead](../conditions/legendary-action-gaze-of-the-dead-condition.md) |  | Cast your empty eyes towards a creature and [Frighten](../conditions/frightened.md) it. |
| [Giant Killer](../features/passive/giant-killer.md) | Reaction | If a Large or bigger creature attacks you, you can retaliate with a melee attack. |
| [Githyanki Parry](../features/passive/githyanki-parry.md) | Reaction | Parry unarmed and weapon attacks to reduce their damage by 10. |
| [Gossamer Tomb](../conditions/legendary-action-gossamer-tomb-condition.md) |  | [Entomb](../features/actions/gossamer-tomb.md) a creature that attacks your offspring with an [Infested](../conditions/infested-ettercap.md) glob of web. |
| [Greater Kushigo Counter](../features/passive/greater-kushigo-counter.md) | Reaction | The wearer can use their reaction to make an unarmed strike against any attacker that misses. |
| [Guided Strike](../features/actions/guided-strike.md) | Channel Divinity Charge | Gain a +10 bonus to your [Attack Roll](attacks.md). |
| [Heart of the Storm: Lightning](../features/passive/heart-of-the-storm.md) |  | When you cast a spell of Level 1 or higher that deals [Lightning](damage-types/lightning.md) damage, you cause a small, local storm. All enemies within 6 m (20 ft) take (Sorcerer level / 2) [Lightning](damage-types/lightning.md). |
| [Heart of the Storm: Thunder](../features/passive/heart-of-the-storm.md) |  | When you cast a spell of Level 1 or higher that deals [Thunder](damage-types/thunder.md) damage, you cause a small, local storm. All enemies within 6 m (20 ft) take (Sorcerer level / 2) [Thunder](damage-types/thunder.md). |
| [Heartwrench](../conditions/legendary-action-heartwrench-condition.md) |  | [Rend](../spells/level-4/heartwrench.md) a target with a psychic barrage after you or an ally is struck by a [Heartform Mapped](../conditions/heartform-mapped.md) creature. |
| [Hellish Rebuke](../spells/level-1/hellish-rebuke.md) | Reaction + Level 1 Spell Slot | React to your next attacker with flames that deal 2d10 [Fire](damage-types/fire.md). |
| [Hordestrike](../conditions/legendary-action-hordestrike-condition.md) |  | Launch a spectral hammer that inflicts [Bane](../conditions/bane-condition.md) and deals 4d8 [Force](damage-types/force.md) when your minions attack on your command. |
| [Illusory Self](../features/passive/illusory-self.md) | Reaction | Interpose an illusory duplicate of yourself between you and an attacker's strike, making them miss their attack. |
| [Improved Warding Flare](../features/passive/improved-warding-flare.md) | Reaction | Impose [Disadvantage](advantage.md) on an ally's attacker, possibly causing their attack to miss. |
| [Indomitable](../features/passive/indomitable.md) |  | Whenever you fail a [Saving Throw](saving-throws.md), you can roll again, using the new result instead. |
| [Infernal Resistance](../features/actions/infernal-resistance.md) | Reaction | Once per [Long Rest](resting.md), when you fail a [Saving Throw](saving-throws.md), you may succeed instead. |
| [Instinctive Charm](../features/passive/instinctive-charm.md) | Reaction | [Charm](../conditions/charmed.md) an enemy attacking you. They will attack a new target if possible. |
| [Interposing Protector](../features/actions/interposing-protector.md) | Reaction | Strike back with [Selûne's Ire](../spells/level-5/selunes-ire-spell.md) at an attacker with holy righteousness. |
| [Kushigo Counter](../features/passive/kushigo-counter.md) | Reaction | While [Patient Defence](../conditions/patient-defence-condition.md) is active: the wearer can use their reaction to make an unarmed strike against any attacker that misses. |
| [Leaping Static](../conditions/legendary-action-leaping-static-condition.md) |  | Strike an attacker with lightning, dealing 3d8 [Lightning](damage-types/lightning.md). Three more bolts will leap from the target, electrifying as many as three other characters within 18 m (60 ft). |
| [Legendary Resistance](../conditions/legendary-resistance.md) |  | Increase your [Saving Throw](saving-throws.md) result by 10. |
| [Legendary Resistance](../conditions/legendary-resistance-incapacitation.md) |  | Increase your crowd control [Saving Throw](saving-throws.md) result by 10. |
| [Legion of Bees: Attack](../features/actions/legion-of-bees-attack.md) |  | Use your swarm to attack the same target and deal 1d6 [Piercing](damage-types/piercing.md) damage. |
| [Legion of Bees: Knockback](../features/actions/legion-of-bees-knockback.md) |  | Use your swarm to push your target back 5 m (17 ft) |
| [Legion of Bees: Mighty Knockback](../features/actions/legion-of-bees-mighty-knockback.md) |  | Use your swarm to push your target back 5 m (17 ft) and knock them [Prone](../conditions/prone.md). |
| [Legion of Bees: Mighty Teleport](../features/actions/legion-of-bees-mighty-teleport.md) |  | Use your swarm to [Teleport](../features/actions/legion-of-bees-mighty-teleport-class-action.md) you to a new location. |
| [Legion of Bees: Teleport](../features/actions/legion-of-bees-teleport.md) |  | Use your swarm to [Teleport](../features/actions/legion-of-bees-teleport-class-action.md) you to a new location. |
| [Luck of the Far Realms](../features/illithid-powers/luck-of-the-far-realms.md) | Reaction | When you make a successful [Attack Roll](attacks.md) against a foe, you can change that hit into a [Critical Hit](critical-hit.md). |
| [Lucky: Reroll Attacker's Die](../features/actions/lucky-reroll-attackers-die.md) | Luck Point | Spend a [Luck Point](luck-point.md) to force a creature to reroll its [Attack Roll](attacks.md). |
| [Lucky: Reroll with Advantage](../features/actions/lucky-reroll-with-advantage.md) | Luck Point | Spend a [Luck Point](luck-point.md) to gain [Advantage](advantage.md) on your [Attack Roll](attacks.md) or [Saving Throw](saving-throws.md). |
| [Mage Slayer](../features/passive/mage-slayer-attack-caster.md) | Reaction | Attack an enemy as a [Reaction](resources.md) if they cast a spell near you. |
| [Mind-Claw of Tu'narath](../conditions/mind-claws-available.md) |  | Summon a vestigal echo of Vlaakith's ire as a wicked psionic blade. |
| [Mindsteal Link](../features/passive/legendary-action-mind-claw-of-tunarath.md) |  | Cast [Mindsteal Link](../features/actions/mindsteal-link.md) on a target of the Mind-Claw of Tu'narath. |
| [Missile Snaring](../features/passive/missile-snaring.md) | Reaction | Reduce damage from a ranged weapon by 1d10 + your Dexterity [Modifier](abilities.md). |
| [Misty Escape](../features/passive/misty-escape.md) | Reaction | Upon taking damage, become [Invisible](../conditions/invisible-misty-escape.md). On your next turn, you can cast [Misty Step](../spells/level-2/misty-step.md), though this will break your invisibility. |
| [Murderous Retort](../features/actions/murderous-retort-sarevok.md) |  | Immediately strike back at an attacker. If [Deathbringer's Legacy](../conditions/deathbringers-legacy-condition-sarevok.md) is active, use [Deathbringer's Assault](../features/actions/deathbringer-assault-sarevok.md) instead. |
| [Murderous Retort](../features/actions/murderous-retort-orin.md) |  | Immediately strike back at an attacker. If [Deathbringer's Legacy](../conditions/deathbringers-legacy-condition-orin.md) is active, use [Deathbringer's Assault](../features/actions/deathbringer-assault-orin.md) instead. |
| [Opportunity Attack](../features/passive/opportunity-attack.md) | Reaction | Attack an enemy moving out of your reach. |
| [Pacify](../features/actions/pacify.md) |  | Inflict [Ptarian Pacifism](../conditions/ptarian-pacifism.md) on an attacker after being hit. |
| [Paralysing Critical](../features/passive/paralysing-critical.md) |  | Once per [Long Rest](resting.md), when scoring a [Critical Hit](critical-hit.md) on a humanoid, you can [Paralyse](../conditions/paralysed.md) the target for 2 turns. |
| [Polearm Master: Opportunity Attack](../features/passive/polearm-master-opportunity-attack.md) | Reaction | Make an [Opportunity Attack](../features/passive/opportunity-attack.md) whenever a creature enters your reach. |
| [Portent Die](../features/actions/portent-die.md) |  | Change the die of a nearby [Attack Roll](attacks.md) or [Saving Throw](saving-throws.md) to the portent die. |
| [Projected Ward](../features/passive/projected-ward.md) | Reaction | When a nearby ally takes damage, you can use your Arcane Ward to reduce the damage equal to its charges and then lose 1 charge. |
| [Protection](../features/passive/protection.md) | Reaction | When you have a shield, impose [Disadvantage](advantage.md) on an attack against your allies when you are within 1.5 m (5 ft). You must be able to see the attacker. |
| [Psionic Backlash](../features/illithid-powers/psionic-backlash.md) | Reaction | When a nearby enemy casts a spell, you use your reaction to deal 1d4 [Psychic](damage-types/psychic.md) for every level of that spell. |
| [Psionic Dominance](../features/illithid-powers/psionic-dominance.md) | Reaction | When an enemy within 18 m (60 ft) targets you with a spell of a Level that is lower than or equal to your [Proficiency Bonus](proficiency.md), you can use your reaction to nullify the spell. |
| [Psionic Visage](../conditions/legendary-action-psionic-visage-condition.md) |  | Summon 3 psychic copies of yourself to protect you. As long as one of those copies remain, you are [Immune](resistances.md) to Bludgeoning, Piercing and Slashing damage, but [Vulnerable](resistances.md) to Psychic damage. |
| [Rakish Sneak Attack](../features/actions/rakish-sneak-attack-reaction.md) |  | Deal extra damage to a foe you have [Advantage](advantage.md) against. You can also use this attack without Advantage if there are no other combatants within 2 m (7 ft) of the target, or if there are no other combatants within 5 m (17 ft) and you have an ally within that range. |
| [Rakish Sneak Attack (Critical Hit)](../features/actions/rakish-sneak-attack-critical-hit.md) |  | Deal extra damage to a foe you have [Advantage](advantage.md) against. You can also use this attack without Advantage if there are no other combatants within 2 m (7 ft) of the target, or if there are no other combatants within 5 m (17 ft) and you have an ally within that range. |
| [Reckless Attack](../features/passive/reckless-attack-passive-feature.md) |  | Gain [Advantage](advantage.md) on [Attack Rolls](attacks.md) until the end of your turn, but enemies also have Advantage against you. |
| [Redirect Attack](../features/passive/redirect-attack.md) | Reaction + Ki Point | When a creature misses you with a melee attack, spend 1 [Ki Point](../features/other/ki-point.md) as a [reaction](resources.md) to make an unarmed attack against the attacker. |
| [Right Behind You](../features/actions/right-behind-you.md) | Reaction | When your warlock attacks a target, materialise next to that target. |
| [Ring of Evasion](../features/passive/dextrous-evasion.md) | Reaction | When you make a Dexterity [Saving Throw](saving-throws.md), you can use your reaction to succeed instead. |
| [Riposte](../features/passive/riposte-passive-feature.md) | Reaction + Superiority Die | When a creature misses you with a melee attack, you can retaliate with a powerful [Riposte](../features/actions/riposte.md) that deals an additional 1d8 damage if you are wielding a melee weapon. |
| [Sacrifice Soul](../conditions/legendary-action-soul-sacrifice-condition.md) |  | Offer the soul of a recently killed humanoid to Vlaakith in return for heightened powers. |
| [Sanctuary of Loss](../conditions/legendary-action-sanctuary-of-loss-condition.md) |  | [Shield](../spells/level-1/sanctuary-of-loss.md) yourself or an ally from harm after they are attacked. This protection will wane when the protected creature attacks. Viconia can still use [Heartwrench](../spells/level-4/heartwrench.md) and keep this protection. |
| [Scarab of Protection](../features/passive/necromantic-evasion.md) | Reaction | Once per [Long Rest](resting.md), when you fail a [Saving Throw](saving-throws.md) against necromancy spells or spells cast by undead foes, you can use your [Reaction](resources.md) to succeed instead. |
| [Second Chance](../features/actions/second-chance.md) | Reaction | Once per [Long Rest](resting.md), you can spend a [Reaction](resources.md) to make an [Attack Roll](attacks.md) or [Saving Throw](saving-throws.md) with [Advantage](advantage.md). |
| [Self-Detonation Protocol](../features/passive/failsafe-protocol.md) |  | Initiate a countdown sequence that ends with [Self-Detonation](../features/actions/self-detonation-protocol.md). |
| [Self-Detonation Protocol](../features/passive/failsafe-protocol.md) |  | Initiate a countdown sequence that ends with [Self-Detonation](../features/actions/self-detonation-protocol.md). |
| [Sentinel](../features/passive/sentinel-vengeance.md) | Reaction | When an ally is attacked by a nearby creature, you may strike the attacker. |
| [Shatter Psionic Visage](../conditions/psionic-visages.md) |  | [Detonate](../features/actions/shatter-visage.md) your first psionic visage once struck, shattering the attacker's mind and pushing them back 3. |
| [Shield](../spells/level-1/shield-spell.md) | Reaction + Level 1 Spell Slot | When you are about to be hit by an enemy, increase your [Armour Class](armour-class.md) by 5. You take no damage from [Magic Missile](../spells/level-1/magic-missile.md). |
| [Shield Blow](../features/passive/shield-bash.md) | Reaction | When struck by a melee attack, your attacker must succeed a Dexterity [Saving Throw](saving-throws.md) or fall [Prone](../conditions/prone.md). |
| [Shield Master: Block](../features/passive/shield-master-block.md) | Reaction | Shield yourself from a spell attack: when you fail a Dexterity [Saving Throw](saving-throws.md) on a spell, you only take half damage. When you succeed, you take no damage. |
| [Sneak Attack](../features/actions/sneak-attack-reaction.md) |  | Deal extra damage to a foe you have [Advantage](advantage.md) against. |
| [Sneak Attack (Critical Hit)](../features/actions/sneak-attack-critical-hit.md) |  | Deal extra damage to a foe you have [Advantage](advantage.md) against. |
| [Song of Defence: 1](../features/passive/song-of-defence.md) | Level 1 Spell Slot | Subtract 5 from incoming damage. |
| [Song of Defence: 2](../features/passive/song-of-defence.md) | Level 2 Spell Slot | Subtract 10 from incoming damage. |
| [Song of Defence: 3](../features/passive/song-of-defence.md) | Level 3 Spell Slot | Subtract 15 from incoming damage. |
| [Song of Defence: 4](../features/passive/song-of-defence.md) | Level 4 Spell Slot | Subtract 20 from incoming damage. |
| [Song of Defence: 5](../features/passive/song-of-defence.md) | Level 5 Spell Slot | Subtract 25 from incoming damage. |
| [Song of Defence: 6](../features/passive/song-of-defence.md) | Level 6 Spell Slot | Subtract 30 from incoming damage. |
| [Soul Ascension](../features/actions/soul-ascension-reaction.md) |  | [Ascends](../conditions/hellfire-cambion.md) allied Cambions with a column of writhing souls that deals 6d10 [Necrotic](damage-types/necrotic.md) to any non-fiend caught inside. |
| [Soul Catching Boon](../features/actions/soul-catching-boon.md) |  | Gain +5 bonus on your next [Attack Roll](attacks.md). |
| [Soul Catching Prowess](../features/actions/soul-catching-prowess.md) |  | Gain a +5 bonus on your next [Saving Throw](saving-throws.md). |
| [Spectral Aspect](../features/actions/spectral-aspect.md) |  | Adopt your [Spectral Aspect](../conditions/spectral-aspect-condition.md) after being struck. |
| [Splinter Shadow](../features/actions/splinter-shadow.md) | Reaction | When you are attacked by a melee attack that does not deal Radiant damage, splinter off a piece of yourself to spawn a new version from the shadows. |
| [Storm's Fury](../features/passive/storms-fury-passive-feature.md) | Reaction | When struck by a melee attack, you may deal Lightning damage to the attacker and possibly push them back. |
| [Sublimation](../conditions/legendary-action-sublimation-condition.md) |  | Attempt to turn your enemies into solid gold. |
| [Supreme Githyanki Parry](../features/passive/supreme-githyanki-parry.md) | Reaction | Parry unarmed and weapon attacks to reduce their damage by 20. |
| [Tenacity](../features/passive/tenacity.md) | Reaction | When you miss a melee attack, you deal [Strength](abilities/strength.md) [Modifier](abilities.md) [Bludgeoning](damage-types/bludgeoning.md) damage (minimum of 1) anyway. |
| [The Dead Wastes](../conditions/legendary-action-the-dead-wastes-condition.md) |  | [Open](../spells/level-3/the-dead-wastes.md) a necrotic rift from a new corpse that heals Undead 4d6 [Hit Points](hit-points.md) and deals 4d6 [Necrotic](damage-types/necrotic.md) to living creatures at the start of their turns. |
| [Tides of Chaos](../features/passive/tides-of-chaos.md) | Tides of Chaos Charge | Gain [Advantage](advantage.md) on your next [Attack Roll](attacks.md), [Ability Check](abilities.md), or [Saving Throw](saving-throws.md). Increased chance of [Wild Magic](../features/passive/wild-magic-passive-feature.md) surge afterwards. |
| [Torrential Undeath](../conditions/legendary-action-torrential-undeath-condition.md) |  | Once per turn when you get hit, unleash a barrage of spiritual energy, granting Undead [Guardian Wraiths](../conditions/guardian-wraiths.md) while haunting other creatures with [Wrathful Spirits](../conditions/wrathful-spirits.md). |
| [Touch of Death](../features/actions/touch-of-death.md) | Channel Divinity Charge | When hitting a creature with a melee attack, [Channel Divinity Charges](../features/other/channel-divinity-charge.md) can be used to deal extra [Necrotic](damage-types/necrotic.md) damage. |
| [True Strike Riposte](../features/passive/true-strike-riposte.md) | Reaction | When a creature misses you with a melee attack, you may retaliate and gain [True Strike](../conditions/true-strike-condition.md). |
| [Tu'narath's Embrace](../conditions/legendary-action-tunaraths-embrace-condition.md) |  | Protect an ally that is targeted by an [Incapacitating Condition](../conditions/technical/incapacitated-status-group.md) with an [Embrace](../conditions/tunaraths-embrace-condition.md) that also grants 50 [temporary hit points](hit-points.md). |
| [Tyrannical Branding](../conditions/legendary-action-tyrannical-branding-condition.md) |  | Place a [Tyrant's Curse](../conditions/tyrannical-curse.md) on a target. |
| [Unflinching Protection](../features/passive/unflinching-protection.md) | Reaction | When your ally is about to be hit by a foe, you can use your [Reaction](resources.md) to make it automatically miss. Used once per [Long Rest](resting.md). |
| [Unstable Backlash](../features/passive/unstable-backlash.md) | Reaction | While [Raging](../conditions/rage-condition.md), when you take damage or fail a [Saving Throw](saving-throws.md), you trigger another [Wild Magic effect](../features/tables/wild-magic-table-barbarian.md). This replaces your current Wild Magic effect. |
| [Valiant Attack](../features/actions/valiant-attack.md) | Bardic Inspiration | Add a +1d6 bonus to your [Attack Roll](attacks.md). |
| [Valiant Damage](../features/actions/valiant-damage.md) | Bardic Inspiration | Add an additional +1d6 damage to your weapon attack. |
| [Valiant Defence](../features/actions/valiant-defence.md) | Bardic Inspiration | Add a +1d6 bonus to your [Saving Throw](saving-throws.md) or [Armour Class](armour-class.md). |
| [Vampiric Swarm](../conditions/legendary-action-vampiric-swarm-condition.md) |  | Call forth a swarm of vampire bats whenever a foe approaches you. Targets are pushed backwards and may become [Swarmed](../conditions/swarmed.md). |
| [Vengeful Father](../features/passive/vengeful-father-passive-feature.md) |  | Enter into a [Rage](../conditions/owlbears-rage-tactician.md) after the death of a family member or falling to low Hit Points. Uses [Vengeful Father](../features/actions/vengeful-father.md). |
| [Vengeful Playmate](../conditions/legendary-action-vengeful-playmate-condition.md) |  | [Envelop](../features/actions/vengeful-playmate.md) an area in [The Wasting Quiet](../conditions/the-wasting-quiet-condition.md) after a summoned shadow is destroyed. |
| [Wail of Loss](../features/actions/wail-of-loss.md) |  | Malus Thorm has made all his assistants cast [Wail of Loss](../spells/level-4/wail-of-loss-assistant.md) simultaneously. |
| [War Caster: Opportunity Spell](../features/passive/war-caster-opportunity-spell.md) | Reaction | Cast [Shocking Grasp](../spells/level-0/shocking-grasp.md) at a creature moving out of range. |
| [War God's Blessing](../features/actions/war-gods-blessing.md) | Reaction + Channel Divinity Charge | Grant a nearby ally a +10 bonus to their [Attack Roll](attacks.md). |
| [Warding Flare](../features/passive/warding-flare.md) | Reaction | Impose [Disadvantage](advantage.md) on an attacker, possibly causing their attack to miss. |
| [Withering Cut](../features/passive/withering-cut.md) | Reaction | When you hit a creature with melee weapon, you can spend a reaction to deal additional Necrotic damage equal to your [Proficiency Bonus](proficiency.md). |
| [Wrath of the Storm: Lightning](../features/passive/wrath-of-the-storm.md) | Reaction | If a nearby enemy attacks you, you can retaliate with [Wrath of the Storm: Lightning](../features/actions/wrath-of-the-storm-lightning.md) that deals 2d8 [Lightning](damage-types/lightning.md). |
| [Wrath of the Storm: Thunder](../features/passive/wrath-of-the-storm.md) | Reaction | If a nearby enemy attacks you, you can retaliate with [Wrath of the Storm: Thunder](../features/actions/wrath-of-the-storm-thunder.md) that deals 2d8 [Thunder](damage-types/thunder.md). |

## Bugs

- Reactions to saving throws ignore those for [Staggering](../spells/level-4/staggering-smite.md), [Thunderous](../spells/level-1/thunderous-smite.md), and [Wrathful](../spells/level-1/wrathful-smite.md) Smite and [Topple the Big Folk](../features/actions/topple-the-big-folk.md).
- Most reactions are normally disabled by form-changing conditions such as [Polymorphed](../conditions/polymorphed.md) and [Wild Shape](../features/actions/wild-shape.md) (but not [Disguise Self](../conditions/disguise-self-condition.md) or [Starry Form](../features/passive/starry-form.md)). However, they are erroneously enabled if the creature also has a Disguise or Starry Form condition at the same time.

## Notes and references

1. ↑ Many class features which are implemented as reactions in *Baldur's Gate 3* are not reactions in D&D 5th Edition, which *Baldur's Gate 3* is based on. This change may have been made because reactions were added to the game fairly late in development.
2. ↑ This limitation is inherent to `InterruptContext` flags `OnPostRoll` and `OnPreDamage`. `OnPostRoll` reactions can trigger on `SavingThrow()` calls in passive feature `StatsFunctors` but not their `Conditions`. `OnPostRoll` reactions ignore `SavingThrow()` calls nested within function arguments.
3. ↑ More precisely, only built-in reaction effects are ignored; actions initiated by reactions via `UseSpell()` are not ignored.
4. ↑ 4.0 4.1 4.2 4.3 The associated saving throw is performed by a hidden passive feature.
5. ↑ From the definition of `IsAbleToReact` in `Mods/Shared/Scripts/thoth/helpers/CommonConditions.khn`, `EnableCondition` field data (for polymorph), and the `InterruptWhileInvisible` flag. Reactions may check for both polymorph and `IsAbleToReact`, just one, or neither.

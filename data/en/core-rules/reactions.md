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

Some reactions require the acting creature to expend a [Reaction](resources.md) resource, whereas other reactions do not. Those that do not are generally class features which use the reaction system, such as [Divine Smite](https://bg3.wiki/wiki/Divine_Smite), [Reckless Attack](https://bg3.wiki/wiki/Reckless_Attack), or [Sneak Attack](https://bg3.wiki/wiki/Sneak_Attack).[1]

## The Reactions tab

Reactions are managed for each character through the *Reactions tab*, located on the spellbook page of a character sheet. The tab can also be accessed immediately by pressing on one of the active reactions on the hotbar, or by pressing a hotkey (default: L).

Reactions can be set to be taken automatically, or the game can be set to prompt the player first.

If taking a reaction expends any resources, they are listed under the reaction's name.

## Limitations

A character cannot apply more than one reaction to the same event if any of them prompt for confirmation; the UI prevents selecting more than one reaction per character.

The set of reactions triggered by an event are determined before any of them take effect. This means an attack roll or saving throw that would normally ignore a reaction (e.g., because the roll succeeded and the reaction is a roll bonus from an ally) ignores that reaction even if the roll outcome is changed by another reaction.

Consider these examples:

1. A character in range of an enemy casting a spell has both [Counterspell](https://bg3.wiki/wiki/Counterspell) and [Psionic Backlash](https://bg3.wiki/wiki/Psionic_Backlash) set to prompt for confirmation. Because both trigger on the same spellcasting event and require user input, the game engine forces a choice between them: the character cannot use Counterspell to negate the spell and Psionic Backlash to deal damage for the same event.
2. An ally rolls 16 against a DC 15 saving throw. Because the roll succeeds initially, a reaction that assists failed saves – such as a Wild Magic Sorcerer's [Bend Luck](https://bg3.wiki/wiki/Bend_Luck) – is excluded from the reaction queue. If an enemy Bard then uses [Cutting Words](https://bg3.wiki/wiki/Cutting_Words) to lower the roll to 13, causing a failure, Bend Luck still cannot be used because the set of available reactions was locked before any were resolved.

### Events ignored by reactions

Reactions that trigger on damage or saving throws generally only trigger on the immediate, built-in effects of an action.[2] Damage and saving throws are ignored by the reaction system if they originate from:

- Conditions, including surface and other [area](areas.md) effects (e.g., [Burning](../conditions/burning.md) damage and saves to avoid slipping on ice or to end [Hold Person](https://bg3.wiki/wiki/Hold_Person) early are ignored)
- Explosions from grenades, barrels, or other items, excluding arrows and launched fireworks
- Most reactions that are not attacks or spells (e.g., [Opportunity Attack](../features/passive/opportunity-attack.md) and [Hellish Rebuke](https://bg3.wiki/wiki/Hellish_Rebuke) can trigger reactions, but not [Tenacity](https://bg3.wiki/wiki/Tenacity) damage)[3]
- Passive features (except as noted below)
- Special weapon hit effects ("weapon functors"), such as the save against [Silenced](../conditions/silenced.md) from [Sussur weapons](https://bg3.wiki/wiki/Finish_the_Masterwork_Weapon#Quest_rewards)

[Concentration](concentration.md) saves and [death saves](https://bg3.wiki/wiki/Death_Saving_Throw) are ignored.

Saving throws of passive features are ignored except for the following:

- [Reverberation](https://bg3.wiki/wiki/Reverberation)[4]
- [Oil of Bane](https://bg3.wiki/wiki/Oil_of_Bane) and [Oil of Diminution](https://bg3.wiki/wiki/Oil_of_Diminution) coatings[4]
- [Simple](https://bg3.wiki/wiki/Simple_Toxin), [Serpent Fang](https://bg3.wiki/wiki/Serpent_Fang_Toxin), [Wyvern](https://bg3.wiki/wiki/Wyvern_Toxin), and [Purple Worm](https://bg3.wiki/wiki/Purple_Worm_Toxin) toxin coatings[4]
- Passive features granted by the following equipment:

- [Cindermoth Cloak](https://bg3.wiki/wiki/Cindermoth_Cloak)
- [Clown Hammer](https://bg3.wiki/wiki/Clown_Hammer)
- [Dark Displacement Gloves](https://bg3.wiki/wiki/Dark_Displacement_Gloves)
- [Flawed Helldusk Armour](https://bg3.wiki/wiki/Flawed_Helldusk_Armour)
- [Gontr Mael](https://bg3.wiki/wiki/Gontr_Mael)
- [Ichorous Gloves](https://bg3.wiki/wiki/Ichorous_Gloves)
- [Justiciar's Scimitar](https://bg3.wiki/wiki/Justiciar's_Scimitar)
- [Markoheshkir](https://bg3.wiki/wiki/Markoheshkir) ([Acidic](https://bg3.wiki/wiki/Adrip_with_Kereska's_Acid))
- [Mourning Frost](https://bg3.wiki/wiki/Mourning_Frost)
- [Nature's Snare](https://bg3.wiki/wiki/Nature's_Snare)
- [Poisoner's Gloves](https://bg3.wiki/wiki/Poisoner's_Gloves)

- The following NPC passive features:

- [BOOOAL's Faithful](https://bg3.wiki/wiki/BOOOAL's_Faithful)
- [Caustic Strikes](https://bg3.wiki/wiki/Caustic_Strikes)
- [Dazzling Blows](https://bg3.wiki/wiki/Dazzling_Blows)
- [Fishfolk Faithful](https://bg3.wiki/wiki/Fishfolk_Faithful)
- [Form of Dread](https://bg3.wiki/wiki/Form_of_Dread)[4]
- [Grasp of the Forest](https://bg3.wiki/wiki/Grasp_of_the_Forest)
- [Infectious Madness](https://bg3.wiki/wiki/Infectious_Madness)
- [Infested](https://bg3.wiki/wiki/Infested)
- [Tanglevine Form](https://bg3.wiki/wiki/Tanglevine_Form)

### Preventing reactions

Creatures can be prevented from taking many reactions, even [legendary actions](https://bg3.wiki/wiki/Legendary_actions), by a number of conditions. These include:[5]

- Any [fleeing condition](https://bg3.wiki/wiki/Fleeing_(status_group)) such as [Fearful](../conditions/fearful.md)
- Any [incapacitating condition](https://bg3.wiki/wiki/Incapacitated_(status_group)) such as [Hold Person](https://bg3.wiki/wiki/Hold_Person_(condition))
- Any [invisibility condition](https://bg3.wiki/wiki/SG_Invisible), which prevents all reactions besides [Accursed Spectre](https://bg3.wiki/wiki/Accursed_Spectre_(reaction)), [Blinding Ambush](https://bg3.wiki/wiki/Blinding_Ambush), and [Weird Magic Surge](https://bg3.wiki/wiki/Weird_Magic_Surge)
- Any [polymorph condition](https://bg3.wiki/wiki/Polymorphed_(status_group)) besides [disguises](https://bg3.wiki/wiki/SG_Disguise) and [Starry Forms](https://bg3.wiki/wiki/Starry_Form) *[See: Bugs]*
- Any [restraining condition](https://bg3.wiki/wiki/Restrained_(status_group)) such as [Ensnared](https://bg3.wiki/wiki/Ensnared)
- Any [stunning condition](https://bg3.wiki/wiki/Stunned_(status_group)), namely [Stunned](https://bg3.wiki/wiki/Stunned)
- Any [unconscious condition](https://bg3.wiki/wiki/Unconscious_(status_group)) such as [Prone](../conditions/prone.md)

Other conditions prevent creatures from spending [Reaction](resources.md) resources. These include:

- [Arms of Hadar](https://bg3.wiki/wiki/Arms_of_Hadar_(condition))
- [Dazed](https://bg3.wiki/wiki/Dazed)
- [Shocking Grasp](https://bg3.wiki/wiki/Shocking_Grasp_(condition))
- [Slowed](https://bg3.wiki/wiki/Slowed)
- [Surprised](../conditions/surprised.md)

This latter set of conditions does not prevent affected creatures from taking reactions which do not consume the [Reaction](resources.md) resource. Such reactions notably include [Legendary actions](https://bg3.wiki/wiki/Legendary_actions) performed by bosses in [Honour mode](https://bg3.wiki/wiki/Honour_mode). These actions are triggered like reactions but use a different resource making them unaffected by these conditions.

## List of all reactions

| Reaction | Cost | Effects |
|---|---|---|
| [Absorb Elements](https://bg3.wiki/wiki/Absorb_Elements) | Reaction | Absorb elemental damage once per [Short Rest](https://bg3.wiki/wiki/Short_Rest). Take half damage from the next elemental attack targetting you, and deal an additional 1d6 of that element type on your next attack. |
| [Accursed Spectre](https://bg3.wiki/wiki/Accursed_Spectre_(reaction)) | Reaction | Raise an Accursed Spectre from the soul of a fallen [cursed](https://bg3.wiki/wiki/Hexblade's_Curse_(condition)) target to fight by your side. The size of the fallen creature will determine whether you raise a [Feeble Spectre](https://bg3.wiki/wiki/Feeble_Spectre), [Mundane Spectre](https://bg3.wiki/wiki/Mundane_Spectre), or [Primordial Spectre](https://bg3.wiki/wiki/Primordial_Spectre). |
| [Adamantine Reverberation](https://bg3.wiki/wiki/Legendary_Action:_Adamantine_Reverberation_(condition)) |  | Vibrate after being struck, providing 10 [temporary hit points](https://bg3.wiki/wiki/Temporary_Hit_Points) and doubling your movement speed while the temporary hit points are present. |
| [Armour of Hexes](https://bg3.wiki/wiki/Armour_of_Hexes) | Reaction | When a creature you cursed with [Hexblade's Curse](https://bg3.wiki/wiki/Hexblade's_Curse_(Condition)) attacks you, potentially nullify the attack. This has a 50% chance of succeeding. |
| [Bardic Attack](https://bg3.wiki/wiki/Bardic_Attack) | Bardic Inspiration | Add a +1d6 bonus to your [Attack Roll](attacks.md). |
| [Bardic Defence](https://bg3.wiki/wiki/Bardic_Defence) | Bardic Inspiration | Add a +1d6 bonus to your [Saving Throw](https://bg3.wiki/wiki/Saving_Throw). |
| [Beguiling Rebuke](https://bg3.wiki/wiki/Beguiling_Rebuke_(reaction)) |  | [Beguile](https://bg3.wiki/wiki/Beguiled_(Condition)) your attacker and its nearby allies, possibly preventing them from attacking you again. |
| [Bend Luck](https://bg3.wiki/wiki/Bend_Luck_(passive_feature)) | Reaction + 2 Sorcery Point | When an ally makes an [Attack Roll](attacks.md) or [Saving Throw](https://bg3.wiki/wiki/Saving_Throw), it receives a +1d4 bonus. |
| [Bend Luck](https://bg3.wiki/wiki/Bend_Luck_(passive_feature)) | Reaction + 2 Sorcery Point | When an enemy makes an [Attack Roll](attacks.md) or [Saving Throw](https://bg3.wiki/wiki/Saving_Throw), it receives a -1d4 penalty. |
| [Blinding Ambush](https://bg3.wiki/wiki/Legendary_Action:_Blinding_Ambush_(condition)) |  | Try to [Blind](../conditions/blinded.md) and deal 5d10 [Radiant](https://bg3.wiki/wiki/Radiant) to a [Hunted](https://bg3.wiki/wiki/Hunted) creature when it attacks or casts a spell against you. |
| [Bulwark Rebuke](https://bg3.wiki/wiki/Rebuke_of_the_Mighty) | Reaction | When a creature damages you, deal it 2d4 [Force](https://bg3.wiki/wiki/Force) and possibly knock it [Prone](https://bg3.wiki/wiki/Prone_(Condition)). |
| [Call Consort](https://bg3.wiki/wiki/Legendary_Action:_Call_Consort_(condition)) |  | [Summon your mate](https://bg3.wiki/wiki/Call_Consort) to protect you in battle. |
| [Charm](https://bg3.wiki/wiki/Charm) | Reaction | [Charm](https://bg3.wiki/wiki/Charmed_(condition)) an enemy that attacks you, preventing them from attacking you until their next turn. |
| [Cloud of Jellyfish: Attack](https://bg3.wiki/wiki/Cloud_of_Jellyfish:_Attack) |  | Use your swarm to attack the same target and deal 1d6 [Lightning](../unsorted/lightning.md) damage. |
| [Cloud of Jellyfish: Mighty Shocking Sting](https://bg3.wiki/wiki/Cloud_of_Jellyfish:_Mighty_Shocking_Sting) |  | Use your swarm to [Shock](https://bg3.wiki/wiki/Shocked_(Condition)) and [Disarm](https://bg3.wiki/wiki/Disarmed_(Condition)) your target. |
| [Cloud of Jellyfish: Mighty Teleport](https://bg3.wiki/wiki/Cloud_of_Jellyfish:_Mighty_Teleport) |  | Use your swarm to [Teleport](https://bg3.wiki/wiki/Cloud_of_Jellyfish:_Mighty_Teleport_(class_action)) to a new location within 5 m (17 ft) and gain a temporary +2 bonus to your [Armour Class](armour-class.md). |
| [Cloud of Jellyfish: Shocking Sting](https://bg3.wiki/wiki/Cloud_of_Jellyfish:_Shocking_Sting) |  | Use your swarm [Shock](https://bg3.wiki/wiki/Shocked_(Condition)) your target. |
| [Cloud of Jellyfish: Teleport](https://bg3.wiki/wiki/Cloud_of_Jellyfish:_Teleport) |  | Use your swarm to [Teleport](https://bg3.wiki/wiki/Cloud_of_Jellyfish:_Teleport_(class_action)) you to a new location. |
| [Controlled Chaos](https://bg3.wiki/wiki/Controlled_Chaos) | Reaction | Induce a [Wild Magic Surge](https://bg3.wiki/wiki/Wild_Magic_(passive_feature)) on the nearby spellcaster. |
| [Corpulent Rage](https://bg3.wiki/wiki/Berserk) |  | As your health diminishes, let out a bone-quaking roar that pushes back anyone near you, and go [Berserk](https://bg3.wiki/wiki/Berserk_(Condition)). |
| [Cosmic Omen of Weal: Attack Roll](https://bg3.wiki/wiki/Cosmic_Omen_of_Weal:_Attack_Roll) | Reaction + Cosmic Omen | Add a +1d6 bonus to an [Attack Roll](attacks.md). |
| [Cosmic Omen of Weal: Saving Throw](https://bg3.wiki/wiki/Cosmic_Omen_of_Weal:_Saving_Throw) | Reaction + Cosmic Omen | Add a +1d6 bonus to a [Saving Throw](https://bg3.wiki/wiki/Saving_Throw). |
| [Cosmic Omen of Woe: Attack Roll](https://bg3.wiki/wiki/Cosmic_Omen_of_Woe:_Attack_Roll) | Reaction + Cosmic Omen | Subtract 1d6 from an [Attack Roll](attacks.md). |
| [Cosmic Omen of Woe: Saving Throw](https://bg3.wiki/wiki/Cosmic_Omen_of_Woe:_Saving_Throw) | Reaction + Cosmic Omen | Subtract 1d6 from a [Saving Throw](https://bg3.wiki/wiki/Saving_Throw). |
| [Counterspell](https://bg3.wiki/wiki/Counterspell) | Reaction + Level 3 Spell Slot | Stop a spell from being cast. If it is higher level than the [spell slot](https://bg3.wiki/wiki/Spell_slot) used to Counterspell, you must roll to prevent it. |
| [Cunning Combo](https://bg3.wiki/wiki/Cunning_Combo) | Reaction | "When you shoot a target at close range, you can make an additional melee attack against it as a [Reaction](resources.md). |
| [Curving Shot](https://bg3.wiki/wiki/Curving_Shot) | Bonus Action | Use a [Bonus Action](resources.md) to attack the next closest target with the same attack. |
| [Cutting Words](https://bg3.wiki/wiki/Cutting_Words) | Reaction + Bardic Inspiration | The target receives a -1d6 penalty to [Attack Rolls](attacks.md), [Ability Checks](abilities.md) or damage dealt. |
| [Dampen Elements](https://bg3.wiki/wiki/Dampen_Elements) | Reaction | When you or an ally gets hit with Acid, Cold, Fire, Lightning, or Thunder damage, you can use your reaction to halve the attack's damage. |
| [Defensive Attack](https://bg3.wiki/wiki/Defensive_Attack) |  | At the start of a round, you can reduce the weapon's additional attack bonus by 1 to increase your [Armour Class](armour-class.md) and [Saving Throws](https://bg3.wiki/wiki/Saving_Throw) by 1. |
| [Defensive Duellist](https://bg3.wiki/wiki/Defensive_Duellist) | Reaction | When attacked with a melee attack, add your [Proficiency Bonus](https://bg3.wiki/wiki/Proficiency_Bonus) to your [Armour Class](armour-class.md), possibly causing attacks to miss. |
| [Deflect Missiles](https://bg3.wiki/wiki/Deflect_Missiles) | Reaction | Reduce the damage from a ranged weapon attack by 1d10 + your Dexterity [modifier](https://bg3.wiki/wiki/Modifier) + your monk level.If the damage is reduced to 0, you can use a [Ki Point](https://bg3.wiki/wiki/Ki_Point) to [Deflect the Missile](https://bg3.wiki/wiki/Deflect_Missiles:_Redirect). |
| [Deflect Missiles: Redirect](https://bg3.wiki/wiki/Deflect_Missiles) | Ki Point | Catch a projectile from a ranged weapon attack and shoot it back at your attacker using [Deflect Missiles: Redirect](https://bg3.wiki/wiki/Deflect_Missiles:_Redirect). |
| [Destructive Wrath](https://bg3.wiki/wiki/Destructive_Wrath) | Channel Divinity Charge | When you roll Thunder or Lightning damage, you can use your [Channel Divinity Charge](https://bg3.wiki/wiki/Channel_Divinity_Charge) to deal maximum damage instead. |
| [Divine Allegiance](https://bg3.wiki/wiki/Divine_Allegiance) | Reaction | When an ally within 1.5 m (5 ft) of you takes damage, you can use your [Reaction](resources.md) to magically substitute your own health for your ally's, healing them by 2 × (Paladin level) [Hit Points](hit-points.md) at the cost of taking 2 × (Paladin level) [Radiant](https://bg3.wiki/wiki/Radiant) damage yourself. |
| [Divine Retaliation](https://bg3.wiki/wiki/Divine_Retaliation) |  | Strike back at the enemy that attacked you or your ally. |
| [Divine Smite](https://bg3.wiki/wiki/Divine_Smite_(reaction)) | Level 1 Spell Slot | Your weapon deals an additional 2d8 [Radiant](https://bg3.wiki/wiki/Radiant) damage, increased by 1d8 [Radiant](https://bg3.wiki/wiki/Radiant) damage when attacking [Fiends](https://bg3.wiki/wiki/Fiends) or [Undead](https://bg3.wiki/wiki/Undead). |
| [Divine Smite on Critical Hit](https://bg3.wiki/wiki/Divine_Smite_on_Critical_Hit) | Level 1 Spell Slot | Your weapon deals an additional 4d8 [Radiant](https://bg3.wiki/wiki/Radiant) damage, increased by 2d8 [Radiant](https://bg3.wiki/wiki/Radiant) damage when attacking [Fiends](https://bg3.wiki/wiki/Fiends) or [Undead](https://bg3.wiki/wiki/Undead). |
| [Divine Strike on Critical: Cold](https://bg3.wiki/wiki/Divine_Strike_on_Critical:_Cold) |  | Deal an additional 2d8 [Cold](../unsorted/cold.md). |
| [Divine Strike on Critical: Fire](https://bg3.wiki/wiki/Divine_Strike_on_Critical:_Fire) |  | Deal an additional 2d8 [Fire](../unsorted/fire.md). |
| [Divine Strike on Critical: Lightning](https://bg3.wiki/wiki/Divine_Strike_on_Critical:_Lightning) |  | Deal an additional 2d8 [Lightning](../unsorted/lightning.md). |
| [Divine Strike on Critical: Necrotic](https://bg3.wiki/wiki/Divine_Strike_on_Critical:_Necrotic) |  | Deal an additional 2d8 [Necrotic](https://bg3.wiki/wiki/Necrotic). |
| [Divine Strike on Critical: Poison](https://bg3.wiki/wiki/Divine_Strike_on_Critical:_Poison) |  | Deal an additional 2d8 [Poison](https://bg3.wiki/wiki/Poison). |
| [Divine Strike on Critical: Radiant](https://bg3.wiki/wiki/Divine_Strike_on_Critical:_Radiant) |  | Deal an additional 2d8 [Radiant](https://bg3.wiki/wiki/Radiant). |
| [Divine Strike on Critical: Thunder](https://bg3.wiki/wiki/Divine_Strike_on_Critical:_Thunder) |  | Deal an additional 2d8 [Thunder](https://bg3.wiki/wiki/Thunder). |
| [Divine Strike on Critical: Weapon (Melee)](https://bg3.wiki/wiki/Divine_Strike:_Weapon_(Melee)) |  | Deal an additional 2d8 [Weapon](https://bg3.wiki/wiki/Weapon). |
| [Divine Strike on Critical: Weapon (Ranged)](https://bg3.wiki/wiki/Divine_Strike:_Weapon_(Ranged)) |  | Deal an additional 2d8 [Weapon](https://bg3.wiki/wiki/Weapon). |
| [Divine Strike: Cold](https://bg3.wiki/wiki/Divine_Strike:_Cold) |  | Deal an additional 1d8 [Cold](../unsorted/cold.md). |
| [Divine Strike: Fire](https://bg3.wiki/wiki/Divine_Strike:_Fire) |  | Deal an additional 1d8 [Fire](../unsorted/fire.md). |
| [Divine Strike: Lightning](https://bg3.wiki/wiki/Divine_Strike:_Lightning) |  | Deal an additional 1d8 [Lightning](../unsorted/lightning.md). |
| [Divine Strike: Necrotic](https://bg3.wiki/wiki/Divine_Strike:_Necrotic) |  | Deal an additional 1d8 [Necrotic](https://bg3.wiki/wiki/Necrotic). |
| [Divine Strike: Poison](https://bg3.wiki/wiki/Divine_Strike:_Poison) |  | Deal an additional 1d8 [Poison](https://bg3.wiki/wiki/Poison). |
| [Divine Strike: Radiant](https://bg3.wiki/wiki/Divine_Strike:_Radiant) |  | Deal an additional 1d8 [Radiant](https://bg3.wiki/wiki/Radiant). |
| [Divine Strike: Thunder](https://bg3.wiki/wiki/Divine_Strike:_Thunder) |  | Deal an additional 1d8 [Thunder](https://bg3.wiki/wiki/Thunder). |
| [Divine Strike: Weapon (Melee)](https://bg3.wiki/wiki/Divine_Strike:_Weapon_(Melee)) |  | Deal an additional 1d8 [Weapon](https://bg3.wiki/wiki/Weapon). |
| [Divine Strike: Weapon (Ranged)](https://bg3.wiki/wiki/Divine_Strike:_Weapon_(Ranged)) |  | Deal an additional 1d8 [Weapon](https://bg3.wiki/wiki/Weapon). |
| [Drunkard's Luck](https://bg3.wiki/wiki/Drunkard's_Luck) | 2 Ki Point | When you make an [Ability Check](abilities.md), [Attack Roll](attacks.md), or [Saving Throw](https://bg3.wiki/wiki/Saving_Throw) and have [Disadvantage](https://bg3.wiki/wiki/Disadvantage) on the roll, you can spend 2 [Ki Points](https://bg3.wiki/wiki/Ki_Point) to negate the Disadvantage for that roll. |
| [Elemental Affinity: Resistance](https://bg3.wiki/wiki/Elemental_Affinity:_Resistance) | Sorcery Point | When you cast a spell that deals damage matching your draconic ancestry, you can spend 1 [Sorcery Point](https://bg3.wiki/wiki/Sorcery_Point) to gain [Resistance](https://bg3.wiki/wiki/Resistance) to that damage type. |
| [Elemental Retort](https://bg3.wiki/wiki/Elemental_Retort_(passive_feature)) | Reaction | When attacked, the affected entity can draw on Siphoned magic to cast [Elemental Retort](https://bg3.wiki/wiki/Elemental_Retort). |
| [Entropic Ward](https://bg3.wiki/wiki/Entropic_Ward) | Reaction | Impose [Disadvantage](https://bg3.wiki/wiki/Disadvantage) on an [Attack Roll](attacks.md) against you.If the attack misses, you gain [Advantage](advantage.md) on your next Attack Roll against the attacker for 1 turn. |
| [Executioner](https://bg3.wiki/wiki/Executioner_(condition)) |  | Once per [Long Rest](https://bg3.wiki/wiki/Long_Rest) when you kill a creature, your next [Attack Roll](attacks.md) will be a [Critical Hit](https://bg3.wiki/wiki/Critical_Hit). |
| [Fanatic Retaliation](https://bg3.wiki/wiki/Legendary_Action:_Fanatic_Retaliation_(condition)) |  | Avenge a fallen [Spindleweb Fanatic](https://bg3.wiki/wiki/Spindleweb_Fanatic) with a psionic barrage that can [Silence](../conditions/silenced.md) its killer. |
| [Flurry of Moths: Attack](https://bg3.wiki/wiki/Flurry_of_Moths:_Attack) |  | Use your swarm to attack the same target and deal 1d6 [Psychic](https://bg3.wiki/wiki/Psychic) damage. |
| [Flurry of Moths: Blinding Swarm](https://bg3.wiki/wiki/Flurry_of_Moths:_Blinding_Swarm) |  | Use your swarm to [Blind](https://bg3.wiki/wiki/Blinded_(Condition)) your target. |
| [Flurry of Moths: Mighty Blinding Swarm](https://bg3.wiki/wiki/Flurry_of_Moths:_Mighty_Blinding_Swarm) |  | Use your swarm to [Blind](https://bg3.wiki/wiki/Blinded_(Condition)) and [Slow](https://bg3.wiki/wiki/Slowed_(Condition)) your target. |
| [Flurry of Moths: Mighty Teleport](https://bg3.wiki/wiki/Flurry_of_Moths:_Mighty_Teleport) |  | Use your swarm to [Teleport](https://bg3.wiki/wiki/Flurry_of_Moths:_Mighty_Teleport_(class_action)) you to a new location within 5 m (17 ft) and gain a temporary +2 bonus to your [Armour Class](armour-class.md). |
| [Flurry of Moths: Teleport](https://bg3.wiki/wiki/Flurry_of_Moths:_Teleport) |  | Use your swarm to [Teleport](https://bg3.wiki/wiki/Flurry_of_Moths:_Teleport_(class_action)) you to a new location. |
| [Fungal Infestation](https://bg3.wiki/wiki/Fungal_Infestation_(reaction)) | Reaction + Fungal Infestation Charge | When an enemy dies, turn their corpse into a mildewed, mould-encrusted zombie. |
| [Galvanise](https://bg3.wiki/wiki/Legendary_Action:_Devoted_Galvanism_(condition)) |  | [Bestow](https://bg3.wiki/wiki/Galvanise) all minions within 5 m (17 ft) with an [Action Surge](https://bg3.wiki/wiki/Action_Surge_(condition)) when an enemy targets one of its allies with a spell or ability. |
| [Gaze of the Dead](https://bg3.wiki/wiki/Legendary_Action:_Gaze_of_the_Dead_(condition)) |  | Cast your empty eyes towards a creature and [Frighten](../conditions/frightened.md) it. |
| [Giant Killer](https://bg3.wiki/wiki/Giant_Killer) | Reaction | If a Large or bigger creature attacks you, you can retaliate with a melee attack. |
| [Githyanki Parry](https://bg3.wiki/wiki/Githyanki_Parry) | Reaction | Parry unarmed and weapon attacks to reduce their damage by 10. |
| [Gossamer Tomb](https://bg3.wiki/wiki/Legendary_Action:_Gossamer_Tomb_(condition)) |  | [Entomb](https://bg3.wiki/wiki/Gossamer_Tomb) a creature that attacks your offspring with an [Infested](https://bg3.wiki/wiki/Infested_(Ettercap)) glob of web. |
| [Greater Kushigo Counter](https://bg3.wiki/wiki/Greater_Kushigo_Counter) | Reaction | The wearer can use their reaction to make an unarmed strike against any attacker that misses. |
| [Guided Strike](https://bg3.wiki/wiki/Guided_Strike) | Channel Divinity Charge | Gain a +10 bonus to your [Attack Roll](attacks.md). |
| [Heart of the Storm: Lightning](https://bg3.wiki/wiki/Heart_of_the_Storm) |  | When you cast a spell of Level 1 or higher that deals [Lightning](../unsorted/lightning.md) damage, you cause a small, local storm. All enemies within 6 m (20 ft) take (Sorcerer level / 2) [Lightning](../unsorted/lightning.md). |
| [Heart of the Storm: Thunder](https://bg3.wiki/wiki/Heart_of_the_Storm) |  | When you cast a spell of Level 1 or higher that deals [Thunder](https://bg3.wiki/wiki/Thunder) damage, you cause a small, local storm. All enemies within 6 m (20 ft) take (Sorcerer level / 2) [Thunder](https://bg3.wiki/wiki/Thunder). |
| [Heartwrench](https://bg3.wiki/wiki/Legendary_Action:_Heartwrench_(condition)) |  | [Rend](https://bg3.wiki/wiki/Heartwrench) a target with a psychic barrage after you or an ally is struck by a [Heartform Mapped](https://bg3.wiki/wiki/Heartform_Mapped) creature. |
| [Hellish Rebuke](https://bg3.wiki/wiki/Hellish_Rebuke) | Reaction + Level 1 Spell Slot | React to your next attacker with flames that deal 2d10 [Fire](../unsorted/fire.md). |
| [Hordestrike](https://bg3.wiki/wiki/Legendary_Action:_Hordestrike_(condition)) |  | Launch a spectral hammer that inflicts [Bane](https://bg3.wiki/wiki/Bane_(condition)) and deals 4d8 [Force](https://bg3.wiki/wiki/Force) when your minions attack on your command. |
| [Illusory Self](https://bg3.wiki/wiki/Illusory_Self) | Reaction | Interpose an illusory duplicate of yourself between you and an attacker's strike, making them miss their attack. |
| [Improved Warding Flare](https://bg3.wiki/wiki/Improved_Warding_Flare) | Reaction | Impose [Disadvantage](https://bg3.wiki/wiki/Disadvantage) on an ally's attacker, possibly causing their attack to miss. |
| [Indomitable](https://bg3.wiki/wiki/Indomitable) |  | Whenever you fail a [Saving Throw](https://bg3.wiki/wiki/Saving_Throw), you can roll again, using the new result instead. |
| [Infernal Resistance](https://bg3.wiki/wiki/Infernal_Resistance) | Reaction | Once per [Long Rest](https://bg3.wiki/wiki/Long_Rest), when you fail a [Saving Throw](https://bg3.wiki/wiki/Saving_Throw), you may succeed instead. |
| [Instinctive Charm](https://bg3.wiki/wiki/Instinctive_Charm) | Reaction | [Charm](https://bg3.wiki/wiki/Charmed_(Condition)) an enemy attacking you. They will attack a new target if possible. |
| [Interposing Protector](https://bg3.wiki/wiki/Interposing_Protector) | Reaction | Strike back with [Selûne's Ire](https://bg3.wiki/wiki/Sel%C3%BBne's_Ire_(spell)) at an attacker with holy righteousness. |
| [Kushigo Counter](https://bg3.wiki/wiki/Kushigo_Counter) | Reaction | While [Patient Defence](https://bg3.wiki/wiki/Patient_Defence_(Condition)) is active: the wearer can use their reaction to make an unarmed strike against any attacker that misses. |
| [Leaping Static](https://bg3.wiki/wiki/Legendary_Action:_Leaping_Static_(condition)) |  | Strike an attacker with lightning, dealing 3d8 [Lightning](../unsorted/lightning.md). Three more bolts will leap from the target, electrifying as many as three other characters within 18 m (60 ft). |
| [Legendary Resistance](https://bg3.wiki/wiki/Legendary_Resistance) |  | Increase your [Saving Throw](https://bg3.wiki/wiki/Saving_Throw) result by 10. |
| [Legendary Resistance](https://bg3.wiki/wiki/Legendary_Resistance:_Incapacitation) |  | Increase your crowd control [Saving Throw](https://bg3.wiki/wiki/Saving_Throw) result by 10. |
| [Legion of Bees: Attack](https://bg3.wiki/wiki/Legion_of_Bees:_Attack) |  | Use your swarm to attack the same target and deal 1d6 [Piercing](https://bg3.wiki/wiki/Piercing) damage. |
| [Legion of Bees: Knockback](https://bg3.wiki/wiki/Legion_of_Bees:_Knockback) |  | Use your swarm to push your target back 5 m (17 ft) |
| [Legion of Bees: Mighty Knockback](https://bg3.wiki/wiki/Legion_of_Bees:_Mighty_Knockback) |  | Use your swarm to push your target back 5 m (17 ft) and knock them [Prone](https://bg3.wiki/wiki/Prone_(Condition)). |
| [Legion of Bees: Mighty Teleport](https://bg3.wiki/wiki/Legion_of_Bees:_Mighty_Teleport) |  | Use your swarm to [Teleport](https://bg3.wiki/wiki/Legion_of_Bees:_Mighty_Teleport_(class_action)) you to a new location. |
| [Legion of Bees: Teleport](https://bg3.wiki/wiki/Legion_of_Bees:_Teleport) |  | Use your swarm to [Teleport](https://bg3.wiki/wiki/Legion_of_Bees:_Teleport_(class_action)) you to a new location. |
| [Luck of the Far Realms](https://bg3.wiki/wiki/Luck_of_the_Far_Realms) | Reaction | When you make a successful [Attack Roll](attacks.md) against a foe, you can change that hit into a [Critical Hit](https://bg3.wiki/wiki/Critical_Hit). |
| [Lucky: Reroll Attacker's Die](https://bg3.wiki/wiki/Lucky:_Reroll_Attacker's_Die) | Luck Point | Spend a [Luck Point](https://bg3.wiki/wiki/Luck_Point) to force a creature to reroll its [Attack Roll](attacks.md). |
| [Lucky: Reroll with Advantage](https://bg3.wiki/wiki/Lucky:_Reroll_with_Advantage) | Luck Point | Spend a [Luck Point](https://bg3.wiki/wiki/Luck_Point) to gain [Advantage](advantage.md) on your [Attack Roll](attacks.md) or [Saving Throw](https://bg3.wiki/wiki/Saving_Throw). |
| [Mage Slayer](https://bg3.wiki/wiki/Mage_Slayer:_Attack_Caster) | Reaction | Attack an enemy as a [Reaction](resources.md) if they cast a spell near you. |
| [Mind-Claw of Tu'narath](https://bg3.wiki/wiki/Mind-Claws_Available) |  | Summon a vestigal echo of Vlaakith's ire as a wicked psionic blade. |
| [Mindsteal Link](https://bg3.wiki/wiki/Legendary_Action:_Mind-Claw_of_Tu'narath) |  | Cast [Mindsteal Link](https://bg3.wiki/wiki/Mindsteal_Link) on a target of the Mind-Claw of Tu'narath. |
| [Missile Snaring](https://bg3.wiki/wiki/Missile_Snaring) | Reaction | Reduce damage from a ranged weapon by 1d10 + your Dexterity [Modifier](abilities.md). |
| [Misty Escape](https://bg3.wiki/wiki/Misty_Escape) | Reaction | Upon taking damage, become [Invisible](https://bg3.wiki/wiki/Invisible_(Misty_Escape)_(Condition)). On your next turn, you can cast [Misty Step](https://bg3.wiki/wiki/Misty_Step), though this will break your invisibility. |
| [Murderous Retort](https://bg3.wiki/wiki/Murderous_Retort_(Sarevok)) |  | Immediately strike back at an attacker. If [Deathbringer's Legacy](https://bg3.wiki/wiki/Deathbringer's_Legacy_(condition,_Sarevok)) is active, use [Deathbringer's Assault](https://bg3.wiki/wiki/Deathbringer_Assault_(Sarevok)) instead. |
| [Murderous Retort](https://bg3.wiki/wiki/Murderous_Retort_(Orin)) |  | Immediately strike back at an attacker. If [Deathbringer's Legacy](https://bg3.wiki/wiki/Deathbringer's_Legacy_(condition,_Orin)) is active, use [Deathbringer's Assault](https://bg3.wiki/wiki/Deathbringer_Assault_(Orin)) instead. |
| [Opportunity Attack](../features/passive/opportunity-attack.md) | Reaction | Attack an enemy moving out of your reach. |
| [Pacify](https://bg3.wiki/wiki/Pacify) |  | Inflict [Ptarian Pacifism](https://bg3.wiki/wiki/Ptarian_Pacifism_(Condition)) on an attacker after being hit. |
| [Paralysing Critical](https://bg3.wiki/wiki/Paralysing_Critical) |  | Once per [Long Rest](https://bg3.wiki/wiki/Long_Rest), when scoring a [Critical Hit](https://bg3.wiki/wiki/Critical_Hit) on a humanoid, you can [Paralyse](https://bg3.wiki/wiki/Paralysed_(Condition)) the target for 2 turns. |
| [Polearm Master: Opportunity Attack](https://bg3.wiki/wiki/Polearm_Master:_Opportunity_Attack) | Reaction | Make an [Opportunity Attack](../features/passive/opportunity-attack.md) whenever a creature enters your reach. |
| [Portent Die](https://bg3.wiki/wiki/Portent_Die) |  | Change the die of a nearby [Attack Roll](attacks.md) or [Saving Throw](https://bg3.wiki/wiki/Saving_Throw) to the portent die. |
| [Projected Ward](https://bg3.wiki/wiki/Projected_Ward) | Reaction | When a nearby ally takes damage, you can use your Arcane Ward to reduce the damage equal to its charges and then lose 1 charge. |
| [Protection](https://bg3.wiki/wiki/Protection) | Reaction | When you have a shield, impose [Disadvantage](https://bg3.wiki/wiki/Disadvantage) on an attack against your allies when you are within 1.5 m (5 ft). You must be able to see the attacker. |
| [Psionic Backlash](https://bg3.wiki/wiki/Psionic_Backlash) | Reaction | When a nearby enemy casts a spell, you use your reaction to deal 1d4 [Psychic](https://bg3.wiki/wiki/Psychic) for every level of that spell. |
| [Psionic Dominance](https://bg3.wiki/wiki/Psionic_Dominance) | Reaction | When an enemy within 18 m (60 ft) targets you with a spell of a Level that is lower than or equal to your [Proficiency Bonus](https://bg3.wiki/wiki/Proficiency_Bonus), you can use your reaction to nullify the spell. |
| [Psionic Visage](https://bg3.wiki/wiki/Legendary_Action:_Psionic_Visage_(condition)) |  | Summon 3 psychic copies of yourself to protect you. As long as one of those copies remain, you are [Immune](https://bg3.wiki/wiki/Immune) to Bludgeoning, Piercing and Slashing damage, but [Vulnerable](https://bg3.wiki/wiki/Vulnerable) to Psychic damage. |
| [Rakish Sneak Attack](https://bg3.wiki/wiki/Rakish_Sneak_Attack_(reaction)) |  | Deal extra damage to a foe you have [Advantage](advantage.md) against. You can also use this attack without Advantage if there are no other combatants within 2 m (7 ft) of the target, or if there are no other combatants within 5 m (17 ft) and you have an ally within that range. |
| [Rakish Sneak Attack (Critical Hit)](https://bg3.wiki/wiki/Rakish_Sneak_Attack_(Critical_Hit)) |  | Deal extra damage to a foe you have [Advantage](advantage.md) against. You can also use this attack without Advantage if there are no other combatants within 2 m (7 ft) of the target, or if there are no other combatants within 5 m (17 ft) and you have an ally within that range. |
| [Reckless Attack](https://bg3.wiki/wiki/Reckless_Attack_(passive_feature)) |  | Gain [Advantage](advantage.md) on [Attack Rolls](attacks.md) until the end of your turn, but enemies also have Advantage against you. |
| [Redirect Attack](https://bg3.wiki/wiki/Redirect_Attack) | Reaction + Ki Point | When a creature misses you with a melee attack, spend 1 [Ki Point](https://bg3.wiki/wiki/Ki_Point) as a [reaction](https://bg3.wiki/wiki/Reaction) to make an unarmed attack against the attacker. |
| [Right Behind You](https://bg3.wiki/wiki/Right_Behind_You) | Reaction | When your warlock attacks a target, materialise next to that target. |
| [Ring of Evasion](https://bg3.wiki/wiki/Dextrous_Evasion) | Reaction | When you make a Dexterity [Saving Throw](https://bg3.wiki/wiki/Saving_Throw), you can use your reaction to succeed instead. |
| [Riposte](https://bg3.wiki/wiki/Riposte_(passive_feature)) | Reaction + Superiority Die | When a creature misses you with a melee attack, you can retaliate with a powerful [Riposte](https://bg3.wiki/wiki/Riposte) that deals an additional 1d8 damage if you are wielding a melee weapon. |
| [Sacrifice Soul](https://bg3.wiki/wiki/Legendary_Action:_Soul_Sacrifice_(condition)) |  | Offer the soul of a recently killed humanoid to Vlaakith in return for heightened powers. |
| [Sanctuary of Loss](https://bg3.wiki/wiki/Legendary_Action:_Sanctuary_of_Loss_(condition)) |  | [Shield](https://bg3.wiki/wiki/Sanctuary_of_Loss) yourself or an ally from harm after they are attacked. This protection will wane when the protected creature attacks. Viconia can still use [Heartwrench](https://bg3.wiki/wiki/Heartwrench) and keep this protection. |
| [Scarab of Protection](https://bg3.wiki/wiki/Necromantic_Evasion) | Reaction | Once per [Long Rest](https://bg3.wiki/wiki/Long_Rest), when you fail a [Saving Throw](https://bg3.wiki/wiki/Saving_Throw) against necromancy spells or spells cast by undead foes, you can use your [Reaction](resources.md) to succeed instead. |
| [Second Chance](https://bg3.wiki/wiki/Second_Chance) | Reaction | Once per [Long Rest](https://bg3.wiki/wiki/Long_Rest), you can spend a [Reaction](resources.md) to make an [Attack Roll](attacks.md) or [Saving Throw](https://bg3.wiki/wiki/Saving_Throw) with [Advantage](advantage.md). |
| [Self-Detonation Protocol](https://bg3.wiki/wiki/Failsafe_Protocol) |  | Initiate a countdown sequence that ends with [Self-Detonation](https://bg3.wiki/wiki/Self-Detonation_Protocol). |
| [Self-Detonation Protocol](https://bg3.wiki/wiki/Failsafe_Protocol) |  | Initiate a countdown sequence that ends with [Self-Detonation](https://bg3.wiki/wiki/Self-Detonation_Protocol). |
| [Sentinel](https://bg3.wiki/wiki/Sentinel:_Vengeance) | Reaction | When an ally is attacked by a nearby creature, you may strike the attacker. |
| [Shatter Psionic Visage](https://bg3.wiki/wiki/Psionic_Visages) |  | [Detonate](https://bg3.wiki/wiki/Shatter_Visage) your first psionic visage once struck, shattering the attacker's mind and pushing them back 3. |
| [Shield](https://bg3.wiki/wiki/Shield_(spell)) | Reaction + Level 1 Spell Slot | When you are about to be hit by an enemy, increase your [Armour Class](armour-class.md) by 5. You take no damage from [Magic Missile](../spells/level-1/magic-missile.md). |
| [Shield Blow](https://bg3.wiki/wiki/Shield_Bash) | Reaction | When struck by a melee attack, your attacker must succeed a Dexterity [Saving Throw](https://bg3.wiki/wiki/Saving_Throw) or fall [Prone](https://bg3.wiki/wiki/Prone_(condition)). |
| [Shield Master: Block](https://bg3.wiki/wiki/Shield_Master:_Block) | Reaction | Shield yourself from a spell attack: when you fail a Dexterity [Saving Throw](https://bg3.wiki/wiki/Saving_Throw) on a spell, you only take half damage. When you succeed, you take no damage. |
| [Sneak Attack](https://bg3.wiki/wiki/Sneak_Attack_(reaction)) |  | Deal extra damage to a foe you have [Advantage](advantage.md) against. |
| [Sneak Attack (Critical Hit)](https://bg3.wiki/wiki/Sneak_Attack_(Critical_Hit)) |  | Deal extra damage to a foe you have [Advantage](advantage.md) against. |
| [Song of Defence: 1](https://bg3.wiki/wiki/Song_of_Defence) | Level 1 Spell Slot | Subtract 5 from incoming damage. |
| [Song of Defence: 2](https://bg3.wiki/wiki/Song_of_Defence) | Level 2 Spell Slot | Subtract 10 from incoming damage. |
| [Song of Defence: 3](https://bg3.wiki/wiki/Song_of_Defence) | Level 3 Spell Slot | Subtract 15 from incoming damage. |
| [Song of Defence: 4](https://bg3.wiki/wiki/Song_of_Defence) | Level 4 Spell Slot | Subtract 20 from incoming damage. |
| [Song of Defence: 5](https://bg3.wiki/wiki/Song_of_Defence) | Level 5 Spell Slot | Subtract 25 from incoming damage. |
| [Song of Defence: 6](https://bg3.wiki/wiki/Song_of_Defence) | Level 6 Spell Slot | Subtract 30 from incoming damage. |
| [Soul Ascension](https://bg3.wiki/wiki/Soul_Ascension_(reaction)) |  | [Ascends](https://bg3.wiki/wiki/Hellfire_Cambion_(Condition)) allied Cambions with a column of writhing souls that deals 6d10 [Necrotic](https://bg3.wiki/wiki/Necrotic) to any non-fiend caught inside. |
| [Soul Catching Boon](https://bg3.wiki/wiki/Soul_Catching_Boon) |  | Gain +5 bonus on your next [Attack Roll](attacks.md). |
| [Soul Catching Prowess](https://bg3.wiki/wiki/Soul_Catching_Prowess) |  | Gain a +5 bonus on your next [Saving Throw](https://bg3.wiki/wiki/Saving_Throw). |
| [Spectral Aspect](https://bg3.wiki/wiki/Spectral_Aspect) |  | Adopt your [Spectral Aspect](https://bg3.wiki/wiki/Spectral_Aspect_(Condition)) after being struck. |
| [Splinter Shadow](https://bg3.wiki/wiki/Splinter_Shadow) | Reaction | When you are attacked by a melee attack that does not deal Radiant damage, splinter off a piece of yourself to spawn a new version from the shadows. |
| [Storm's Fury](https://bg3.wiki/wiki/Storm's_Fury_(passive_feature)) | Reaction | When struck by a melee attack, you may deal Lightning damage to the attacker and possibly push them back. |
| [Sublimation](https://bg3.wiki/wiki/Legendary_Action:_Sublimation_(condition)) |  | Attempt to turn your enemies into solid gold. |
| [Supreme Githyanki Parry](https://bg3.wiki/wiki/Supreme_Githyanki_Parry) | Reaction | Parry unarmed and weapon attacks to reduce their damage by 20. |
| [Tenacity](https://bg3.wiki/wiki/Tenacity) | Reaction | When you miss a melee attack, you deal [Strength](abilities/strength.md) [Modifier](https://bg3.wiki/wiki/Modifier) [Bludgeoning](https://bg3.wiki/wiki/Bludgeoning) damage (minimum of 1) anyway. |
| [The Dead Wastes](https://bg3.wiki/wiki/Legendary_Action:_The_Dead_Wastes_(condition)) |  | [Open](https://bg3.wiki/wiki/The_Dead_Wastes) a necrotic rift from a new corpse that heals Undead 4d6 [Hit Points](hit-points.md) and deals 4d6 [Necrotic](https://bg3.wiki/wiki/Necrotic) to living creatures at the start of their turns. |
| [Tides of Chaos](https://bg3.wiki/wiki/Tides_of_Chaos) | Tides of Chaos Charge | Gain [Advantage](advantage.md) on your next [Attack Roll](attacks.md), [Ability Check](abilities.md), or [Saving Throw](https://bg3.wiki/wiki/Saving_Throw). Increased chance of [Wild Magic](https://bg3.wiki/wiki/Wild_Magic_(passive_feature)) surge afterwards. |
| [Torrential Undeath](https://bg3.wiki/wiki/Legendary_Action:_Torrential_Undeath_(condition)) |  | Once per turn when you get hit, unleash a barrage of spiritual energy, granting Undead [Guardian Wraiths](https://bg3.wiki/wiki/Guardian_Wraiths) while haunting other creatures with [Wrathful Spirits](https://bg3.wiki/wiki/Wrathful_Spirits). |
| [Touch of Death](https://bg3.wiki/wiki/Touch_of_Death) | Channel Divinity Charge | When hitting a creature with a melee attack, [Channel Divinity Charges](https://bg3.wiki/wiki/Channel_Divinity_Charge) can be used to deal extra [Necrotic](https://bg3.wiki/wiki/Necrotic) damage. |
| [True Strike Riposte](https://bg3.wiki/wiki/True_Strike_Riposte) | Reaction | When a creature misses you with a melee attack, you may retaliate and gain [True Strike](https://bg3.wiki/wiki/True_Strike_(Condition)). |
| [Tu'narath's Embrace](https://bg3.wiki/wiki/Legendary_Action:_Tu'narath's_Embrace_(condition)) |  | Protect an ally that is targeted by an [Incapacitating Condition](https://bg3.wiki/wiki/Incapacitated_(status_group)) with an [Embrace](https://bg3.wiki/wiki/Tu'narath's_Embrace_(condition)) that also grants 50 [temporary hit points](https://bg3.wiki/wiki/Temporary_Hit_Points). |
| [Tyrannical Branding](https://bg3.wiki/wiki/Legendary_Action:_Tyrannical_Branding_(condition)) |  | Place a [Tyrant's Curse](https://bg3.wiki/wiki/Tyrannical_Curse) on a target. |
| [Unflinching Protection](https://bg3.wiki/wiki/Unflinching_Protection) | Reaction | When your ally is about to be hit by a foe, you can use your [Reaction](resources.md) to make it automatically miss. Used once per [Long Rest](https://bg3.wiki/wiki/Long_Rest). |
| [Unstable Backlash](https://bg3.wiki/wiki/Unstable_Backlash) | Reaction | While [Raging](https://bg3.wiki/wiki/Rage_(condition)), when you take damage or fail a [Saving Throw](https://bg3.wiki/wiki/Saving_Throw), you trigger another [Wild Magic effect](https://bg3.wiki/wiki/Wild_Magic_table_(barbarian)). This replaces your current Wild Magic effect. |
| [Valiant Attack](https://bg3.wiki/wiki/Valiant_Attack) | Bardic Inspiration | Add a +1d6 bonus to your [Attack Roll](attacks.md). |
| [Valiant Damage](https://bg3.wiki/wiki/Valiant_Damage) | Bardic Inspiration | Add an additional +1d6 damage to your weapon attack. |
| [Valiant Defence](https://bg3.wiki/wiki/Valiant_Defence) | Bardic Inspiration | Add a +1d6 bonus to your [Saving Throw](https://bg3.wiki/wiki/Saving_Throw) or [Armour Class](armour-class.md). |
| [Vampiric Swarm](https://bg3.wiki/wiki/Legendary_Action:_Vampiric_Swarm_(condition)) |  | Call forth a swarm of vampire bats whenever a foe approaches you. Targets are pushed backwards and may become [Swarmed](https://bg3.wiki/wiki/Swarmed_(Condition)). |
| [Vengeful Father](https://bg3.wiki/wiki/Vengeful_Father_(passive_feature)) |  | Enter into a [Rage](https://bg3.wiki/wiki/Owlbear's_Rage_(Tactician)_(Condition)) after the death of a family member or falling to low Hit Points. Uses [Vengeful Father](https://bg3.wiki/wiki/Vengeful_Father). |
| [Vengeful Playmate](https://bg3.wiki/wiki/Legendary_Action:_Vengeful_Playmate_(condition)) |  | [Envelop](https://bg3.wiki/wiki/Vengeful_Playmate) an area in [The Wasting Quiet](https://bg3.wiki/wiki/The_Wasting_Quiet_(condition)) after a summoned shadow is destroyed. |
| [Wail of Loss](https://bg3.wiki/wiki/Wail_of_Loss) |  | Malus Thorm has made all his assistants cast [Wail of Loss](https://bg3.wiki/wiki/Wail_of_Loss_(Assistant)) simultaneously. |
| [War Caster: Opportunity Spell](https://bg3.wiki/wiki/War_Caster:_Opportunity_Spell) | Reaction | Cast [Shocking Grasp](https://bg3.wiki/wiki/Shocking_Grasp) at a creature moving out of range. |
| [War God's Blessing](https://bg3.wiki/wiki/War_God's_Blessing) | Reaction + Channel Divinity Charge | Grant a nearby ally a +10 bonus to their [Attack Roll](attacks.md). |
| [Warding Flare](https://bg3.wiki/wiki/Warding_Flare) | Reaction | Impose [Disadvantage](https://bg3.wiki/wiki/Disadvantage) on an attacker, possibly causing their attack to miss. |
| [Withering Cut](https://bg3.wiki/wiki/Withering_Cut) | Reaction | When you hit a creature with melee weapon, you can spend a reaction to deal additional Necrotic damage equal to your [Proficiency Bonus](https://bg3.wiki/wiki/Proficiency_Bonus). |
| [Wrath of the Storm: Lightning](https://bg3.wiki/wiki/Wrath_of_the_Storm) | Reaction | If a nearby enemy attacks you, you can retaliate with [Wrath of the Storm: Lightning](https://bg3.wiki/wiki/Wrath_of_the_Storm:_Lightning) that deals 2d8 [Lightning](../unsorted/lightning.md). |
| [Wrath of the Storm: Thunder](https://bg3.wiki/wiki/Wrath_of_the_Storm) | Reaction | If a nearby enemy attacks you, you can retaliate with [Wrath of the Storm: Thunder](https://bg3.wiki/wiki/Wrath_of_the_Storm:_Thunder) that deals 2d8 [Thunder](https://bg3.wiki/wiki/Thunder). |

## Bugs

- Reactions to saving throws ignore those for [Staggering](https://bg3.wiki/wiki/Staggering_Smite), [Thunderous](https://bg3.wiki/wiki/Thunderous_Smite), and [Wrathful](https://bg3.wiki/wiki/Wrathful_Smite) Smite and [Topple the Big Folk](https://bg3.wiki/wiki/Topple_the_Big_Folk).
- Most reactions are normally disabled by form-changing conditions such as [Polymorphed](https://bg3.wiki/wiki/Polymorphed) and [Wild Shape](../features/actions/wild-shape.md) (but not [Disguise Self](https://bg3.wiki/wiki/Disguise_Self_(condition)) or [Starry Form](https://bg3.wiki/wiki/Starry_Form)). However, they are erroneously enabled if the creature also has a Disguise or Starry Form condition at the same time.

## Notes and references

1. ↑ Many class features which are implemented as reactions in *Baldur's Gate 3* are not reactions in D&D 5th Edition, which *Baldur's Gate 3* is based on. This change may have been made because reactions were added to the game fairly late in development.
2. ↑ This limitation is inherent to `InterruptContext` flags `OnPostRoll` and `OnPreDamage`. `OnPostRoll` reactions can trigger on `SavingThrow()` calls in passive feature `StatsFunctors` but not their `Conditions`. `OnPostRoll` reactions ignore `SavingThrow()` calls nested within function arguments.
3. ↑ More precisely, only built-in reaction effects are ignored; actions initiated by reactions via `UseSpell()` are not ignored.
4. ↑ 4.0 4.1 4.2 4.3 The associated saving throw is performed by a hidden passive feature.
5. ↑ From the definition of `IsAbleToReact` in `Mods/Shared/Scripts/thoth/helpers/CommonConditions.khn`, `EnableCondition` field data (for polymorph), and the `InterruptWhileInvisible` flag. Reactions may check for both polymorph and `IsAbleToReact`, just one, or neither.

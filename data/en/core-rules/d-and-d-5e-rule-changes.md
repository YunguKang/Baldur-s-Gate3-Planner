---
id: d-and-d-5e-rule-changes
title_en: D&D 5e rule changes
section: core-rules
source_url: https://bg3.wiki/wiki/D&D_5e_rule_changes
source_revision: 439274
source_lastmod: '2026-11-26T21:47:36Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- D&D PnP Ruleset Changes
---

# D&D 5e rule changes

| Rule changes | [Race changes](d-and-d-5e-race-changes.md) | [Class changes](../features/other/d-and-d-5e-class-changes.md) | [Spell changes](d-and-d-5e-spell-changes.md) | [Feat changes](d-and-d-5e-feat-changes.md) |
|---|---|---|---|---|

This page describes any changes that have been made in

Baldur's Gate 3

(BG3) from the original rules of

Dungeons and Dragons 5th Edition 2014

(D&D 5e 2014).

The rule changes described on this and other change-related pages are written with the assumption that the reader understands the relevant D&D 5e rule. These pages do not explain any D&D 5e rules, only the changed or related BG3 rules. These pages also include some BG3 rules and features which are unchanged from D&D 5e to help a tabletop player quickly see which options have changed and which have not without having to do additional research. If the BG3 rule aligns with a rule from the 2024 5e revision or other material from future playtests, it is considered a rule change from D&D 5e.

## Fundamental changes

### Characters

> See also: [D&D 5e class changes](../features/other/d-and-d-5e-class-changes.md) and [D&D 5e race changes](d-and-d-5e-race-changes.md)

- The level cap is 12.
- Characters must use standard point buy. There is no rolling for [ability scores](abilities.md).
- All [races](../races/races.md) have a +2/+1 flexible ability score bonus – similar to the alternate rules from *Tasha's Cauldron of Everything* – though the standard 5e racial ability score bonuses and the +1/+1/+1 options do not exist. [Half-elves](https://bg3.wiki/wiki/Half-elves) and [humans](../races/human.md) have been granted additional features (chiefly, [Civil Militia](../features/passive/civil-militia.md)) to make up for this change.
- Hit points gained on level-up are always fixed values; there is no option to roll a hit die.
- Multiclassing has no ability score requirements.
- Party members can be respecced after meeting [Withers](../creatures/withers.md) early in Act 1 of the game. Party members may respec their [class](https://bg3.wiki/wiki/Class), subclass, [spells](../spells/spells.md), any other class-related choices (e.g. [fighting style](../features/other/fighting-style.md)), ability scores, and [skill](https://bg3.wiki/wiki/Skill) proficiencies gained from class (though not from [background](https://bg3.wiki/wiki/Background)). It is not possible to change a character's [race](https://bg3.wiki/wiki/Race) or background.
  - If an [origin](https://bg3.wiki/wiki/Origin) character or [companion](https://bg3.wiki/wiki/Companion)'s starting class (or subclass) is changed, their unique dialogue and quests will still treat them as a member of their original class. They will still gain the standard class-based dialogue options from their new class.
  - This makes it possible to reach the level cap with one level from each of the 12 available classes, which grants an [achievement](../unsorted/achievements.md) if done without ever respeccing.
- Tool, vehicle, and language proficiencies are not implemented; only proficiencies for weapons, armour, skills, and musical instruments.
  - As such, backgrounds only provide proficiency in two skills.
  - Rather than having proficiencies for individual instruments, there is only a single proficiency for all musical instruments. It is not part of any background, but can be granted by the [bard](../classes/bard.md) class, the [Performer](https://bg3.wiki/wiki/Performer_(feat)) feat, or [a special dialogue interaction](../creatures/alfira.md).
- [Inspiration](inspiration.md) is granted automatically when a character in the active party does or sees certain things associated with their background. For example, if a character has the [Charlatan](../backgrounds/charlatan.md) background, they may gain inspiration if they deceive their way into a fortified enemy position. The entire party cannot collectively have more than four inspiration uses stored up at a time, which can be spent to reroll a failed skill check or saving throw in dialogue.
- Characters can carry a maximum of 40 kg (80 lbs) + 10 kg (20 lbs) per point of Strength. If a character is carrying more than 80% of their maximum [carrying capacity](carrying-capacity.md), they are [Encumbered](../conditions/encumbered.md). Above 93.33% carrying capacity, this becomes [Heavily Encumbered](../conditions/heavily-encumbered.md).

### Death

- Most characters not in the party, including important NPCs, are killed outright when reduced to 0 hit points.
  - They do **not** make death saving throws and **cannot be resurrected**.
  - The exception to this is most children (excluding goblin children), who cannot be killed except in specific story events.[1]
- Party members cannot instantly die from damage: a party member reduced to 0 hit points is [Downed](../conditions/downed.md), regardless of whether the remaining damage exceeds their hit point maximum, with the exception of [wildshaped](../features/actions/wild-shape.md) creatures. There are, however, other ways to instantly die, such as falling into a chasm or various story events.
  - Party members make [death saving throws](death-saving-throw.md) once reduced to 0 hit points.
  - Dead party members can be resurrected using the [Revivify](../spells/level-3/revivify.md) spell, a [Scroll of Revivify](../items/consumables/scroll-of-revivify.md), or by Withers for a fee of 200 gold. There is no time limit on resurrection, and Withers does not require a character's corpse to be intact or present.
  - If a party member takes damage that reduces their Wild Shape form's Hit Points below 0, the remaining damage is applied to their original form. If the remaining damage is also enough to reduce their original form to 0 Hit Points, they die instantly, skipping the usual death saving throws.

### Resting

- The party is limited to two [short rests](https://bg3.wiki/wiki/Short_rest) per [long rest](https://bg3.wiki/wiki/Long_rest). Short rests restore each party member's hit points (including those left at [camp](https://bg3.wiki/wiki/Camp)) by an amount equal to half their maximum HP (rounded down). There is no hit die rolling.
  - The [bard](../classes/bard.md)'s ability [Song of Rest](../features/actions/song-of-rest.md) provides an additional short rest.
- Long rests require [camp supplies](../items/consumables/camp-supplies.md), which are food and drink items that must be looted or purchased. Taking a long rest without sufficient camp supplies results in only partial recovery of spell slots and hit points.

### Dice rolls

- There is a weighted dice setting in the game called [Karmic Dice](https://bg3.wiki/wiki/Karmic_Dice), which is enabled by default.
  - While enabled, the game mitigates bad luck streaks.[2] Some players report that this can make fights feel quicker or more potent, but results can vary.[3]
- Rolling a natural 1 on an ability check always results in failure, even if modifiers alone would exceed the DC. Rolling a natural 20 on a skill check always results in success, even if with modifiers it would not exceed the DC. There are no additional fumble or critical success features besides an automatic failure or pass of the ability check.
- When [saving throws](saving-throws.md) are used in dialogue, rolling a natural 1 or natural 20 always results in failure or success, regardless of the saving throw's DC or the character's modifiers. Regular saving throws do not have critical failures or critical successes when a 1 or 20 is rolled.
  - Death saving throws also do not have critical failures or critical successes. A roll of 1 gives only one fail rather than 2, and a roll of 20 results in a success, rather than restoring 1 HP.

### Combat

- [Initiative](initiative.md) is rolled with a d4 instead of a d20, and is not treated as a Dexterity ability check. Features that grant a bonus to initiative still exist, but most grant a flat bonus to the roll instead of advantage or a bonus based on an [ability score](abilities.md).
  - This makes it more likely that multiple characters on the same side will roll identical or adjacent initiative values, allowing them to exploit the shared initiative feature described below.
  - If two or more player-controlled characters are next to each other in the initiative order, their initiative is shared. These characters can act in any order and can even blend their turns together.
- Combat areas tend to have a large amount of verticality, but are relatively small in horizontal size. This has led to the following mechanical changes:
  - The ranges of many [spells](../spells/spells.md) are reduced (as described on individual spell pages), often to 60ft.
  - The normal range of [ranged weapons](../equipment/weapons/weapons.md) has been reduced to 60ft, except hand crossbows, whose range has been increased to 50 ft.
  - [Darkvision](../features/passive/darkvision.md) is reduced to 40ft, and [Superior Darkvision](../features/passive/superior-darkvision.md) to 80ft.
- Cover mechanics are not implemented, but a line of sight to the target is still required for ranged weapon attacks, [Throw](../features/actions/throw.md) attacks, and projectile spells.
- When a creature at least 10ft above their target makes a ranged attack, they receive a +2 bonus to the attack roll due to [high ground](https://bg3.wiki/wiki/High_ground). When a creature at least 10ft below their target makes a ranged attack, they receive a -2 penalty to the attack roll due to low ground. The [Sharpshooter](https://bg3.wiki/wiki/Sharpshooter) feat removes the low ground penalty.
- Rules for hearing-based detection are not implemented, and NPCs may only detect what they see. If a character [hides](../features/actions/hide.md) while not in any creature's sight cone, they automatically succeed. If they try to hide while in a creature's sight cone, or are already hidden and enter a creature's sight cone, then, depending on the creature's senses (such as Darkvision or [Blindsight](../features/passive/blindsight.md)) and the hider's level of [obscurity](obscurity.md), they may be automatically detected or may roll a [Stealth](skills/stealth.md) check against the creature's passive perception.
- When making a ranged attack with a weapon that has both the [Finesse](../unsorted/finesse.md) and [Thrown](../unsorted/thrown.md) properties, the attack roll uses the attacker's [Strength](abilities/strength.md) modifier, instead of choosing the higher modifier between their Strength and [Dexterity](abilities/dexterity.md) (this is likely unintended and a developer oversight). The damage roll, however, uses the higher of the attacker's Strength or Dexterity modifiers.

### Spellcasting

> See also: [D&D 5e spell changes](d-and-d-5e-spell-changes.md)

- Prepared spellcasters may change their prepared spells at any time out of combat.
  - Some spells with an ongoing effect will end if the caster unprepares them, while others will not. It's not clear whether this inconsistency is intentional.
- Verbal, Somatic, and Material components are ignored. Being [Silenced](../conditions/silenced.md) prevents casting of most spells; however, some spells that do not have verbal components in 5e do ignore this, such as [Ice Knife](../spells/level-1/ice-knife.md).
- Spellcasting focuses are not required for any class. Spellcasters can cast any spell, even with both hands full.
  - While casting [bard](../classes/bard.md) spells, bards will play an equipped [musical instrument](https://bg3.wiki/wiki/Musical_instrument) or whistle if they have none equipped. However, this is merely cosmetic.
- The game does not stop a character from casting a levelled spell with both an action and a bonus action in the same turn.
- All caster classes are capable of ritual casting, and the [Ritual Caster](https://bg3.wiki/wiki/Ritual_Caster) feat instead allows the selection of two ritual spells. Ritual casting does not take any more time than normal casting, but cannot be done in combat.
  - Some spells that are not ritual spells in 5e have become so, such as [Disguise Self](../spells/level-1/disguise-self.md); see [D&D 5e spell changes](d-and-d-5e-spell-changes.md) for more.
- Anyone can cast any [spell scroll](https://bg3.wiki/wiki/Spell_scroll) from any class list, even if they do not have the Spellcasting feature, and there is no [Arcana](skills/arcana.md) check for casting spells of a higher level than a character could normally cast. Wizards are still unable to copy a scroll into their spellbook if the spell is of a level higher than they have spell slots.
- Spell scrolls do not have a fixed DC or attack roll bonus. They use the caster's spellcasting ability (see [spellcasting ability](https://bg3.wiki/wiki/Spellcasting_ability) for how this is determined for multiclass characters and characters without the spellcasting feature).
- A character with at least one level in [wizard](../classes/wizard.md) can [transcribe](transcribing-scrolls.md) scrolls of any level up to which they have spell slots. For example, a character with 1 level in wizard and 2 levels in cleric can learn level 2 wizard spells by transcribing them from scrolls, since their [effective spellcaster level](../spells/spells.md) is 3, granting them level 2 spell slots.
- Cantrips receive their second upgrade at character level 10, rather than level 11.
- Due to the level cap being 12, characters generally do not have access to spells of 7th level or higher (as 7th-level spell slots become available at class level 13).
  - The exceptions are a few spells that can only be used by NPCs that are technically classified as 9th level, and [Power Word Kill](../spells/level-9/power-word-kill.md), which is available as a one-time-use ability if specific choices are made in the story.

### Action economy

- A character can have one ranged weapon set equipped and one melee weapon set equipped and is able to freely switch between them an unlimited number of times per turn. For example, a character can start their turn wielding their melee weapon(s), switch to their bow for free, make a [Ranged Attack](../features/actions/ranged-attack.md), and then switch back to their melee set to allow them to make [Opportunity Attacks](../features/passive/opportunity-attack.md). A character able to make multiple attacks with one action can switch weapons between attacks. Equipping a weapon from the ground, a container, or an inventory costs an action.
- [Shove](../features/actions/shove.md) is not a part of the attack action. It is a bonus action available to all characters. Shove only pushes the target back an amount that depends on the shover's Strength and the target's weight. It usually does not knock a target prone unless they are shoved off a high ledge. (Some creatures are shown falling to the ground when shoved, but this is purely cosmetic as they get up again immediately without spending any movement, and this doesn't apply the [Prone](../conditions/prone.md) condition at any point.)
- [Falling damage](falling-damage.md) is determined by fall height and deals consistent damage based on a percentage of a creature's max HP. It is also guaranteed to cause a creature to go Prone if a fall deals more than 25% of their max HP and will never cause a creature to go prone otherwise.
- Using the [Help](../features/actions/help.md) action on a [Downed](../conditions/downed.md) ally brings them back to 1 hit point. This action can also be used to remove various other harmful conditions, such as [Ensnared](../conditions/ensnared-ensnaring-strike.md), [Enwebbed](../conditions/enwebbed.md), or [Sleeping](../conditions/sleeping.md). It cannot be used to provide an ally advantage on an attack roll or ability check.
- [Jumping](../features/actions/jump.md) is a bonus action which consumes 10ft of movement speed. With a Strength score of 10 or below, a creature can jump 15ft, and this increases by 3ft for every two points in Strength above 10. The jump always consumes 10 feet of movement regardless of the actual distance jumped, effectively increasing the creature's movement speed by up to 20 feet (at 20 Strength). Characters do not roll an [Athletics](skills/athletics.md) check to avoid being hit by an obstacle they are jumping over, or an [Acrobatics](skills/acrobatics.md) check to avoid falling Prone when landing in difficult terrain.
- The Dodge action is not implemented, though the [monk](../classes/monk.md)'s [Patient Defence](../features/actions/patient-defence.md) and the [Battle Master Fighter](../classes/subclasses/battle-master.md)'s [Evasive Footwork](../features/actions/evasive-footwork.md) manoeuvre function similarly.
- Readying an action is not implemented.
- Grappling is not implemented.
- Consuming a [potion](../items/consumables/potions.md) only costs a bonus action. This greatly increases the utility of drinking potions while in combat.
- If a creature [Throws](../features/actions/throw.md) a potion as an action, it will break and affect all targets in a small radius. This applies to many – but not all – types of potions.
- A character can Throw creatures which are more than one size larger. There is a minimum [Strength](abilities/strength.md) required, based on the target's weight, and the thrower must succeed on a contested check using Athletics against the target's passive Athletics or Acrobatics.
  - Contested ability checks have the acting character roll an ability check against a DC of the target's passive skill.
- Bonus action attack options, such as off-hand weapon attacks, do not require a character to first take the Attack action.
  - Exceptions include the attacks gained from the [Polearm Master](https://bg3.wiki/wiki/Polearm_Master) feat and the monk's [Martial Arts: Bonus Unarmed Strike](../features/passive/martial-arts-bonus-unarmed-strike.md), which are not available unless at least one attack was already made on the same turn.
- Donning and doffing armour only takes an action, regardless of armour type, making it feasible during combat.
- A character regains their reaction at the end of their turn, not at the start of it.
- Effects granting restricted extra actions generally lack those restrictions. For example, the extra action given by the [Haste](../spells/level-3/haste.md) spell is not limited to making a single attack and can be used to cast spells.
  - In [Honour Mode](https://bg3.wiki/wiki/Honour_Mode), these features are heavily nerfed and mostly brought in line with their D&D counterparts.

### Deleted/Removed Actions

- There is no Dodge action, though monks retain [Patient Defence](../features/actions/patient-defence.md), which allows them to dodge as a bonus action.
- There is no Ready action (a character cannot ready an action and wait for a target to trigger the action as a Reaction).
- The Help action cannot be used to give allies advantage on a skill check or attack roll. The Help action instead has an entirely different function, which is to heal [Downed](../conditions/downed.md) allies for 1 hit point or remove certain negative conditions.

### Equipment

- [Weapons](../equipment/weapons/weapons.md) are given special [weapon actions](../features/actions/weapon-actions.md) depending on the weapon type. These can only be used if the wielder is proficient with the weapon, and generally can only be used once each per [short rest](https://bg3.wiki/wiki/Short_rest). Some magic weapons have additional weapon actions unique to them.
- When a character is standing on a [surface](https://bg3.wiki/wiki/Surface) such as fire, acid, or poison, most weapons can be [Dipped](../features/actions/dip.md) in the surface as a bonus action. This causes them to deal additional damage of an appropriate type with each attack for a few turns.
- There is no magic item attunement system. All magic items can be equipped immediately, and it is possible to equip one in each equipment slot. There are two slots for [rings](../equipment/other/rings.md).
- Ammunition does not exist for regular weapon attacks. Only [special arrows](../items/consumables/arrows.md) come in finite quantities.
- A character can have a melee weapon set and a ranged weapon set equipped that they can toggle between freely. If a shield is equipped in the melee set but the ranged weapon set is being actively wielded, a creature still benefits from the AC boost the shield provides.
- [Opportunity Attacks](../features/passive/opportunity-attack.md) cannot be used without a melee weapon currently in hand. It is not possible to use a ranged weapon as an improvised weapon or use a melee weapon together with a hand crossbow.
  - Opportunity Attacks seem to be tied directly to the [Threatened](../conditions/threatened.md) condition, which only occurs in the reach of a melee-equipped hostile.
  - Opportunity Attacks can be enabled after making a ranged attack by manually switching back to a melee weapon before ending a character's turn.
- If an enemy moves out of reach of a character wielding two melee weapons who has Dual Wielding toggled on their hotbar, two separate opportunity attacks (one with each weapon) are made as part of the same reaction. The attack animation shows two separate strikes. As with a normal two-weapon attack, the off-hand attack's damage roll lacks the ability score modifier unless the character has the [Two-Weapon Fighting](../features/passive/two-weapon-fighting.md) fighting style or a similar feature.
- Characters other than [monks](../classes/monk.md) can only make [Unarmed Strikes](../features/actions/unarmed-strike.md) when they have no melee weapon equipped. Tabletop D&D generally allows unarmed strikes such as kicks and headbutts while one's hands are full.
- Some [equipment](../equipment/equipment.md), like gloves, boots, or helmets, may require armour proficiency to wear effectively. They don't grant a bonus to armour class, unless they have a magical effect that specifically says so, and a character will only be able to don them effectively with the correct proficiency. These items also count as armour for the purpose of effects that only apply when wearing armour (e.g. [Defence](../features/passive/defence.md) fighting style) or when not wearing armour (e.g. [Unarmoured Defence](../features/passive/unarmoured-defence-barbarian.md)).
- [Heavy armour](https://bg3.wiki/wiki/Heavy_armour) does not have a Strength requirement, and therefore no movement speed penalty.
- [Padded Armour](../equipment/armour/padded-armour.md) does not impose disadvantage on [Stealth](skills/stealth.md) checks, making it mechanically equivalent to [Leather Armour](../equipment/armour/leather-armour.md), though it still weighs less and costs less.
- Starting equipment cannot be selected; it is given based only on a character's starting [class](https://bg3.wiki/wiki/Class), not [background](https://bg3.wiki/wiki/Background).
- Ranged attacks have disadvantage if the target is within 10ft, rather than 5ft.
- Crossbows do not have the loading property restriction. Combined with the homogenisation of ranges, this leads to non-magical crossbows usually being superior to bows.
  - This also allows a character to dual-wield hand crossbows. It does not allow a character to wield a hand crossbow with a shield because the crossbow goes in the ranged set, while the shield goes in the melee set. But, as discussed above, the character gains the AC bonus of a shield equipped on their melee set even while the ranged set is active.
- The [heavy](../unsorted/heavy-weapon-property.md) weapon property was initially included in the game, but it did not apply disadvantage to attack rolls made by small characters, and was subsequently removed from the game in a later update.
- [Extra Reach](../unsorted/extra-reach.md) weapons have an effective range of 2.5m/8.3ft, rather than 10ft.
- Slings, darts, blowguns, lances, nets, and whips are not in the game.
  - The [Sling](../equipment/weapons/sling.md) and [Dart](../equipment/weapons/dart.md) exist in the code, but are inaccessible in normal gameplay. They can be accessed through third-party tools or mods.
- The weights of various pieces of equipment are changed. For example, [Chain Mail](../equipment/armour/chain-mail.md) weighs 36lbs instead of 55lbs.
- Thieves' tools are split into two items: [Thieves' Tools](../items/consumables/thieves-tools.md) for lockpicking and [Trap Disarm Toolkits](../items/consumables/trap-disarm-toolkit.md) for disarming traps. These are consumed on each unsuccessful use. Because there are no tool proficiencies, the [Sleight of Hand](skills/sleight-of-hand.md) skill is used for these checks.
- [Soul Coins](../items/other/soul-coin.md) can be used to power infernal engines (specifically, the one inside [Karlach](../creatures/karlach.md)), but the other uses defined for them in the adventure *Baldur's Gate: Descent into Avernus* – asking questions of the imprisoned soul or siphoning its essence for temporary hit points – are not implemented.

### Conditions

- [Blinded](../conditions/blinded.md): In addition to its regular effects, ranged attacks are limited to a range of 10ft.
- Characters can still be targeted with attacks and spells while [Obscured](https://bg3.wiki/wiki/Obscured), overcoming effects like [Darkness](../spells/level-2/darkness.md) and [Fog Cloud](../spells/level-1/fog-cloud.md), provided the attacker gets close enough (as described above with the Blinded condition). The AI can and will abuse this to get advantage on characters Blinded by these effects or to target AoEs inside the areas.
  - Unlike with most spells in 5e, a spellcaster can target creatures they cannot see with spells.
- The Deafened condition is not implemented.
- [Encumbered](../conditions/encumbered.md): A character becomes encumbered when carrying an amount greater than 80% of their maximum carrying capacity, rather than 5lbs times their Strength. Being encumbered also halves jump distance rather than just reducing speed.
  - [Heavily Encumbered](../conditions/heavily-encumbered.md): A character becomes heavily encumbered when carrying an amount greater than 93.33% of their maximum carrying capacity, rather than 10lbs times their Strength. It also prevents them from being able to climb or jump at all, in addition to its effects in 5e.
- Exhaustion is not implemented.
- [Frightened](../conditions/frightened.md): Creatures which are frightened are unable to move at all, rather than being unable to move toward the source of their fear.
  - [Fearful](../conditions/fearful.md): Identical to Frightened, except instead of being unable to move, the target must run from the source of its fear and cannot take any additional actions.
- [Grappled](../conditions/grappled.md): The only creatures that can grapple are the [Tentacle](../creatures/tentacle.md) and the [Shadow Creeper](../creatures/shadow-creeper.md).
- [Paralysed](../conditions/paralysed.md): Attacks from within 10ft automatically hit and are always critical hits, rather than hits from within 5ft being automatic critical hits.
- [Prone](../conditions/prone.md): Being prone gives disadvantage on [Strength](abilities/strength.md) and [Dexterity](abilities/dexterity.md) [saving throws](saving-throws.md), attacks against a prone creature have [advantage](advantage.md) out to a range of 10ft rather than 5ft, and ranged attacks against a prone creature do not have disadvantage. A creature cannot do anything while prone. Starting their turn while prone will cause a creature to automatically use half their movement to stand up; if a creature becomes prone during their own turn, the turn automatically ends. Becoming Prone will also make a creature stop concentrating on a spell or similar ability that requires concentration.
- [Turned](../conditions/turned.md): Turned creatures will not dodge, as it is not implemented as an action. If a Turned creature cannot move, it will just stay where it is and do nothing.
- [Wet](../conditions/wet.md): This is a new condition that prevents the character from [Burning](../conditions/burning.md) and grants [resistance](https://bg3.wiki/wiki/Resistance) to [fire](../unsorted/fire.md) damage, but also makes the creature [vulnerable](https://bg3.wiki/wiki/Vulnerable) to [lightning](../unsorted/lightning.md) and [cold](../unsorted/cold.md) damage.
- [Threatened](../conditions/threatened.md): Imposes disadvantage to ranged attacks within 10ft of the target, unlike in 5e, where this penalty's range is 5ft.

### Miscellaneous

- The [Great Weapon Fighting](../features/passive/great-weapon-fighting.md) fighting style rerolls all of an attack's damage dice on a 1 or 2, even if they are not part of the weapon's base damage.
- "Lifeberries," a.k.a. [Goodberries](../items/consumables/goodberry-item.md) that have been buffed by [Disciple of Life](../features/passive/disciple-of-life.md) from a [Life Domain Cleric](../classes/subclasses/life-domain.md), do not work in BG3.
- The [Haunted One](../backgrounds/haunted-one.md) background grants proficiency in [Medicine](skills/medicine.md) and [Intimidation](skills/intimidation.md), neither of which is among the four skill options for the 5e version of this background as defined in *Curse of Strahd*.
- If a [background](https://bg3.wiki/wiki/Background) provides proficiency in an already chosen skill, there is no option to select another skill to replace it. Therefore, [wood elf](https://bg3.wiki/wiki/Wood_elf) [Criminals](../backgrounds/criminal.md) and [half-orc](https://bg3.wiki/wiki/Half-orc) [Soldiers](../backgrounds/soldier.md), for example, lose a skill proficiency as [Stealth](skills/stealth.md) and Intimidation are provided by both race and background.

## See also

- [5th Edition (2014) System Reference Document](https://5thsrd.org/)
- [D&D System Reference Document 5.1](https://media.wizards.com/2016/downloads/DND/SRD-OGL_V5.1.pdf)

## Notes

1. ↑ The party does not receive experience for killing or knocking out children. If a child is killed, the game's combat log accurately reflects this, yet (non-goblin) children are still shown running away after the lethal event, and in many cases, they return to the same spot where they were attacked soon after. Children who are [Knocked Out](../conditions/knocked-out.md) remain so until after a long rest.
2. ↑ In Early Access Hotfix 10,[url 1] Larian wrote: "We introduced loaded dice in Patch 4 to try to smooth out the extremes of the dice-rolling bell curve... From now on, loaded dice will only bend RNG in the rolling character's favour. That means you will not be made to miss to make up for a lucky streak of hits. This change also applies to NPC's and enemies." A much-discussed case where enemies hit far more often was tied to a bug that Larian says was fixed before full release.[url 2]
3. ↑ Larian described its use as akin to having a "friendly DM".[url 3]

1. ↑ Larian Studios forum: Jess (2021-04-15). [Hotfix #10 Now Live! PC/Mac v4.1.104.3536 Stadia v4.1.103.0641](https://forums.larian.com/ubbthreads.php?Number=769744&ubb=showflat). Retrieved 2025-11-26. [Archived](https://web.archive.org/web/20250914070510/https://forums.larian.com/ubbthreads.php?ubb=showflat&Number=769744) from the original on 2025-09-14.
2. ↑ PCGamesN: Will Nelson (2023-07-29). [Baldur's Gate 3's rigged dice rolls won't give NPCs 400% extra damage](https://www.pcgamesn.com/baldurs-gate-3/karmic-dice-fix). Retrieved 2025-11-26. [Archived](https://web.archive.org/web/20250913022015/https://www.pcgamesn.com/baldurs-gate-3/karmic-dice-fix) from the original on 2025-09-13.
3. ↑ PC Gamer: Mollie Taylor (2023-08-11). [If you're stuck in the middle of Baldur's Gate 3's karmic dice debate, Larian says you should think of it like 'a friendly DM'](https://www.pcgamer.com/if-youre-stuck-in-the-middle-of-baldurs-gate-3s-karmic-dice-debate-larian-says-you-should-think-of-it-like-a-friendly-dm/). Retrieved 2025-11-26. [Archived](https://web.archive.org/web/20250406095938/https://www.pcgamer.com/if-youre-stuck-in-the-middle-of-baldurs-gate-3s-karmic-dice-debate-larian-says-you-should-think-of-it-like-a-friendly-dm/) from the original on 2025-04-06.

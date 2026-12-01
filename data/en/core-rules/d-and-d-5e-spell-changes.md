---
id: d-and-d-5e-spell-changes
title_en: D&D 5e spell changes
section: core-rules
source_url: https://bg3.wiki/wiki/D&D_5e_spell_changes
source_revision: 447719
source_lastmod: '2026-11-26T22:32:14Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- D&D PnP Ruleset Changes
---

# D&D 5e spell changes

| [Rule changes](d-and-d-5e-rule-changes.md) | [Race changes](d-and-d-5e-race-changes.md) | [Class changes](../features/other/d-and-d-5e-class-changes.md) | Spell changes | [Feat changes](d-and-d-5e-feat-changes.md) |
|---|---|---|---|---|

This page describes any changes that have been made to the rules of certain [spells](../spells/spells.md) in *Baldur's Gate 3* (BG3), from their original specifications in **Dungeons and Dragons 5th Edition 2014** (D&D 5e 2014).

The rule changes described on this and related pages are written with the assumption the reader understands the relevant D&D 5e rule.

These pages do not explain what the D&D 5e rule is, only what the changed or altered BG3 rule is.

These pages also include many BG3 features and abilities which are unchanged from D&D 5e to help a D&D 5e player quickly see which options have changed and which have not, and make decisions without having to do additional research. If the BG3 rule aligns with a rule from the 2024 5e revision or other material from future playtests, it is considered a rule change from D&D 5e.

The changes listed below also ignore differences which are the result of bugs, some of which are quite substantial.

## General

- As with everything else in BG3, spells use British spelling, e.g., [Mage Armour](https://bg3.wiki/wiki/Mage_Armour).
- In the same turn, a character can use both their action and bonus action to cast non-cantrip spells.
  - Example: [Fireball](../spells/level-3/fireball.md) (action) and [Misty Step](https://bg3.wiki/wiki/Misty_Step) (bonus action) can be cast during the same turn.
- No spells have a **somatic component**. A character can cast spells without a free hand, such as while wielding a weapon and wearing a shield.
- All spells have an implicit **verbal component** and cannot be cast while [Silenced](../conditions/silenced.md), unless the spell description specifically mentions it can be cast while Silenced.
  - [Way of the Four Elements](https://bg3.wiki/wiki/Way_of_the_Four_Elements) spells lack verbal components.
- No spells have a **material component**. There are no component pouches or spellcasting foci in the game.
  - To cast spells from the [Bard](../classes/bard.md) spell list, bards either use their equipped musical instrument or whistle. This visually acts as a spellcasting focus.
- All spells have a **casting time** of a single [Action](resources.md), [Bonus Action](resources.md) or [Reaction](resources.md). Some spells which have a longer casting time in D&D 5e have been modified so that they cannot be cast in combat.
  - Spells which involve a weapon attack and cost a bonus action in most cases act like a paladin's [Divine Smite](https://bg3.wiki/wiki/Divine_Smite), in that resources (including the bonus action) are only spent if the attack hits.
  - Ritual spells are always cast as a ritual when cast outside of combat, and ritual casting does not increase the casting time. Some spells which are not ritual spells in 5E have become so (see below).
- Ranges and areas are specified in metres. These can be displayed as an equivalent (rounded) number of feet by setting the relevant game option.
  - This results in some dimensions being slightly larger or smaller. For example, 15 ft cones become 5 m (17 ft) cones, whereas 15 ft spheres and cubes usually become 13 ft (4 m) spheres.
- Combat areas tend to have a large amount of verticality, but are rather small in horizontal size. This has led to many spells having a reduced **range**. All but one ([Dimension Door](https://bg3.wiki/wiki/Dimension_Door)) have a range of at most 60 ft (18 m).
  - Spells with a range of **Touch** have been changed to a range of 5 ft (1.5 m).
- All spell **durations** are either until taking a [Long Rest](https://bg3.wiki/wiki/Long_Rest), or are measured in rounds (up to 10 rounds).
  - Most spells with a duration of more than one minute in D&D 5E have been modified to last until taking a Long Rest.
- [Scrolls](../items/consumables/scrolls.md) can be used by any character, regardless of their class, level or mental ability scores. No ability check is needed to successfully cast a scroll.
  - The attack modifier and save DC for scroll spells cast by a character without a spellcasting feature are determined using [Intelligence](abilities/intelligence.md) for [Fighters](../classes/fighter.md) and [Rogues](../classes/rogue.md), [Wisdom](abilities/wisdom.md) for [Monks](../classes/monk.md), and [Charisma](abilities/charisma.md) for [Barbarians](../classes/barbarian.md).
- A character with at least one level in [Wizard](../classes/wizard.md) can [transcribe](transcribing-scrolls.md) scrolls of any level up to which they have spell slots. For example, a character with 1 level in Wizard and 3 levels in [Cleric](../classes/cleric.md) can learn level 2 wizard spells by transcribing them from scrolls, since their [effective spellcasting level](../spells/spells.md) is 3, granting them [Level 2 Spell Slots](../spells/spells.md).
- Cantrips get their second upgrade when reaching level 10 instead of level 11, e.g., [Fire Bolt](https://bg3.wiki/wiki/Fire_Bolt) deals 3d10 damage by level 10. The only exception is [Booming Blade](https://bg3.wiki/wiki/Booming_Blade), which gets its final upgrade at level 11 instead.
- No spells of 7th level or higher are available, as 7th level spell slots are generally first acquired at class level 13 and BG3's level cap is 12. Similarly, no spells of 6th level list any upcasting benefits.
- Summoning spells such as [Conjure Elemental](https://bg3.wiki/wiki/Conjure_Elemental) or [Animate Dead](https://bg3.wiki/wiki/Animate_Dead) which last more than one minute do not require [Concentration](concentration.md) and last until the next [Long Rest](https://bg3.wiki/wiki/Long_Rest). It is possible for one character to have multiple summons actively out at once, as long as each was summoned from a different spell.
  - Several spells which create mobile effects, such as [Mage Hand](https://bg3.wiki/wiki/Mage_Hand), create summoned creatures. These have their own initiative, ability scores, AC, saving throws, hit points, and actions. As such, they move on their own initiative rather than having to use the caster's actions, and can be defeated in combat.
- [Concentration](concentration.md) on a spell is automatically broken, without a saving throw, if the caster becomes [Prone](../conditions/prone.md) for any reason.
  - The lack of a saving throw for this makes knocking a spellcaster over often a more reliable way of breaking their concentration than damaging them.
- Spells which allow multiple attack rolls against separate targets (such as [Scorching Ray](https://bg3.wiki/wiki/Scorching_Ray), or [Eldritch Blast](../spells/level-0/eldritch-blast.md) at level 5+) require all of the targets to be selected before casting the spell. As clarified in the *Sage Advice Compendium*, in 5E the caster is allowed to target, roll, and resolve each attack separately before choosing the target for the next one.

### Reaction spells

When choosing whether to use a reaction, players have access to more information than they normally would in D&D 5E. For example:

- When choosing whether to use a reaction that can modify the result of an attack roll or impose advantage or disadvantage, the player is told the result of the attack roll, the required roll needed for a hit, and whether the attack roll was a critical hit or miss.
- One can choose to use a reaction that imposes advantage or disadvantage after the check or save is first rolled.
- When choosing whether to use a reaction that can modify the result of another creature's spell, the player is told the name of the spell being cast, whether or not it was upcast, the spell DC, and the result of any saving throw (if applicable).
  - The spell description does not show its upcasted level, but astute observation allows one to work around this if they know the original spell's effect compared with the upcast effect. Example: [Ray of Sickness](https://bg3.wiki/wiki/Ray_of_Sickness) deals 2d8 [Poison](https://bg3.wiki/wiki/Poison) at level 1, but if the spell's description shows it dealing 5d8 [Poison](https://bg3.wiki/wiki/Poison), one can surmise it was upcast to level 4.
  - No [Arcana](skills/arcana.md) check is needed to identify the spell being cast.

## Cantrips

| Spell name | Range and duration changes | Other changes |
|---|---|---|
| [Acid Splash](https://bg3.wiki/wiki/Acid_Splash) | Does not target, instead AoE: 2 m (7 ft) Radius. | - |
| [Blade Ward](https://bg3.wiki/wiki/Blade_Ward) | - | Added to the [Cleric](../classes/cleric.md) spell list. While the spell's description says two turns, it is effectively until the end of the caster's next turn. This is because the spell's duration includes the turn on which it was cast. |
| [Bone Chill](https://bg3.wiki/wiki/Bone_Chill) | - | Renamed (the 5E name is Chill Touch, which is misleading since its range is not touch and it does not deal cold damage). Undead have disadvantage on attacks against any target for a round. Prevents the target from using the [Help](../features/actions/help.md) action to assist a [Downed](../conditions/downed.md) character. |
| [Booming Blade](https://bg3.wiki/wiki/Booming_Blade) | - | Initiates or is used as part of an attack action, so additional attacks can be made before or after casting if the caster has [Extra Attack](https://bg3.wiki/wiki/Extra_Attack). |
| [Dancing Lights](https://bg3.wiki/wiki/Dancing_Lights) | Reduced Range: 18 m (60 ft). Increased AoE: 9 m (30 ft) Radius.Increased Duration: Until [long rest](https://bg3.wiki/wiki/Long_rest) ([Concentration](concentration.md)). | Only creates one light. The entire area is bright light. Cannot be moved by the caster. |
| [Eldritch Blast](../spells/level-0/eldritch-blast.md) | Reduced Range: 18 m (60 ft). | - |
| [Fire Bolt](https://bg3.wiki/wiki/Fire_Bolt) | Reduced Range: 18 m (60 ft). | - |
| [Friends](https://bg3.wiki/wiki/Friends) | - | Caster loses 10 reputation with whomever they cast Friends on when the spell ends in Balanced [difficulty](difficulty.md) and above. This can sometimes be avoided by casting Friends while under effects of [Disguise Self](../spells/level-1/disguise-self.md), except against playable [Origins](../character-creation/origins.md). |
| [Guidance](../spells/level-0/guidance.md) | - | The bonus is automatically applied to all applicable checks until the spell ends. Using it again resets the duration and does not end the spell. It can be (re)cast during conversation without consequence. |
| [Light](https://bg3.wiki/wiki/Light) | Increased Duration: Until [long rest](https://bg3.wiki/wiki/Long_rest). Increased AoE: 7.5 m (25 ft) Radius. | The entire area is bright light. |
| [Mage Hand](https://bg3.wiki/wiki/Mage_Hand) | Increased Range: 18 m (60 ft). Increased Duration: Until [long rest](https://bg3.wiki/wiki/Long_rest) for [Arcane Tricksters](https://bg3.wiki/wiki/Arcane_Trickster). | Can only be cast once per short rest. The hand is a summoned creature which can use the [Shove](../features/actions/shove.md) and [Throw](../features/actions/throw.md) actions. If it is invisible, its invisibility is on the same basis as the spell [Invisibility](https://bg3.wiki/wiki/Invisibility) (albeit with unlimited duration), so for example it becomes visible after it picks a pocket. |
| [Minor Illusion](https://bg3.wiki/wiki/Minor_Illusion) | Increased Range: 18 m (60 ft). | Does not break stealth to cast. The spell is limited to making a distraction which NPCs may move or turn towards to investigate. The illusion is limited only to a cat that meows once. |
| [Poison Spray](https://bg3.wiki/wiki/Poison_Spray) | - | - |
| [Produce Flame](https://bg3.wiki/wiki/Produce_Flame) | Increased Duration: Until [long rest](https://bg3.wiki/wiki/Long_rest). Increased AoE: 9 m (30 ft) Radius. | Added to the [Cleric](../classes/cleric.md) spell list. All of the area is bright light. |
| [Ray of Frost](https://bg3.wiki/wiki/Ray_of_Frost) | - | Can freeze a [Water](https://bg3.wiki/wiki/Water_(surface)) or [Blood](https://bg3.wiki/wiki/Blood_(surface)) surface to become an [Ice](https://bg3.wiki/wiki/Ice) surface. Hitting a target standing on such a surface will also freeze said surface and force everyone standing in it to roll a Dexterity saving throw or be knocked prone. |
| [Resistance](https://bg3.wiki/wiki/Resistance_(cantrip)) | - | The bonus to saving throws is automatically applied to all applicable saving throws until the spell ends. Using it once does not end the spell. Can be used in conversations when a dialogue choice triggers a saving throw. |
| [Sacred Flame](https://bg3.wiki/wiki/Sacred_Flame) | - | - |
| [Shillelagh](../spells/level-0/shillelagh.md) | - | - |
| [Shocking Grasp](https://bg3.wiki/wiki/Shocking_Grasp) | - | Can target objects as well as creatures. |
| [Thaumaturgy](https://bg3.wiki/wiki/Thaumaturgy) | Reduced Range: Self. | Grants advantage on [Intimidation](skills/intimidation.md) and [Performance](skills/performance.md) checks. Can be used during a conversation if an option using one of these skills is selected. |
| [Thorn Whip](https://bg3.wiki/wiki/Thorn_Whip) | - | - |
| [True Strike](https://bg3.wiki/wiki/True_Strike) | Increased Range: 18 m (60 ft). | While the spell's description says two turns, it is effectively until the end of the caster's next turn. This is because the spell's duration includes the turn on which it was cast. Affects the next attack regardless of which turn it is on. |
| [Vicious Mockery](https://bg3.wiki/wiki/Vicious_Mockery) | - | The spell causes the caster to make a verbal quip which is voice acted, chosen randomly from a list of several. |

## First level spells

| Spell name | Range and duration changes | Other changes |
|---|---|---|
| [Animal Friendship](https://bg3.wiki/wiki/Animal_Friendship) | Increased Range: 18 m (60 ft). Reduced Duration: 10 turns. | Once the spell ends, the creature knows it was charmed and might attack the spellcaster. |
| [Armour of Agathys](https://bg3.wiki/wiki/Armour_of_Agathys) | Increased Duration: Until [long rest](https://bg3.wiki/wiki/Long_rest). | - |
| [Arms of Hadar](https://bg3.wiki/wiki/Arms_of_Hadar) | - | - |
| [Bane](https://bg3.wiki/wiki/Bane_(spell)) | - | - |
| [Bless](https://bg3.wiki/wiki/Bless) | - | - |
| [Burning Hands](https://bg3.wiki/wiki/Burning_Hands) | Increased AoE: 5 m (17 ft) Cone. | - |
| [Charm Person](https://bg3.wiki/wiki/Charm_Person) | Increased Range: 18 m (60 ft). Reduced Duration: 10 turns. | On Explorer and higher [difficulty](difficulty.md) the caster loses reputation with whomever this spell is cast on when the spell ends. This can sometimes be avoided by casting Charm Person while under the effects of [Disguise Self](../spells/level-1/disguise-self.md). |
| [Chromatic Orb](https://bg3.wiki/wiki/Chromatic_Orb) | Reduced Range: 18 m (60 ft). AoE: 2 m (7 ft) Radius. | The spell only deals 3d8 damage if [thunder](https://bg3.wiki/wiki/Thunder) damage is selected. If one chooses any of the other damage types, it deals 2d8 damage to the target and creates a relevant surface in the AOE at the target's feet. |
| [Colour Spray](https://bg3.wiki/wiki/Colour_Spray) | - | Hit point total fixed at 33 hp + 11 hp per upcast level (the average of 6d10+2d10 per level). |
| [Command](https://bg3.wiki/wiki/Command) | - | The only available options are the ones listed in the spell's description. Except for [Command: Drop](https://bg3.wiki/wiki/Command:_Drop), the affected creature cannot take actions or reactions. • In particular, they cannot [Dash](https://bg3.wiki/wiki/Dash) if commanded to Approach or Flee. |
| [Compelled Duel](https://bg3.wiki/wiki/Compelled_Duel) | Reduced Duration: 3 turns. | The spell does not restrict the caster's actions or movement. If cast by an enemy on a player-controlled character, control of the target character is lost and they spend their turns attacking the caster to the best of their ability. |
| [Create or Destroy Water](https://bg3.wiki/wiki/Create_or_Destroy_Water) | AoE: 4 m (13 ft) Radius + 2 m (7 ft) per upcast level. | The option to fill or destroy water from a container is not implemented. Create Water creates a [Water](https://bg3.wiki/wiki/Water_(surface)) surface and causes creatures in the area to acquire the [Wet](../conditions/wet.md) condition, while Destroy Water removes Water and [Grease](https://bg3.wiki/wiki/Grease_(surface)) surfaces and the Wet condition. Create Water also removes blood and dirt from characters and puts out fires. |
| [Cure Wounds](https://bg3.wiki/wiki/Cure_Wounds) | - | - |
| [Disguise Self](../spells/level-1/disguise-self.md) | Increased Duration: Until [long rest](https://bg3.wiki/wiki/Long_rest). | This became a [ritual](../spells/spells.md) spell. Caster must choose from 32 preset appearances, none of which resemble any of the game's NPCs. Using a disguise of a small enough size category allows an affected character to access areas that only smaller creatures normally can, and the disguise can allow for magical effects which depend on race such as the [Dwarven Thrower](https://bg3.wiki/wiki/Dwarven_Thrower), making it function more like a weak version of True Polymorph. |
| [Dissonant Whispers](https://bg3.wiki/wiki/Dissonant_Whispers) | - | Inflicts the [Frightened](../conditions/frightened.md) condition, which immobilizes the creature. |
| [Divine Favour](https://bg3.wiki/wiki/Divine_Favour) | Reduced Duration: 3 turns. | - |
| [Enhance Leap](https://bg3.wiki/wiki/Enhance_Leap) | - | Renamed from 'Jump' to avoid confusion with the action [Jump](../features/actions/jump.md). Became a [ritual](../spells/spells.md) spell. Only affects the caster's *base jump distance*. Any other modifiers which increase jump distance (such as the benefits of [Athlete](../feats/feats.md) and [Advanced Unarmoured Movement](https://bg3.wiki/wiki/Advanced_Unarmoured_Movement)) are not tripled. |
| [Ensnaring Strike](https://bg3.wiki/wiki/Ensnaring_Strike) | - | This is part of the attack action, and only consumes the bonus action and spell slot if the attack hits. The [Help](../features/actions/help.md) action automatically frees the target with no check required. |
| [Entangle](https://bg3.wiki/wiki/Entangle) | AoE: 3 m (10 ft) Radius (circle). | Creatures can be restrained each turn they are in the spell area. |
| [Expeditious Retreat](https://bg3.wiki/wiki/Expeditious_Retreat) | Increased Duration: Until [long rest](https://bg3.wiki/wiki/Long_rest) ([Concentration](concentration.md)). | - |
| [Faerie Fire](https://bg3.wiki/wiki/Faerie_Fire) | AoE: 6 m (20 ft) Radius (circle). | Although the visual effect is applied to objects in the target area, it provides no actual benefit, as attacks against objects automatically hit in BG3. |
| [False Life](https://bg3.wiki/wiki/False_Life) | Increased Duration: Until [long rest](https://bg3.wiki/wiki/Long_rest). | Grants a flat 7 temporary hit points (average of 1d4+4 rounded up). Upcasting is unchanged. |
| [Feather Fall](https://bg3.wiki/wiki/Feather_Fall) | Reduced AoE: 9 m (30 ft) Radius. | Feather fall becomes a [Bonus Action](resources.md) to cast in most scenarios, meaning it has to be cast *before* it's needed, but there are some cutscenes where one may use the spell as well. Became a [ritual](../spells/spells.md) spell. |
| [Find Familiar](https://bg3.wiki/wiki/Find_Familiar) | - | Casting time is instant, and can only be cast while out of combat. Limited to cat, crab, frog, rat, raven, and spider unless a class feature like [Pact of the Chain](../classes/warlock.md) grants additional options. The caster can also directly control the familiar. It can attack (which does not use the caster's reaction), and have special moves with unique effects. It cannot deliver the caster's touch spells. |
| [Fog Cloud](../spells/level-1/fog-cloud.md) | Reduced Range: 18 m (60 ft). Increased Duration: Until [long rest](https://bg3.wiki/wiki/Long_rest) ([Concentration](concentration.md)).Decreased AoE: 4.5 m (15 ft) Radius + 2 m (7 ft) per upcast level. | The cloud cannot be dispersed by wind. |
| [Goodberry](https://bg3.wiki/wiki/Goodberry) | Duration: Until [long rest](https://bg3.wiki/wiki/Long_rest). | Only 4 berries are summoned, but they each restore 1d4 hit points rather than just 1, and can be eaten as a bonus action rather than an action. |
| [Grease](https://bg3.wiki/wiki/Grease) | AoE: 4 m (13 ft) Radius [Grease](https://bg3.wiki/wiki/Grease_(surface)) surface. | The grease can be set on fire, which turns it into a [Fire](https://bg3.wiki/wiki/Fire_(surface)) surface (dealing damage to creatures and objects in it) and also ends the spell. It can also be washed away with water from any source. |
| [Guiding Bolt](https://bg3.wiki/wiki/Guiding_Bolt) | Reduced Range: 18 m (60 ft). | - |
| [Hail of Thorns](https://bg3.wiki/wiki/Hail_of_Thorns) | Slightly increased AoE: 2 m (7 ft) Radius. | Concentration is not required. Does not function with Extra Attack, unlike other spells which involve a weapon attack. |
| [Healing Word](https://bg3.wiki/wiki/Healing_Word) | - | - |
| [Hellish Rebuke](https://bg3.wiki/wiki/Hellish_Rebuke) | Unlimited range. | - |
| [Hex](https://bg3.wiki/wiki/Hex) | Increased Duration: Until [long rest](https://bg3.wiki/wiki/Long_rest) ([Concentration](concentration.md)). Reduced Range: 18 m (60 ft). | - |
| [Hunter's Mark](https://bg3.wiki/wiki/Hunter's_Mark) | Increased Duration: Until [long rest](https://bg3.wiki/wiki/Long_rest) ([Concentration](concentration.md)). Reduced Range: 18 m (60 ft). | - |
| [Ice Knife](../spells/level-1/ice-knife.md) | Slightly increased AoE: 2 m (7 ft) Radius. | Creates an [Ice](https://bg3.wiki/wiki/Ice) surface in the affected area. |
| [Inflict Wounds](https://bg3.wiki/wiki/Inflict_Wounds) | - | - |
| [Longstrider](https://bg3.wiki/wiki/Longstrider) | Increased Duration: Until [long rest](https://bg3.wiki/wiki/Long_rest). | Became a **[Ritual](../spells/spells.md)** spell. Uniquely among BG3 spells, it can be cast at a higher level when ritual casting. |
| [Mage Armour](https://bg3.wiki/wiki/Mage_Armour) | Increased Duration: Until [long rest](https://bg3.wiki/wiki/Long_rest). | - |
| [Magic Missile](../spells/level-1/magic-missile.md) | Reduced Range: 18 m (60 ft). | - |
| [Protection from Evil and Good](https://bg3.wiki/wiki/Protection_from_Evil_and_Good) | Increased Duration: Until [long rest](https://bg3.wiki/wiki/Long_rest) ([Concentration](concentration.md)). | The spell negates existing conditions. Despite the tooltip, it does not help against [Charmed](https://bg3.wiki/wiki/Charmed). |
| [Ray of Sickness](https://bg3.wiki/wiki/Ray_of_Sickness) | - | The target gets a saving throw against the [Poisoned](https://bg3.wiki/wiki/Poisoned) condition. While the spell's description says two turns, it is effectively until the end of the caster's next turn. This is because the spell's duration includes the turn on which it was cast. |
| [Sanctuary](https://bg3.wiki/wiki/Sanctuary) | Increased Range: 18 m (60 ft). | Enemies cannot target the warded creature for the duration of the spell and they are not permitted a save to attack the protected creature. If the warded creature attacks, they get the [Sanctuary Blocked](https://bg3.wiki/wiki/Sanctuary_Blocked) condition for 1 turn, which prevents them for being targeted by this spell. |
| [Searing Smite](https://bg3.wiki/wiki/Searing_Smite) | - | This is part of the attack action; it only consumes the bonus action and spell slot if the attack connects. |
| [Shield](https://bg3.wiki/wiki/Shield_(spell)) | - | There is no prompt for the reaction unless the additional AC will make the attack miss. |
| [Shield of Faith](https://bg3.wiki/wiki/Shield_of_Faith) | Increased Duration: Until [long rest](https://bg3.wiki/wiki/Long_rest) ([Concentration](concentration.md)). | - |
| [Sleep](https://bg3.wiki/wiki/Sleep) | Reduced Range: 18 m (60 ft). Reduced Duration: 2 turns. | Hit point total fixed at 24 hp + 8 hp per upcast level. This is slightly more than the average of 5d8+2d8/level at 1st and 2nd level, and slightly less at 3rd level and higher. |
| [Speak with Animals](../spells/level-1/speak-with-animals.md) | Increased Duration: Until [long rest](https://bg3.wiki/wiki/Long_rest). | Owlbears are classified as beasts in BG3, so this spell allows the caster to communicate with them. |
| [Tasha's Hideous Laughter](https://bg3.wiki/wiki/Tasha's_Hideous_Laughter) | Increased Range: 18 m (60 ft). |  |
| [Thunderous Smite](https://bg3.wiki/wiki/Thunderous_Smite) | - | This is part of the attack action, and only consumes the bonus action and spell slot if the attack connects. Unlike the other Smite spells, [Thunderous Smite](https://bg3.wiki/wiki/Thunderous_Smite) does not require concentration, since BG3 applies that to the persistent effect, which this spell does not have. The target always gets pushed back 10 feet on hit, and the save is only to resist falling prone. |
| [Thunderwave](../spells/level-1/thunderwave.md) | Slightly increased AoE: 5 m (17 ft) Cube. | - |
| [Witch Bolt](https://bg3.wiki/wiki/Witch_Bolt) | Increased Range: 18 m (60 ft). | - |
| [Wrathful Smite](https://bg3.wiki/wiki/Wrathful_Smite) | Reduced Duration: 2 turns ([Concentration](concentration.md)). | This is part of the attack action, and only consumes the bonus action and spell slot if the attack connects. The target cannot use an action to remove the condition. |

## Second level spells

| Spell name | Range and duration changes | Other changes |
|---|---|---|
| [Aid](https://bg3.wiki/wiki/Aid) | Increased Duration: Until [long rest](https://bg3.wiki/wiki/Long_rest). Doesn't target, instead AoE: 9 m (30 ft) Radius. | [Downed](../conditions/downed.md) allies heal an additional 1 hit point, similar to a [Help](../features/actions/help.md) action. |
| [Arcane Lock](https://bg3.wiki/wiki/Arcane_Lock) | Reduced Duration: 10 turns. | Renders the target immune to the [Knock](https://bg3.wiki/wiki/Knock) spell. |
| [Barkskin](https://bg3.wiki/wiki/Barkskin) | Increased Duration: Until [long rest](https://bg3.wiki/wiki/Long_rest) ([Concentration](concentration.md)). | - |
| [Blindness](https://bg3.wiki/wiki/Blindness) | Increased Range: 18 m (60 ft). | Deafness is not an option; the target can only be [Blinded](../conditions/blinded.md). |
| [Blur](https://bg3.wiki/wiki/Blur) | - | - |
| [Branding Smite](https://bg3.wiki/wiki/Branding_Smite) | - | This is part of the attack action, and only consume the bonus action and spell slot if the attack lands. The concentration is to maintain the [Branding Smite](https://bg3.wiki/wiki/Branding_Smite_(condition)) condition on the target. |
| [Calm Emotions](https://bg3.wiki/wiki/Calm_Emotions) | - | The spell only includes the option to make humanoids in the area immune to the [Frightened](../conditions/frightened.md) and [Charmed](https://bg3.wiki/wiki/Charmed) conditions. It also affects non-humanoids and deactivates (and prevents further activation of) the [Rage](https://bg3.wiki/wiki/Rage) ability used by [Barbarians](../classes/barbarian.md) and certain other creatures. |
| [Cloud of Daggers](https://bg3.wiki/wiki/Cloud_of_Daggers) | Slightly increased AoE: 2 m (7 ft) Radius (circle). | - |
| [Crown of Madness](https://bg3.wiki/wiki/Crown_of_Madness) | Duration is reduced to three rounds. | Does not require the caster to use their action to control the target. The target automatically attacks the closest creature to them. |
| [Darkness](../spells/level-2/darkness.md) | Reduced Duration: 10 turns. Can only be targetted on a point, and cannot target an object. | - |
| [Darkvision](https://bg3.wiki/wiki/Darkvision_(spell)) | Increased Duration: Until [long rest](https://bg3.wiki/wiki/Long_rest). Decreased AoE: 12 m (40 ft) Radius. | The decreased range of the darkvision is in line with reductions to the racial [Darkvision](../features/passive/darkvision.md) features. |
| [Detect Thoughts](https://bg3.wiki/wiki/Detect_Thoughts) | Increased Duration: Until [long rest](https://bg3.wiki/wiki/Long_rest) ([Concentration](concentration.md)). | There are dialogue prompts to use Detect Thoughts at specific instances. This became a [ritual](../spells/spells.md) spell (and is cast as one in dialogue). |
| [Enhance Ability](https://bg3.wiki/wiki/Enhance_Ability) | Increased Duration: Until [long rest](https://bg3.wiki/wiki/Long_rest) ([Concentration](concentration.md)). | [Bear's Endurance](https://bg3.wiki/wiki/Bear's_Endurance) gives a fixed 7 temporary hit points (average of 2d6). [Cat's Grace](https://bg3.wiki/wiki/Cat's_Grace) gives resistance to falling damage. |
| [Enlarge/Reduce](https://bg3.wiki/wiki/Enlarge/Reduce) | - | The weight changes according to whether the caster uses [Enlarge](https://bg3.wiki/wiki/Enlarge) or [Reduce](https://bg3.wiki/wiki/Reduce), but the formula for determining the new weight of the affected creature is different. |
| [Enthrall](https://bg3.wiki/wiki/Enthrall) | Reduced Range: 6 m (20 ft). | - |
| [Flame Blade](https://bg3.wiki/wiki/Flame_Blade) | Increased Duration: Until [long rest](https://bg3.wiki/wiki/Long_rest) ([Concentration](concentration.md)). | The blade can be equipped or unequipped, but cannot leave the caster's inventory. |
| [Flaming Sphere](https://bg3.wiki/wiki/Flaming_Sphere) | - | The sphere is a summoned creature and moves using its own movement. It leaves behind a [Fire](https://bg3.wiki/wiki/Fire_(surface)) surface wherever it moves. |
| [Gust of Wind](https://bg3.wiki/wiki/Gust_of_Wind) | Reduced AoE: 12 m (40 ft) Line. Reduced Duration: Instantaneous. | Since the spell is instantaneous, its direction cannot be changed after the fact. The [Off Balance](https://bg3.wiki/wiki/Off_Balance) condition it imposes does not affect any creature's movement speed. |
| [Heat Metal](https://bg3.wiki/wiki/Heat_Metal) | - | If a target has a metal weapon and metal armour then this spell prioritizes the weapon. If armour is targeted, it cannot be removed. |
| [Hold Person](https://bg3.wiki/wiki/Hold_Person) | - | The spell itself is not changed, but the range for automatic critical hits is increased to 10 ft (3 m) for *all* [Paralysed](https://bg3.wiki/wiki/SG_Paralyzed)-type conditions which include this effect. |
| [Invisibility](https://bg3.wiki/wiki/Invisibility_(spell)) | Reduced Duration: 10 turns. | - |
| [Knock](https://bg3.wiki/wiki/Knock) | - | Cannot be used to open something which has had [Arcane Lock](https://bg3.wiki/wiki/Arcane_Lock) cast on it. |
| [Lesser Restoration](https://bg3.wiki/wiki/Lesser_Restoration) | - | Can also remove [disease conditions](https://bg3.wiki/wiki/Diseased_(status_group)). (Deafened condition is not implemented.) |
| [Magic Weapon](https://bg3.wiki/wiki/Magic_Weapon) | Increased Duration: Until [long rest](https://bg3.wiki/wiki/Long_rest) ([Concentration](concentration.md)). | Can be applied to a weapon that is already magical, and stacks with any magical bonuses from that weapon. Cannot be applied to ranged weapons. |
| [Melf's Acid Arrow](https://bg3.wiki/wiki/Melf's_Acid_Arrow) | Reduced Range: 18 m (60 ft). | Creates an [Acid](https://bg3.wiki/wiki/Acid_(surface)) surface in a 7 ft (2 m) radius circle on the ground under the target in addition to its other effects. |
| [Mirror Image](https://bg3.wiki/wiki/Mirror_Image) | - | The spell still grants three illusory duplicates, but each gives the caster a +3 bonus to AC. Each time an attack misses, one of these duplicates disappears. |
| [Misty Step](https://bg3.wiki/wiki/Misty_Step) | Increased Range: 18 m (60 ft). | - |
| [Moonbeam](https://bg3.wiki/wiki/Moonbeam) | Reduced Range: 18 m (60 ft). Reduced AoE: 1 m (3 ft) Radius. | Shapechangers do not have disadvantage on the saving throw, and are not reverted to their original form if they fail. |
| [Pass Without Trace](https://bg3.wiki/wiki/Pass_Without_Trace) | Increased Duration: Until [long rest](https://bg3.wiki/wiki/Long_rest) ([Concentration](concentration.md)). | - |
| [Phantasmal Force](https://bg3.wiki/wiki/Phantasmal_Force) | - | Cannot be used as a general illusion spell, only for dealing damage. The target cannot make Investigation checks to end the spell. The flavourful aspects of the spell are replaced by changing the damage type on subsequent turns from [Psychic](https://bg3.wiki/wiki/Psychic) to the damage type that affected it last. |
| [Prayer of Healing](https://bg3.wiki/wiki/Prayer_of_Healing) | - | Casting time is instant, and can only be cast while out of combat. |
| [Protection from Poison](https://bg3.wiki/wiki/Protection_from_Poison) | Increased Duration: Until [long rest](https://bg3.wiki/wiki/Long_rest). | Neutralizes all poisons affecting the targets. |
| [Scorching Ray](https://bg3.wiki/wiki/Scorching_Ray) | Reduced Range: 18 m (60 ft). | - |
| [See Invisibility](https://bg3.wiki/wiki/See_Invisibility) | Increased Duration: Until [long rest](https://bg3.wiki/wiki/Long_rest). | Does not provide the ability to see into the Ethereal Plane, which in general is not implemented in BG3. |
| [Shadow Blade](https://bg3.wiki/wiki/Shadow_Blade) | Increased Duration: Until [long rest](https://bg3.wiki/wiki/Long_rest). | The summoned blade does not have the [Thrown](../unsorted/thrown.md) property and does not require concentration to maintain. It can be unequipped (and remains in the character's inventory until the spell ends), but not dropped. |
| [Shatter](https://bg3.wiki/wiki/Shatter) | - | - |
| [Silence](https://bg3.wiki/wiki/Silence) | Reduced Range: 18 m (60 ft). | Inflicts [Silenced](../conditions/silenced.md) on affected entities. Although spell components are not implemented in BG3, some spells *can* explicitly be cast while Silenced; these are generally spells which lack verbal components in 5E. |
| [Spiritual Weapon](https://bg3.wiki/wiki/Spiritual_Weapon) | - | The weapon is a summoned creature. Upcasting the spell adds 8 HP for every 2 extra slot levels, in addition to the damage increase. Only one can be summoned by each caster at a time. A limited set of weapon types are available: greataxe, greatsword, halberd, maul, spear, and trident. The weapon can use the [weapon actions](../features/actions/weapon-actions.md) associated with the selected weapon type. However, the save DC for these is fairly low (fixed at 12) and they do not scale with the spell slot level or any of the caster's stats. |
| [Spike Growth](https://bg3.wiki/wiki/Spike_Growth) | Reduced Range: 18 m (60 ft). Increased Duration: Until [long rest](https://bg3.wiki/wiki/Long_rest) ([Concentration](concentration.md)). |  |
| [Warding Bond](https://bg3.wiki/wiki/Warding_Bond) | Increased Duration: Until [long rest](https://bg3.wiki/wiki/Long_rest) | Does not end if the caster and the target move too far apart. |
| [Web](https://bg3.wiki/wiki/Web) | Increased Duration: Until [long rest](https://bg3.wiki/wiki/Long_rest) ([Concentration](concentration.md)). | Creates a [Web](https://bg3.wiki/wiki/Web_(surface)) surface which can be destroyed with fire damage. Although a Web does not cause falling damage if a creature falls *onto* it from any height, falling *through* one from a sufficient height does not prevent damage from impacting the ground beneath it. The web surface applies [Enwebbed](../conditions/enwebbed.md), which has the same mechanical effects as [Restrained](https://bg3.wiki/wiki/Restrained), except that the appropriate monsters are immune to it. |

## Third level spells

| Spell name | Range and duration changes | Other changes |
|---|---|---|
| [Animate Dead](https://bg3.wiki/wiki/Animate_Dead) | - | The caster can choose between a zombie or skeleton with each cast, ignoring the condition of the remains. At higher levels the caster can raise more corpses, or choose to raise ghouls or flying ghouls instead. All creatures have different stat blocks than those in the *Monster Manual* (see the spell's page for details). |
| [Beacon of Hope](https://bg3.wiki/wiki/Beacon_of_Hope) | - | - |
| [Bestow Curse](https://bg3.wiki/wiki/Bestow_Curse) | Decreased duration when upcast: 20 turns at level 4, 50 turns at level 5, 100 turns at level 6 ([Concentration](concentration.md) in all cases). | When cast with a 5th or 6th level slot, the spell still requires concentration. |
| [Blinding Smite](https://bg3.wiki/wiki/Blinding_Smite) | - | Concentration is not required to maintain the [Blinded](https://bg3.wiki/wiki/Blinded_(Blinding_Smite)) status on the target. |
| [Blink](https://bg3.wiki/wiki/Blink) | - | Ends concentration effects on others (e.g., [Haste](../spells/level-3/haste.md), [Invisibility](https://bg3.wiki/wiki/Invisibility)) when ethereal. |
| [Call Lightning](https://bg3.wiki/wiki/Call_Lightning) | Reduced Range: 18 m (60 ft). Increased AoE: 2 m (7 ft) Radius.Reduced Duration: 10 turns. | Casting the spell does not involve creating a cloud, so it can be cast anywhere, including indoors. |
| [Counterspell](https://bg3.wiki/wiki/Counterspell) | - | - |
| [Crusader's Mantle](https://bg3.wiki/wiki/Crusader's_Mantle) | - | Also affects neutral creatures. |
| [Daylight](https://bg3.wiki/wiki/Daylight) | Reduced AoE: 50 m (167 ft) Radius. | The spell can only target a point or a weapon, but not other objects. The spell's light is considered sunlight; this is relevant for certain creature traits such as [Sunlight Sensitivity](https://bg3.wiki/wiki/Sunlight_Sensitivity). |
| [Elemental Weapon](https://bg3.wiki/wiki/Elemental_Weapon) | - | - |
| [Fear](https://bg3.wiki/wiki/Fear) | Reduced Duration: 3 turns. | - |
| [Feign Death](https://bg3.wiki/wiki/Feign_Death) | Reduced Duration: 10 turns. | The effect can be removed using the [Help](../features/actions/help.md) action. |
| [Fireball](../spells/level-3/fireball.md) | Reduced Range: 18 m (60 ft). Reduced AoE: 4 m (13 ft) Radius. | - |
| [Gaseous Form](https://bg3.wiki/wiki/Gaseous_Form) | Increased Duration: Until [long rest](https://bg3.wiki/wiki/Long_rest) ([Concentration](concentration.md)). | Does not reduce the target's movement speed. The game considers the target to be Tiny in size, which allows them to fit through small spaces. |
| [Glyph of Warding](https://bg3.wiki/wiki/Glyph_of_Warding) | Increased Range: 9 m (30 ft). Fixed AoE: 4 m (13 ft) Radius. | Casting time reduced to 1 [Action](resources.md), making it useful in combat. The caster may select from the Explosive Runes option with any of the associated damage types, or use glyphs which cause creatures to fall asleep or get pushed away. There is no generic option to have the glyph trigger a spell of the caster's choice. |
| [Grant Flight](https://bg3.wiki/wiki/Grant_Flight) | Reduced Duration: 10 turns. | Renamed to avoid confusion with the [Fly](https://bg3.wiki/wiki/Fly_(class_action)) action. The target's movement speed increases to 60 ft (18 m) and they can fly between two points, but must end each move on the ground. |
| [Haste](../spells/level-3/haste.md) | - | The extra action from the [Hastened](https://bg3.wiki/wiki/Hastened_(condition)) condition can be used to take any action, even multiple attacks with [Extra Attack](https://bg3.wiki/wiki/Extra_Attack) (except in honour mode, where only a single extra attack is possible). The [Lethargic](https://bg3.wiki/wiki/Lethargic) condition applied after the spell ends also prevents the target from taking reactions. |
| [Hunger of Hadar](https://bg3.wiki/wiki/Hunger_of_Hadar) | Reduced Range: 18 m (60 ft). | - |
| [Hypnotic Pattern](https://bg3.wiki/wiki/Hypnotic_Pattern) | Reduced Duration: 2 turns. Reduced Range: 18 m (60 ft). | The effect can be ended with a [Bonus Action](resources.md). |
| [Lightning Arrow](https://bg3.wiki/wiki/Lightning_Arrow) | Reduced Duration: Instantaneous. | Uses a ranged spell attack for the primary damage rather than being combined with a ranged weapon attack. If the attack misses, the target takes no damage. Does not cost a [Bonus Action](resources.md) and does not require concentration. Does not function with [Extra Attack](https://bg3.wiki/wiki/Extra_Attack). |
| [Lightning Bolt](https://bg3.wiki/wiki/Lightning_Bolt) | - | - |
| [Mass Healing Word](https://bg3.wiki/wiki/Mass_Healing_Word) | Doesn't target, instead AoE: 18 m (60 ft) Radius centred on caster. | - |
| [Plant Growth](https://bg3.wiki/wiki/Plant_Growth) | Reduced Range: 18 m (60 ft). Reduced AoE: 6 m (20 ft) Radius. | There is no option for the caster to choose degrees of movement restriction; creatures traversing the affected area on foot always expend quadruple movement. The spell ends if it is hit by any fire damage. |
| [Protection from Energy](https://bg3.wiki/wiki/Protection_from_Energy) | Increased Duration: Until [long rest](https://bg3.wiki/wiki/Long_rest). | - |
| [Remove Curse](https://bg3.wiki/wiki/Remove_Curse) | - | Attunement is not implemented in BG3, so there are no cursed items which require attunement. |
| [Revivify](../spells/level-3/revivify.md) | Increased Range: 9 m (30 ft). AoE: 9 m (30 ft) Radius. The target returns to life with 1 hp at the location selected within the AOE. | No time limit. The condition of the body is not a factor; in this way Revivify functions more like the 9th level spell True Resurrection. If the character's body is lost upon death (e.g., by falling into a chasm), a blue flame representing them spawns in their place, and can be used as a target for Revivify. The spell can only be used on [companions](../characters/companions.md) or the player character. |
| [Sleet Storm](https://bg3.wiki/wiki/Sleet_Storm) | Reduced Range: 18 m (60 ft). Reduced AoE: 9 m (30 ft) Radius. | Creates an [Ice](https://bg3.wiki/wiki/Ice) surface in the area, which is not heavily obscured. Fire damage melts away the ice surface, but it returns if the caster continues to concentrate. |
| [Slow](https://bg3.wiki/wiki/Slow) | Reduced Range: 18 m (60 ft). | - |
| [Speak with Dead](https://bg3.wiki/wiki/Speak_with_Dead) | Increased Duration: Until [long rest](https://bg3.wiki/wiki/Long_rest). | Became a [ritual](../spells/spells.md) spell. Can be recast for free while it lasts (so using it a second time from an item does not require a long rest or another scroll). Corpses that have substantial dialogue are highlighted in green while the spell lasts. The creature will still not talk with their killer, but one can usually get around this by using [Disguise Self](../spells/level-1/disguise-self.md). Each corpse can only be subject to the spell once; waiting 10 days does not allow it to be questioned again. The corpse is considered to have lost its mouth (and therefore cannot speak) if it was killed by acid, fire, lightning, necrotic, or radiant damage. Some corpses (e.g., mind flayers and myconids) communicate in ways other than speaking. |
| [Spirit Guardians](https://bg3.wiki/wiki/Spirit_Guardians) | Reduced AoE: 3 m (10 ft) Radius. Reduced Duration: 10 turns. | Alignment is not implemented in BG3; instead the damage type is chosen by the caster when the spell is cast. |
| [Stinking Cloud](https://bg3.wiki/wiki/Stinking_Cloud) | Reduced Range: 18 m (60 ft). | Cannot be dispersed with [Gust of Wind](https://bg3.wiki/wiki/Gust_of_Wind) or the like. |
| [Vampiric Touch](https://bg3.wiki/wiki/Vampiric_Touch) | - | - |
| [Warden of Vitality](https://bg3.wiki/wiki/Warden_of_Vitality) | - | Renamed (the 5E equivalent is Aura of Vitality). |

## Fourth level spells

| Spell name | Range and duration changes | Other changes |
|---|---|---|
| [Banishment](https://bg3.wiki/wiki/Banishment) | Reduced Duration: 2 rounds turns. | Does not have the secondary effect of permanently banishing extraplanar entities (e.g., celestials, fiends) at the end of the spell. |
| [Blight](https://bg3.wiki/wiki/Blight) | - | - |
| [Confusion](https://bg3.wiki/wiki/Confusion) | Reduced Duration: 3 turns. Increased AoE: 6 m (20 ft) Radius. | Does not affect allies. |
| [Conjure Minor Elemental](https://bg3.wiki/wiki/Conjure_Minor_Elemental) | Increased Duration: Until [long rest](https://bg3.wiki/wiki/Long_rest) (concentration not required). | Renamed from plural name. Upcasting grants no benefit. Effect limited to 1–2 units. |
| [Conjure Woodland Being](https://bg3.wiki/wiki/Conjure_Woodland_Being) | Increased Duration: Until [long rest](https://bg3.wiki/wiki/Long_rest) (concentration not required). | Renamed from plural name. Upcasting grants no benefit. Effect limited to 1 dryad. |
| [Death Ward](https://bg3.wiki/wiki/Death_Ward) | Increased Range: 1.5 m (5 ft). Increased Duration: Until [long rest](https://bg3.wiki/wiki/Long_rest). | Effect protecting from non-damaging instant death is removed. |
| [Dimension Door](https://bg3.wiki/wiki/Dimension_Door) | Reduced Range: 50 m (167 ft). Line of sight only. | When teleporting with another creature, they must be Medium or smaller. |
| [Dominate Beast](https://bg3.wiki/wiki/Dominate_Beast) | - | Upcasting grants no benefit. Target does not get [Advantage](advantage.md) on the save from being in combat. |
| [Evard's Black Tentacles](https://bg3.wiki/wiki/Evard's_Black_Tentacles) | Reduced Range: 18 m (60 ft). | Creatures must make [Strength](abilities/strength.md) [Saving Throws](https://bg3.wiki/wiki/Saving_Throw) against the effect, which does not use an action. |
| [Fire Shield](https://bg3.wiki/wiki/Fire_Shield) | Reduced Duration: 10 turns. | Despite the tooltip, does not shed light. Cannot be dismissed as an action. |
| [Freedom of Movement](https://bg3.wiki/wiki/Freedom_of_Movement) | Increased Duration: Until [long rest](https://bg3.wiki/wiki/Long_rest). | Also removes the [Stunned](https://bg3.wiki/wiki/Stunned) condition (in addition to [Paralysed](../conditions/paralysed.md) and [Restrained](https://bg3.wiki/wiki/Restrained)). Doesn't affect underwater movement, as there is none in BG3. |
| [Grasping Vine](https://bg3.wiki/wiki/Grasping_Vine) | - | The vine is a summoned creature. |
| [Greater Invisibility](https://bg3.wiki/wiki/Greater_Invisibility) | - | Whenever the affected creature does something that would end the basic [Invisibility](https://bg3.wiki/wiki/Invisibility) spell, it must make a [Stealth](skills/stealth.md) check or end the spell. The DC of the Stealth check increases with each such action. |
| [Guardian of Faith](https://bg3.wiki/wiki/Guardian_of_Faith) | Reduced Duration: 10 turns. | The guardian is a summoned creature which can make its attack (requiring a saving throw) on its turn. It also attacks (any number of times per round, not limited by [Reactions](resources.md)) in retaliation to being attacked. It loses hit points when it deals damage, and the spell ends early if the caster dies. |
| [Ice Storm](https://bg3.wiki/wiki/Ice_Storm) | Reduced Range: 18 m (60 ft). | - |
| [Otiluke's Resilient Sphere](https://bg3.wiki/wiki/Otiluke's_Resilient_Sphere) | Reduced Duration: 3 turns. | The interaction with [Disintegrate](https://bg3.wiki/wiki/Disintegrate) is omitted. |
| [Phantasmal Killer](https://bg3.wiki/wiki/Phantasmal_Killer) | Reduced Range: 18 m (60 ft). | Inflicts the [Phantasmal Killer](https://bg3.wiki/wiki/Phantasmal_Killer_(condition)) condition, which includes both the fear effect and the ongoing psychic damage. |
| [Polymorph](https://bg3.wiki/wiki/Polymorph) | Reduced Duration: 5 turns. | Excess damage does not carry over to the creature's hit points. Can only turn a creature into a sheep. |
| [Staggering Smite](https://bg3.wiki/wiki/Staggering_Smite) | Reduced Duration: 1 turn. | This is part of the attack action, and only consumes the bonus action and spell slot if the attack hits. concentration is to maintain the [Staggering Smite](https://bg3.wiki/wiki/Staggering_Smite_(condition)) condition. |
| [Stoneskin](https://bg3.wiki/wiki/Stoneskin) | Increased Duration: Until [long rest](https://bg3.wiki/wiki/Long_rest) ([Concentration](concentration.md)). | - |
| [Wall of Fire](https://bg3.wiki/wiki/Wall_of_Fire) | Reduced Range: 18 m (60 ft). Increased AoE: 36 m (120 ft) Line. | There is no option to create a circular wall. |

## Fifth level spells

| Spell name | Range and duration changes | Other changes |
|---|---|---|
| [Banishing Smite](https://bg3.wiki/wiki/Banishing_Smite_(Melee)) | - | This is part of the attack action, and only consumes the bonus action and spell slot if the attack hits. The concentration is to maintain the [Banished](https://bg3.wiki/wiki/Banished) condition. |
| [Cloudkill](https://bg3.wiki/wiki/Cloudkill) | Reduced Range: 18 m (60 ft). | The caster can manually reposition the cloud as an action. |
| [Cone of Cold](https://bg3.wiki/wiki/Cone_of_Cold) | Reduced Range: 9 m (30 ft). | - |
| [Conjure Elemental](https://bg3.wiki/wiki/Conjure_Elemental) | Reduced Range: 18 m (60 ft). Increased Duration: Until [long rest](https://bg3.wiki/wiki/Long_rest) (no concentration). | Limited to four specific types (one elemental of each type). When upcast to level 6, four stronger types become available. The conjured creature never goes hostile against those who summoned them since concentration is not required. |
| [Contagion](https://bg3.wiki/wiki/Contagion) | - | - |
| [Destructive Wave](https://bg3.wiki/wiki/Destructive_Wave) | - | - |
| [Dispel Evil and Good](https://bg3.wiki/wiki/Dispel_Evil_and_Good) | - | Also affects aberrations and elementals. Does not offer the option to send extraplanar creatures back to their home plane. |
| [Dominate Person](https://bg3.wiki/wiki/Dominate_Person) | - | Always grants full control over the target without using the caster's actions to do so. Can only be used on enemies. |
| [Flame Strike](https://bg3.wiki/wiki/Flame_Strike) | - | Deals 1d6 more damage of each type. Both damage types are increased when upcast. |
| [Greater Restoration](https://bg3.wiki/wiki/Greater_Restoration) | - | Can also remove [Cursed](https://bg3.wiki/wiki/Cursed_(status_group)) and [Stunned](https://bg3.wiki/wiki/Stunned_(status_group)) conditions. Eliminates all such effects on the target. |
| [Hold Monster](https://bg3.wiki/wiki/Hold_Monster) | Reduced Range: 18 m (60 ft). | The spell itself is not changed, but the range for automatic critical hits is increased to 10 ft (3 m) for *all* [Paralysed](https://bg3.wiki/wiki/SG_Paralyzed)-type conditions which include this effect. |
| [Insect Plague](https://bg3.wiki/wiki/Insect_Plague) | Reduced Range: 18 m (60 ft). | - |
| [Mass Cure Wounds](https://bg3.wiki/wiki/Mass_Cure_Wounds) | - | - |
| [Planar Binding](https://bg3.wiki/wiki/Planar_Binding) | Reduced Duration: 10 turns ([Concentration](concentration.md)). | Reduced casting time: 1 [Action](resources.md). Greatly simplified; just charms the target and turns it into an allied NPC for the duration if it fails the save. Upcasting does not increase the duration. |
| [Seeming](https://bg3.wiki/wiki/Seeming) | Increased Range: 18 m (60 ft). Increased Duration: Until [long rest](https://bg3.wiki/wiki/Long_rest). | Same limited set of disguises as [Disguise Self](../spells/level-1/disguise-self.md). Can only be applied to the 4 members of the active party. Requires concentration. |
| [Telekinesis](https://bg3.wiki/wiki/Telekinesis) | Reduced Duration: 10 turns. | Does not require spellcasting ability checks to be able to throw things. Throwing a creature requires the creature to fail a [Strength](abilities/strength.md) [Saving Throw](https://bg3.wiki/wiki/Saving_Throw). |
| [Wall of Stone](https://bg3.wiki/wiki/Wall_of_Stone) | Reduced Range: 18 m (60 ft). | The stone panels are immune to [Psychic](https://bg3.wiki/wiki/Psychic) damage and vulnerable to [Force](https://bg3.wiki/wiki/Force) and [Thunder](https://bg3.wiki/wiki/Thunder) damage. |

## Sixth level spells

Upcasting benefits are not listed for any sixth level spells, as it is not possible to acquire spell slots of 7th level or higher in the game.

| Spell | Range and duration changes | Other changes |
|---|---|---|
| [Arcane Gate](https://bg3.wiki/wiki/Arcane_Gate) | Reduced Range: 18 m (60 ft). | Both portals can be anywhere within range. Does not allow using a bonus action to rotate the portals. |
| [Blade Barrier](https://bg3.wiki/wiki/Blade_Barrier) | Reduced Range: 18 m (60 ft). | - |
| [Chain Lightning](https://bg3.wiki/wiki/Chain_Lightning) | Reduced Range: 18 m (60 ft). | Secondary targets can be any creature within range. |
| [Circle of Death](https://bg3.wiki/wiki/Circle_of_Death) | Reduced Range: 18 m (60 ft). Reduced AoE: 9 m (30 ft) Radius. | - |
| [Create Undead](https://bg3.wiki/wiki/Create_Undead) | - | Creates a single undead mummy without needing a corpse. No requirement that the spell be cast at night. |
| [Disintegrate](https://bg3.wiki/wiki/Disintegrate) | Reduced Range: 9 m (30 ft). | - |
| [Eyebite](https://bg3.wiki/wiki/Eyebite) | - | • The Asleep effect inflicts [Sleeping](../conditions/sleeping.md), which can be ended with a bonus action ([shove](../features/actions/shove.md)).<br>• The Sickened effect inflicts [Eyebite: Sickened](https://bg3.wiki/wiki/Eyebite:_Sickened_(condition)), which can be resisted with a [CON](abilities/constitution.md) [Save](saving-throws.md) ([Spell save DC](dice-rolls.md)).<br>• The Panicked effect inflicts [Fearful](../conditions/fearful.md), which has no minimum distance before it allows a save. |
| [Flesh to Stone](https://bg3.wiki/wiki/Flesh_to_Stone) | Reduced Duration: 3 turns ([Concentration](concentration.md)). | The [Petrified](https://bg3.wiki/wiki/Petrified) condition is permanent as soon as it is applied; concentration is not needed afterwards. |
| [Globe of Invulnerability](https://bg3.wiki/wiki/Globe_of_Invulnerability) | Increased Range: 18 m (60 ft). | Makes creatures and objects inside the sphere immune to all damage. In practice this means that the globe blocks non-magical ranged attacks from outside, but spells cast from outside can still impart non-damaging effects on creatures inside. |
| [Harm](https://bg3.wiki/wiki/Harm) | Increased Duration: Until [long rest](https://bg3.wiki/wiki/Long_rest). | - |
| [Heal](https://bg3.wiki/wiki/Heal) | - | Has a secondary memory restoration effect if cast on [The Dark Urge](https://bg3.wiki/wiki/The_Dark_Urge_(origin)). |
| [Heroes' Feast](https://bg3.wiki/wiki/Heroes'_Feast) | Increased Range: 18 m (60 ft). | Affected creatures' hit point maximum is increased by a fixed value of 12. |
| [Otiluke's Freezing Sphere](https://bg3.wiki/wiki/Otiluke's_Freezing_Sphere) | Reduced Range: 18 m (60 ft). | - |
| [Otto's Irresistible Dance](https://bg3.wiki/wiki/Otto's_Irresistible_Dance) | - | - |
| [Planar Ally](https://bg3.wiki/wiki/Planar_Ally) | Reduced Duration: Until [long rest](https://bg3.wiki/wiki/Long_rest). | Simplified into a typical summoning spell offering three options: Djinni. Deva, or Cambion. |
| [Sunbeam](https://bg3.wiki/wiki/Sunbeam) | - | - |
| [Wall of Ice](https://bg3.wiki/wiki/Wall_of_Ice) | Reduced Range: 18 m (60 ft). | The frigid air left behind by a destroyed section of wall deals 10d6 [Cold](../unsorted/cold.md) damage. |
| [Wall of Thorns](https://bg3.wiki/wiki/Wall_of_Thorns) | Reduced Range: 18 m (60 ft). | In addition to taking damage, creatures which fail the Dexterity save while trying to move through the wall become [Entangled](https://bg3.wiki/wiki/Entangled). |
| [Wind Walk](https://bg3.wiki/wiki/Wind_Walk) | Increased Duration: Until [long rest](https://bg3.wiki/wiki/Long_rest). | Affects all party members within range. The effect is identical to [Gaseous Form](https://bg3.wiki/wiki/Gaseous_Form). |

## See also

- [5th Edition (2014) System Reference Document](https://5thsrd.org/) (These lists include only spells that Wizards of the Coast does not consider Product Identity and omit names such as "Tasha's".)
- [D&D System Reference Document 5.1](https://media.wizards.com/2016/downloads/DND/SRD-OGL_V5.1.pdf)

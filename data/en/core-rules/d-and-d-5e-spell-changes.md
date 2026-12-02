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

- As with everything else in BG3, spells use British spelling, e.g., [Mage Armour](../spells/level-1/mage-armour.md).
- In the same turn, a character can use both their action and bonus action to cast non-cantrip spells.
  - Example: [Fireball](../spells/level-3/fireball.md) (action) and [Misty Step](../spells/level-2/misty-step.md) (bonus action) can be cast during the same turn.
- No spells have a **somatic component**. A character can cast spells without a free hand, such as while wielding a weapon and wearing a shield.
- All spells have an implicit **verbal component** and cannot be cast while [Silenced](../conditions/silenced.md), unless the spell description specifically mentions it can be cast while Silenced.
  - [Way of the Four Elements](../classes/subclasses/way-of-the-four-elements.md) spells lack verbal components.
- No spells have a **material component**. There are no component pouches or spellcasting foci in the game.
  - To cast spells from the [Bard](../classes/bard.md) spell list, bards either use their equipped musical instrument or whistle. This visually acts as a spellcasting focus.
- All spells have a **casting time** of a single [Action](resources.md), [Bonus Action](resources.md) or [Reaction](resources.md). Some spells which have a longer casting time in D&D 5e have been modified so that they cannot be cast in combat.
  - Spells which involve a weapon attack and cost a bonus action in most cases act like a paladin's [Divine Smite](../features/actions/divine-smite.md), in that resources (including the bonus action) are only spent if the attack hits.
  - Ritual spells are always cast as a ritual when cast outside of combat, and ritual casting does not increase the casting time. Some spells which are not ritual spells in 5E have become so (see below).
- Ranges and areas are specified in metres. These can be displayed as an equivalent (rounded) number of feet by setting the relevant game option.
  - This results in some dimensions being slightly larger or smaller. For example, 15 ft cones become 5 m (17 ft) cones, whereas 15 ft spheres and cubes usually become 13 ft (4 m) spheres.
- Combat areas tend to have a large amount of verticality, but are rather small in horizontal size. This has led to many spells having a reduced **range**. All but one ([Dimension Door](../spells/level-4/dimension-door.md)) have a range of at most 60 ft (18 m).
  - Spells with a range of **Touch** have been changed to a range of 5 ft (1.5 m).
- All spell **durations** are either until taking a [Long Rest](resting.md), or are measured in rounds (up to 10 rounds).
  - Most spells with a duration of more than one minute in D&D 5E have been modified to last until taking a Long Rest.
- [Scrolls](../items/consumables/scrolls.md) can be used by any character, regardless of their class, level or mental ability scores. No ability check is needed to successfully cast a scroll.
  - The attack modifier and save DC for scroll spells cast by a character without a spellcasting feature are determined using [Intelligence](abilities/intelligence.md) for [Fighters](../classes/fighter.md) and [Rogues](../classes/rogue.md), [Wisdom](abilities/wisdom.md) for [Monks](../classes/monk.md), and [Charisma](abilities/charisma.md) for [Barbarians](../classes/barbarian.md).
- A character with at least one level in [Wizard](../classes/wizard.md) can [transcribe](transcribing-scrolls.md) scrolls of any level up to which they have spell slots. For example, a character with 1 level in Wizard and 3 levels in [Cleric](../classes/cleric.md) can learn level 2 wizard spells by transcribing them from scrolls, since their [effective spellcasting level](../spells/spells.md) is 3, granting them [Level 2 Spell Slots](../spells/spells.md).
- Cantrips get their second upgrade when reaching level 10 instead of level 11, e.g., [Fire Bolt](../spells/level-0/fire-bolt.md) deals 3d10 damage by level 10. The only exception is [Booming Blade](../spells/level-0/booming-blade.md), which gets its final upgrade at level 11 instead.
- No spells of 7th level or higher are available, as 7th level spell slots are generally first acquired at class level 13 and BG3's level cap is 12. Similarly, no spells of 6th level list any upcasting benefits.
- Summoning spells such as [Conjure Elemental](../spells/level-5/conjure-elemental.md) or [Animate Dead](../spells/level-3/animate-dead.md) which last more than one minute do not require [Concentration](concentration.md) and last until the next [Long Rest](resting.md). It is possible for one character to have multiple summons actively out at once, as long as each was summoned from a different spell.
  - Several spells which create mobile effects, such as [Mage Hand](../spells/level-0/mage-hand.md), create summoned creatures. These have their own initiative, ability scores, AC, saving throws, hit points, and actions. As such, they move on their own initiative rather than having to use the caster's actions, and can be defeated in combat.
- [Concentration](concentration.md) on a spell is automatically broken, without a saving throw, if the caster becomes [Prone](../conditions/prone.md) for any reason.
  - The lack of a saving throw for this makes knocking a spellcaster over often a more reliable way of breaking their concentration than damaging them.
- Spells which allow multiple attack rolls against separate targets (such as [Scorching Ray](../spells/level-2/scorching-ray.md), or [Eldritch Blast](../spells/level-0/eldritch-blast.md) at level 5+) require all of the targets to be selected before casting the spell. As clarified in the *Sage Advice Compendium*, in 5E the caster is allowed to target, roll, and resolve each attack separately before choosing the target for the next one.

### Reaction spells

When choosing whether to use a reaction, players have access to more information than they normally would in D&D 5E. For example:

- When choosing whether to use a reaction that can modify the result of an attack roll or impose advantage or disadvantage, the player is told the result of the attack roll, the required roll needed for a hit, and whether the attack roll was a critical hit or miss.
- One can choose to use a reaction that imposes advantage or disadvantage after the check or save is first rolled.
- When choosing whether to use a reaction that can modify the result of another creature's spell, the player is told the name of the spell being cast, whether or not it was upcast, the spell DC, and the result of any saving throw (if applicable).
  - The spell description does not show its upcasted level, but astute observation allows one to work around this if they know the original spell's effect compared with the upcast effect. Example: [Ray of Sickness](../spells/level-1/ray-of-sickness.md) deals 2d8 [Poison](damage-types/poison.md) at level 1, but if the spell's description shows it dealing 5d8 [Poison](damage-types/poison.md), one can surmise it was upcast to level 4.
  - No [Arcana](skills/arcana.md) check is needed to identify the spell being cast.

## Cantrips

| Spell name | Range and duration changes | Other changes |
|---|---|---|
| [Acid Splash](../spells/level-0/acid-splash.md) | Does not target, instead AoE: 2 m (7 ft) Radius. | - |
| [Blade Ward](../spells/level-0/blade-ward.md) | - | Added to the [Cleric](../classes/cleric.md) spell list. While the spell's description says two turns, it is effectively until the end of the caster's next turn. This is because the spell's duration includes the turn on which it was cast. |
| [Bone Chill](../spells/level-0/bone-chill.md) | - | Renamed (the 5E name is Chill Touch, which is misleading since its range is not touch and it does not deal cold damage). Undead have disadvantage on attacks against any target for a round. Prevents the target from using the [Help](../features/actions/help.md) action to assist a [Downed](../conditions/downed.md) character. |
| [Booming Blade](../spells/level-0/booming-blade.md) | - | Initiates or is used as part of an attack action, so additional attacks can be made before or after casting if the caster has [Extra Attack](../features/passive/extra-attack.md). |
| [Dancing Lights](../spells/level-0/dancing-lights.md) | Reduced Range: 18 m (60 ft). Increased AoE: 9 m (30 ft) Radius.Increased Duration: Until [long rest](resting.md) ([Concentration](concentration.md)). | Only creates one light. The entire area is bright light. Cannot be moved by the caster. |
| [Eldritch Blast](../spells/level-0/eldritch-blast.md) | Reduced Range: 18 m (60 ft). | - |
| [Fire Bolt](../spells/level-0/fire-bolt.md) | Reduced Range: 18 m (60 ft). | - |
| [Friends](../spells/level-0/friends.md) | - | Caster loses 10 reputation with whomever they cast Friends on when the spell ends in Balanced [difficulty](difficulty.md) and above. This can sometimes be avoided by casting Friends while under effects of [Disguise Self](../spells/level-1/disguise-self.md), except against playable [Origins](../character-creation/origins.md). |
| [Guidance](../spells/level-0/guidance.md) | - | The bonus is automatically applied to all applicable checks until the spell ends. Using it again resets the duration and does not end the spell. It can be (re)cast during conversation without consequence. |
| [Light](../spells/level-0/light.md) | Increased Duration: Until [long rest](resting.md). Increased AoE: 7.5 m (25 ft) Radius. | The entire area is bright light. |
| [Mage Hand](../spells/level-0/mage-hand.md) | Increased Range: 18 m (60 ft). Increased Duration: Until [long rest](resting.md) for [Arcane Tricksters](../classes/subclasses/arcane-trickster.md). | Can only be cast once per short rest. The hand is a summoned creature which can use the [Shove](../features/actions/shove.md) and [Throw](../features/actions/throw.md) actions. If it is invisible, its invisibility is on the same basis as the spell [Invisibility](../disambiguation/invisibility-disambiguation.md) (albeit with unlimited duration), so for example it becomes visible after it picks a pocket. |
| [Minor Illusion](../spells/level-0/minor-illusion.md) | Increased Range: 18 m (60 ft). | Does not break stealth to cast. The spell is limited to making a distraction which NPCs may move or turn towards to investigate. The illusion is limited only to a cat that meows once. |
| [Poison Spray](../spells/level-0/poison-spray.md) | - | - |
| [Produce Flame](../spells/level-0/produce-flame.md) | Increased Duration: Until [long rest](resting.md). Increased AoE: 9 m (30 ft) Radius. | Added to the [Cleric](../classes/cleric.md) spell list. All of the area is bright light. |
| [Ray of Frost](../spells/level-0/ray-of-frost.md) | - | Can freeze a [Water](surfaces/water-surface.md) or [Blood](https://bg3.wiki/wiki/Blood_(surface)) surface to become an [Ice](surfaces/ice.md) surface. Hitting a target standing on such a surface will also freeze said surface and force everyone standing in it to roll a Dexterity saving throw or be knocked prone. |
| [Resistance](../spells/level-0/resistance-cantrip.md) | - | The bonus to saving throws is automatically applied to all applicable saving throws until the spell ends. Using it once does not end the spell. Can be used in conversations when a dialogue choice triggers a saving throw. |
| [Sacred Flame](../spells/level-0/sacred-flame.md) | - | - |
| [Shillelagh](../spells/level-0/shillelagh.md) | - | - |
| [Shocking Grasp](../spells/level-0/shocking-grasp.md) | - | Can target objects as well as creatures. |
| [Thaumaturgy](../spells/level-0/thaumaturgy.md) | Reduced Range: Self. | Grants advantage on [Intimidation](skills/intimidation.md) and [Performance](skills/performance.md) checks. Can be used during a conversation if an option using one of these skills is selected. |
| [Thorn Whip](../spells/level-0/thorn-whip.md) | - | - |
| [True Strike](../spells/level-0/true-strike.md) | Increased Range: 18 m (60 ft). | While the spell's description says two turns, it is effectively until the end of the caster's next turn. This is because the spell's duration includes the turn on which it was cast. Affects the next attack regardless of which turn it is on. |
| [Vicious Mockery](../spells/level-0/vicious-mockery.md) | - | The spell causes the caster to make a verbal quip which is voice acted, chosen randomly from a list of several. |

## First level spells

| Spell name | Range and duration changes | Other changes |
|---|---|---|
| [Animal Friendship](../spells/level-1/animal-friendship.md) | Increased Range: 18 m (60 ft). Reduced Duration: 10 turns. | Once the spell ends, the creature knows it was charmed and might attack the spellcaster. |
| [Armour of Agathys](../spells/level-1/armour-of-agathys.md) | Increased Duration: Until [long rest](resting.md). | - |
| [Arms of Hadar](../spells/level-1/arms-of-hadar.md) | - | - |
| [Bane](../spells/level-1/bane-spell.md) | - | - |
| [Bless](../spells/level-1/bless.md) | - | - |
| [Burning Hands](../spells/level-1/burning-hands.md) | Increased AoE: 5 m (17 ft) Cone. | - |
| [Charm Person](../spells/level-1/charm-person.md) | Increased Range: 18 m (60 ft). Reduced Duration: 10 turns. | On Explorer and higher [difficulty](difficulty.md) the caster loses reputation with whomever this spell is cast on when the spell ends. This can sometimes be avoided by casting Charm Person while under the effects of [Disguise Self](../spells/level-1/disguise-self.md). |
| [Chromatic Orb](../spells/level-1/chromatic-orb.md) | Reduced Range: 18 m (60 ft). AoE: 2 m (7 ft) Radius. | The spell only deals 3d8 damage if [thunder](damage-types/thunder.md) damage is selected. If one chooses any of the other damage types, it deals 2d8 damage to the target and creates a relevant surface in the AOE at the target's feet. |
| [Colour Spray](../spells/level-1/colour-spray.md) | - | Hit point total fixed at 33 hp + 11 hp per upcast level (the average of 6d10+2d10 per level). |
| [Command](../spells/level-1/command.md) | - | The only available options are the ones listed in the spell's description. Except for [Command: Drop](https://bg3.wiki/wiki/Command:_Drop), the affected creature cannot take actions or reactions. • In particular, they cannot [Dash](../features/actions/dash.md) if commanded to Approach or Flee. |
| [Compelled Duel](../spells/level-1/compelled-duel.md) | Reduced Duration: 3 turns. | The spell does not restrict the caster's actions or movement. If cast by an enemy on a player-controlled character, control of the target character is lost and they spend their turns attacking the caster to the best of their ability. |
| [Create or Destroy Water](../spells/level-1/create-or-destroy-water.md) | AoE: 4 m (13 ft) Radius + 2 m (7 ft) per upcast level. | The option to fill or destroy water from a container is not implemented. Create Water creates a [Water](surfaces/water-surface.md) surface and causes creatures in the area to acquire the [Wet](../conditions/wet.md) condition, while Destroy Water removes Water and [Grease](surfaces/grease-surface.md) surfaces and the Wet condition. Create Water also removes blood and dirt from characters and puts out fires. |
| [Cure Wounds](../spells/level-1/cure-wounds.md) | - | - |
| [Disguise Self](../spells/level-1/disguise-self.md) | Increased Duration: Until [long rest](resting.md). | This became a [ritual](../spells/spells.md) spell. Caster must choose from 32 preset appearances, none of which resemble any of the game's NPCs. Using a disguise of a small enough size category allows an affected character to access areas that only smaller creatures normally can, and the disguise can allow for magical effects which depend on race such as the [Dwarven Thrower](../equipment/weapons/dwarven-thrower.md), making it function more like a weak version of True Polymorph. |
| [Dissonant Whispers](../spells/level-1/dissonant-whispers.md) | - | Inflicts the [Frightened](../conditions/frightened.md) condition, which immobilizes the creature. |
| [Divine Favour](../spells/level-1/divine-favour.md) | Reduced Duration: 3 turns. | - |
| [Enhance Leap](../spells/level-1/enhance-leap.md) | - | Renamed from 'Jump' to avoid confusion with the action [Jump](../features/actions/jump.md). Became a [ritual](../spells/spells.md) spell. Only affects the caster's *base jump distance*. Any other modifiers which increase jump distance (such as the benefits of [Athlete](../feats/feats.md) and [Advanced Unarmoured Movement](../features/passive/advanced-unarmoured-movement.md)) are not tripled. |
| [Ensnaring Strike](../spells/level-1/ensnaring-strike.md) | - | This is part of the attack action, and only consumes the bonus action and spell slot if the attack hits. The [Help](../features/actions/help.md) action automatically frees the target with no check required. |
| [Entangle](../spells/level-1/entangle.md) | AoE: 3 m (10 ft) Radius (circle). | Creatures can be restrained each turn they are in the spell area. |
| [Expeditious Retreat](../spells/level-1/expeditious-retreat.md) | Increased Duration: Until [long rest](resting.md) ([Concentration](concentration.md)). | - |
| [Faerie Fire](../spells/level-1/faerie-fire.md) | AoE: 6 m (20 ft) Radius (circle). | Although the visual effect is applied to objects in the target area, it provides no actual benefit, as attacks against objects automatically hit in BG3. |
| [False Life](../spells/level-1/false-life.md) | Increased Duration: Until [long rest](resting.md). | Grants a flat 7 temporary hit points (average of 1d4+4 rounded up). Upcasting is unchanged. |
| [Feather Fall](../spells/level-1/feather-fall.md) | Reduced AoE: 9 m (30 ft) Radius. | Feather fall becomes a [Bonus Action](resources.md) to cast in most scenarios, meaning it has to be cast *before* it's needed, but there are some cutscenes where one may use the spell as well. Became a [ritual](../spells/spells.md) spell. |
| [Find Familiar](../spells/level-1/find-familiar.md) | - | Casting time is instant, and can only be cast while out of combat. Limited to cat, crab, frog, rat, raven, and spider unless a class feature like [Pact of the Chain](../classes/warlock.md) grants additional options. The caster can also directly control the familiar. It can attack (which does not use the caster's reaction), and have special moves with unique effects. It cannot deliver the caster's touch spells. |
| [Fog Cloud](../spells/level-1/fog-cloud.md) | Reduced Range: 18 m (60 ft). Increased Duration: Until [long rest](resting.md) ([Concentration](concentration.md)).Decreased AoE: 4.5 m (15 ft) Radius + 2 m (7 ft) per upcast level. | The cloud cannot be dispersed by wind. |
| [Goodberry](../spells/level-1/goodberry.md) | Duration: Until [long rest](resting.md). | Only 4 berries are summoned, but they each restore 1d4 hit points rather than just 1, and can be eaten as a bonus action rather than an action. |
| [Grease](../spells/level-1/grease.md) | AoE: 4 m (13 ft) Radius [Grease](surfaces/grease-surface.md) surface. | The grease can be set on fire, which turns it into a [Fire](surfaces/fire-surface.md) surface (dealing damage to creatures and objects in it) and also ends the spell. It can also be washed away with water from any source. |
| [Guiding Bolt](../spells/level-1/guiding-bolt.md) | Reduced Range: 18 m (60 ft). | - |
| [Hail of Thorns](../spells/level-1/hail-of-thorns.md) | Slightly increased AoE: 2 m (7 ft) Radius. | Concentration is not required. Does not function with Extra Attack, unlike other spells which involve a weapon attack. |
| [Healing Word](../spells/level-1/healing-word.md) | - | - |
| [Hellish Rebuke](../spells/level-1/hellish-rebuke.md) | Unlimited range. | - |
| [Hex](../spells/level-1/hex.md) | Increased Duration: Until [long rest](resting.md) ([Concentration](concentration.md)). Reduced Range: 18 m (60 ft). | - |
| [Hunter's Mark](../spells/level-1/hunters-mark.md) | Increased Duration: Until [long rest](resting.md) ([Concentration](concentration.md)). Reduced Range: 18 m (60 ft). | - |
| [Ice Knife](../spells/level-1/ice-knife.md) | Slightly increased AoE: 2 m (7 ft) Radius. | Creates an [Ice](surfaces/ice.md) surface in the affected area. |
| [Inflict Wounds](../spells/level-1/inflict-wounds.md) | - | - |
| [Longstrider](../spells/level-1/longstrider.md) | Increased Duration: Until [long rest](resting.md). | Became a **[Ritual](../spells/spells.md)** spell. Uniquely among BG3 spells, it can be cast at a higher level when ritual casting. |
| [Mage Armour](../spells/level-1/mage-armour.md) | Increased Duration: Until [long rest](resting.md). | - |
| [Magic Missile](../spells/level-1/magic-missile.md) | Reduced Range: 18 m (60 ft). | - |
| [Protection from Evil and Good](../spells/level-1/protection-from-evil-and-good.md) | Increased Duration: Until [long rest](resting.md) ([Concentration](concentration.md)). | The spell negates existing conditions. Despite the tooltip, it does not help against [Charmed](../conditions/charmed.md). |
| [Ray of Sickness](../spells/level-1/ray-of-sickness.md) | - | The target gets a saving throw against the [Poisoned](../conditions/poisoned.md) condition. While the spell's description says two turns, it is effectively until the end of the caster's next turn. This is because the spell's duration includes the turn on which it was cast. |
| [Sanctuary](../spells/level-1/sanctuary.md) | Increased Range: 18 m (60 ft). | Enemies cannot target the warded creature for the duration of the spell and they are not permitted a save to attack the protected creature. If the warded creature attacks, they get the [Sanctuary Blocked](https://bg3.wiki/wiki/Sanctuary_Blocked) condition for 1 turn, which prevents them for being targeted by this spell. |
| [Searing Smite](../spells/level-1/searing-smite.md) | - | This is part of the attack action; it only consumes the bonus action and spell slot if the attack connects. |
| [Shield](../spells/level-1/shield-spell.md) | - | There is no prompt for the reaction unless the additional AC will make the attack miss. |
| [Shield of Faith](../spells/level-1/shield-of-faith.md) | Increased Duration: Until [long rest](resting.md) ([Concentration](concentration.md)). | - |
| [Sleep](../spells/level-1/sleep.md) | Reduced Range: 18 m (60 ft). Reduced Duration: 2 turns. | Hit point total fixed at 24 hp + 8 hp per upcast level. This is slightly more than the average of 5d8+2d8/level at 1st and 2nd level, and slightly less at 3rd level and higher. |
| [Speak with Animals](../spells/level-1/speak-with-animals.md) | Increased Duration: Until [long rest](resting.md). | Owlbears are classified as beasts in BG3, so this spell allows the caster to communicate with them. |
| [Tasha's Hideous Laughter](../spells/level-1/tashas-hideous-laughter.md) | Increased Range: 18 m (60 ft). |  |
| [Thunderous Smite](../spells/level-1/thunderous-smite.md) | - | This is part of the attack action, and only consumes the bonus action and spell slot if the attack connects. Unlike the other Smite spells, [Thunderous Smite](../spells/level-1/thunderous-smite.md) does not require concentration, since BG3 applies that to the persistent effect, which this spell does not have. The target always gets pushed back 10 feet on hit, and the save is only to resist falling prone. |
| [Thunderwave](../spells/level-1/thunderwave.md) | Slightly increased AoE: 5 m (17 ft) Cube. | - |
| [Witch Bolt](../spells/level-1/witch-bolt.md) | Increased Range: 18 m (60 ft). | - |
| [Wrathful Smite](../spells/level-1/wrathful-smite.md) | Reduced Duration: 2 turns ([Concentration](concentration.md)). | This is part of the attack action, and only consumes the bonus action and spell slot if the attack connects. The target cannot use an action to remove the condition. |

## Second level spells

| Spell name | Range and duration changes | Other changes |
|---|---|---|
| [Aid](../spells/level-2/aid.md) | Increased Duration: Until [long rest](resting.md). Doesn't target, instead AoE: 9 m (30 ft) Radius. | [Downed](../conditions/downed.md) allies heal an additional 1 hit point, similar to a [Help](../features/actions/help.md) action. |
| [Arcane Lock](../spells/level-2/arcane-lock.md) | Reduced Duration: 10 turns. | Renders the target immune to the [Knock](../spells/level-2/knock.md) spell. |
| [Barkskin](../spells/level-2/barkskin.md) | Increased Duration: Until [long rest](resting.md) ([Concentration](concentration.md)). | - |
| [Blindness](../spells/level-2/blindness.md) | Increased Range: 18 m (60 ft). | Deafness is not an option; the target can only be [Blinded](../conditions/blinded.md). |
| [Blur](../spells/level-2/blur.md) | - | - |
| [Branding Smite](../spells/level-2/branding-smite.md) | - | This is part of the attack action, and only consume the bonus action and spell slot if the attack lands. The concentration is to maintain the [Branding Smite](https://bg3.wiki/wiki/Branding_Smite_(condition)) condition on the target. |
| [Calm Emotions](../spells/level-2/calm-emotions.md) | - | The spell only includes the option to make humanoids in the area immune to the [Frightened](../conditions/frightened.md) and [Charmed](../conditions/charmed.md) conditions. It also affects non-humanoids and deactivates (and prevents further activation of) the [Rage](../features/actions/rage.md) ability used by [Barbarians](../classes/barbarian.md) and certain other creatures. |
| [Cloud of Daggers](../spells/level-2/cloud-of-daggers.md) | Slightly increased AoE: 2 m (7 ft) Radius (circle). | - |
| [Crown of Madness](../spells/level-2/crown-of-madness.md) | Duration is reduced to three rounds. | Does not require the caster to use their action to control the target. The target automatically attacks the closest creature to them. |
| [Darkness](../spells/level-2/darkness.md) | Reduced Duration: 10 turns. Can only be targetted on a point, and cannot target an object. | - |
| [Darkvision](../spells/level-2/darkvision-spell.md) | Increased Duration: Until [long rest](resting.md). Decreased AoE: 12 m (40 ft) Radius. | The decreased range of the darkvision is in line with reductions to the racial [Darkvision](../features/passive/darkvision.md) features. |
| [Detect Thoughts](../spells/level-2/detect-thoughts.md) | Increased Duration: Until [long rest](resting.md) ([Concentration](concentration.md)). | There are dialogue prompts to use Detect Thoughts at specific instances. This became a [ritual](../spells/spells.md) spell (and is cast as one in dialogue). |
| [Enhance Ability](../spells/level-2/enhance-ability.md) | Increased Duration: Until [long rest](resting.md) ([Concentration](concentration.md)). | [Bear's Endurance](https://bg3.wiki/wiki/Bear's_Endurance) gives a fixed 7 temporary hit points (average of 2d6). [Cat's Grace](../spells/level-2/cats-grace.md) gives resistance to falling damage. |
| [Enlarge/Reduce](../spells/level-2/enlarge-reduce.md) | - | The weight changes according to whether the caster uses [Enlarge](../spells/level-2/enlarge.md) or [Reduce](https://bg3.wiki/wiki/Reduce), but the formula for determining the new weight of the affected creature is different. |
| [Enthrall](../spells/level-2/enthrall.md) | Reduced Range: 6 m (20 ft). | - |
| [Flame Blade](../spells/level-2/flame-blade.md) | Increased Duration: Until [long rest](resting.md) ([Concentration](concentration.md)). | The blade can be equipped or unequipped, but cannot leave the caster's inventory. |
| [Flaming Sphere](../spells/level-2/flaming-sphere.md) | - | The sphere is a summoned creature and moves using its own movement. It leaves behind a [Fire](surfaces/fire-surface.md) surface wherever it moves. |
| [Gust of Wind](../spells/level-2/gust-of-wind.md) | Reduced AoE: 12 m (40 ft) Line. Reduced Duration: Instantaneous. | Since the spell is instantaneous, its direction cannot be changed after the fact. The [Off Balance](../conditions/off-balance.md) condition it imposes does not affect any creature's movement speed. |
| [Heat Metal](../spells/level-2/heat-metal.md) | - | If a target has a metal weapon and metal armour then this spell prioritizes the weapon. If armour is targeted, it cannot be removed. |
| [Hold Person](../spells/level-2/hold-person.md) | - | The spell itself is not changed, but the range for automatic critical hits is increased to 10 ft (3 m) for *all* [Paralysed](../conditions/technical/paralyzed-status-group.md)-type conditions which include this effect. |
| [Invisibility](../spells/level-2/invisibility-spell.md) | Reduced Duration: 10 turns. | - |
| [Knock](../spells/level-2/knock.md) | - | Cannot be used to open something which has had [Arcane Lock](../spells/level-2/arcane-lock.md) cast on it. |
| [Lesser Restoration](../spells/level-2/lesser-restoration.md) | - | Can also remove [disease conditions](../conditions/technical/diseased-status-group.md). (Deafened condition is not implemented.) |
| [Magic Weapon](../spells/level-2/magic-weapon.md) | Increased Duration: Until [long rest](resting.md) ([Concentration](concentration.md)). | Can be applied to a weapon that is already magical, and stacks with any magical bonuses from that weapon. Cannot be applied to ranged weapons. |
| [Melf's Acid Arrow](../spells/level-2/melfs-acid-arrow.md) | Reduced Range: 18 m (60 ft). | Creates an [Acid](surfaces/acid-surface.md) surface in a 7 ft (2 m) radius circle on the ground under the target in addition to its other effects. |
| [Mirror Image](../spells/level-2/mirror-image.md) | - | The spell still grants three illusory duplicates, but each gives the caster a +3 bonus to AC. Each time an attack misses, one of these duplicates disappears. |
| [Misty Step](../spells/level-2/misty-step.md) | Increased Range: 18 m (60 ft). | - |
| [Moonbeam](../spells/level-2/moonbeam.md) | Reduced Range: 18 m (60 ft). Reduced AoE: 1 m (3 ft) Radius. | Shapechangers do not have disadvantage on the saving throw, and are not reverted to their original form if they fail. |
| [Pass Without Trace](../spells/level-2/pass-without-trace.md) | Increased Duration: Until [long rest](resting.md) ([Concentration](concentration.md)). | - |
| [Phantasmal Force](../spells/level-2/phantasmal-force.md) | - | Cannot be used as a general illusion spell, only for dealing damage. The target cannot make Investigation checks to end the spell. The flavourful aspects of the spell are replaced by changing the damage type on subsequent turns from [Psychic](damage-types/psychic.md) to the damage type that affected it last. |
| [Prayer of Healing](../spells/level-2/prayer-of-healing.md) | - | Casting time is instant, and can only be cast while out of combat. |
| [Protection from Poison](../spells/level-2/protection-from-poison.md) | Increased Duration: Until [long rest](resting.md). | Neutralizes all poisons affecting the targets. |
| [Scorching Ray](../spells/level-2/scorching-ray.md) | Reduced Range: 18 m (60 ft). | - |
| [See Invisibility](../spells/level-2/see-invisibility.md) | Increased Duration: Until [long rest](resting.md). | Does not provide the ability to see into the Ethereal Plane, which in general is not implemented in BG3. |
| [Shadow Blade](../spells/level-2/shadow-blade.md) | Increased Duration: Until [long rest](resting.md). | The summoned blade does not have the [Thrown](../equipment/weapon-properties/thrown.md) property and does not require concentration to maintain. It can be unequipped (and remains in the character's inventory until the spell ends), but not dropped. |
| [Shatter](../spells/level-2/shatter.md) | - | - |
| [Silence](../spells/level-2/silence.md) | Reduced Range: 18 m (60 ft). | Inflicts [Silenced](../conditions/silenced.md) on affected entities. Although spell components are not implemented in BG3, some spells *can* explicitly be cast while Silenced; these are generally spells which lack verbal components in 5E. |
| [Spiritual Weapon](../spells/level-2/spiritual-weapon.md) | - | The weapon is a summoned creature. Upcasting the spell adds 8 HP for every 2 extra slot levels, in addition to the damage increase. Only one can be summoned by each caster at a time. A limited set of weapon types are available: greataxe, greatsword, halberd, maul, spear, and trident. The weapon can use the [weapon actions](../features/actions/weapon-actions.md) associated with the selected weapon type. However, the save DC for these is fairly low (fixed at 12) and they do not scale with the spell slot level or any of the caster's stats. |
| [Spike Growth](../spells/level-2/spike-growth.md) | Reduced Range: 18 m (60 ft). Increased Duration: Until [long rest](resting.md) ([Concentration](concentration.md)). |  |
| [Warding Bond](../spells/level-2/warding-bond.md) | Increased Duration: Until [long rest](resting.md) | Does not end if the caster and the target move too far apart. |
| [Web](../spells/level-2/web.md) | Increased Duration: Until [long rest](resting.md) ([Concentration](concentration.md)). | Creates a [Web](surfaces/web-surface.md) surface which can be destroyed with fire damage. Although a Web does not cause falling damage if a creature falls *onto* it from any height, falling *through* one from a sufficient height does not prevent damage from impacting the ground beneath it. The web surface applies [Enwebbed](../conditions/enwebbed.md), which has the same mechanical effects as [Restrained](../conditions/restrained.md), except that the appropriate monsters are immune to it. |

## Third level spells

| Spell name | Range and duration changes | Other changes |
|---|---|---|
| [Animate Dead](../spells/level-3/animate-dead.md) | - | The caster can choose between a zombie or skeleton with each cast, ignoring the condition of the remains. At higher levels the caster can raise more corpses, or choose to raise ghouls or flying ghouls instead. All creatures have different stat blocks than those in the *Monster Manual* (see the spell's page for details). |
| [Beacon of Hope](../spells/level-3/beacon-of-hope.md) | - | - |
| [Bestow Curse](../spells/level-3/bestow-curse.md) | Decreased duration when upcast: 20 turns at level 4, 50 turns at level 5, 100 turns at level 6 ([Concentration](concentration.md) in all cases). | When cast with a 5th or 6th level slot, the spell still requires concentration. |
| [Blinding Smite](../spells/level-3/blinding-smite.md) | - | Concentration is not required to maintain the [Blinded](https://bg3.wiki/wiki/Blinded_(Blinding_Smite)) status on the target. |
| [Blink](../spells/level-3/blink.md) | - | Ends concentration effects on others (e.g., [Haste](../spells/level-3/haste.md), [Invisibility](../disambiguation/invisibility-disambiguation.md)) when ethereal. |
| [Call Lightning](../spells/level-3/call-lightning.md) | Reduced Range: 18 m (60 ft). Increased AoE: 2 m (7 ft) Radius.Reduced Duration: 10 turns. | Casting the spell does not involve creating a cloud, so it can be cast anywhere, including indoors. |
| [Counterspell](../spells/level-3/counterspell.md) | - | - |
| [Crusader's Mantle](../spells/level-3/crusaders-mantle.md) | - | Also affects neutral creatures. |
| [Daylight](../spells/level-3/daylight.md) | Reduced AoE: 50 m (167 ft) Radius. | The spell can only target a point or a weapon, but not other objects. The spell's light is considered sunlight; this is relevant for certain creature traits such as [Sunlight Sensitivity](https://bg3.wiki/wiki/Sunlight_Sensitivity). |
| [Elemental Weapon](../spells/level-3/elemental-weapon.md) | - | - |
| [Fear](../spells/level-3/fear.md) | Reduced Duration: 3 turns. | - |
| [Feign Death](../spells/level-3/feign-death.md) | Reduced Duration: 10 turns. | The effect can be removed using the [Help](../features/actions/help.md) action. |
| [Fireball](../spells/level-3/fireball.md) | Reduced Range: 18 m (60 ft). Reduced AoE: 4 m (13 ft) Radius. | - |
| [Gaseous Form](../spells/level-3/gaseous-form.md) | Increased Duration: Until [long rest](resting.md) ([Concentration](concentration.md)). | Does not reduce the target's movement speed. The game considers the target to be Tiny in size, which allows them to fit through small spaces. |
| [Glyph of Warding](../spells/level-3/glyph-of-warding.md) | Increased Range: 9 m (30 ft). Fixed AoE: 4 m (13 ft) Radius. | Casting time reduced to 1 [Action](resources.md), making it useful in combat. The caster may select from the Explosive Runes option with any of the associated damage types, or use glyphs which cause creatures to fall asleep or get pushed away. There is no generic option to have the glyph trigger a spell of the caster's choice. |
| [Grant Flight](../spells/level-3/grant-flight.md) | Reduced Duration: 10 turns. | Renamed to avoid confusion with the [Fly](../features/actions/fly-class-action.md) action. The target's movement speed increases to 60 ft (18 m) and they can fly between two points, but must end each move on the ground. |
| [Haste](../spells/level-3/haste.md) | - | The extra action from the [Hastened](../conditions/hastened-condition.md) condition can be used to take any action, even multiple attacks with [Extra Attack](../features/passive/extra-attack.md) (except in honour mode, where only a single extra attack is possible). The [Lethargic](../conditions/lethargic.md) condition applied after the spell ends also prevents the target from taking reactions. |
| [Hunger of Hadar](../spells/level-3/hunger-of-hadar.md) | Reduced Range: 18 m (60 ft). | - |
| [Hypnotic Pattern](../spells/level-3/hypnotic-pattern.md) | Reduced Duration: 2 turns. Reduced Range: 18 m (60 ft). | The effect can be ended with a [Bonus Action](resources.md). |
| [Lightning Arrow](../spells/level-3/lightning-arrow.md) | Reduced Duration: Instantaneous. | Uses a ranged spell attack for the primary damage rather than being combined with a ranged weapon attack. If the attack misses, the target takes no damage. Does not cost a [Bonus Action](resources.md) and does not require concentration. Does not function with [Extra Attack](../features/passive/extra-attack.md). |
| [Lightning Bolt](../spells/level-3/lightning-bolt.md) | - | - |
| [Mass Healing Word](../spells/level-3/mass-healing-word.md) | Doesn't target, instead AoE: 18 m (60 ft) Radius centred on caster. | - |
| [Plant Growth](../spells/level-3/plant-growth.md) | Reduced Range: 18 m (60 ft). Reduced AoE: 6 m (20 ft) Radius. | There is no option for the caster to choose degrees of movement restriction; creatures traversing the affected area on foot always expend quadruple movement. The spell ends if it is hit by any fire damage. |
| [Protection from Energy](../spells/level-3/protection-from-energy.md) | Increased Duration: Until [long rest](resting.md). | - |
| [Remove Curse](../spells/level-3/remove-curse.md) | - | Attunement is not implemented in BG3, so there are no cursed items which require attunement. |
| [Revivify](../spells/level-3/revivify.md) | Increased Range: 9 m (30 ft). AoE: 9 m (30 ft) Radius. The target returns to life with 1 hp at the location selected within the AOE. | No time limit. The condition of the body is not a factor; in this way Revivify functions more like the 9th level spell True Resurrection. If the character's body is lost upon death (e.g., by falling into a chasm), a blue flame representing them spawns in their place, and can be used as a target for Revivify. The spell can only be used on [companions](../characters/companions.md) or the player character. |
| [Sleet Storm](../spells/level-3/sleet-storm.md) | Reduced Range: 18 m (60 ft). Reduced AoE: 9 m (30 ft) Radius. | Creates an [Ice](surfaces/ice.md) surface in the area, which is not heavily obscured. Fire damage melts away the ice surface, but it returns if the caster continues to concentrate. |
| [Slow](../spells/level-3/slow.md) | Reduced Range: 18 m (60 ft). | - |
| [Speak with Dead](../spells/level-3/speak-with-dead.md) | Increased Duration: Until [long rest](resting.md). | Became a [ritual](../spells/spells.md) spell. Can be recast for free while it lasts (so using it a second time from an item does not require a long rest or another scroll). Corpses that have substantial dialogue are highlighted in green while the spell lasts. The creature will still not talk with their killer, but one can usually get around this by using [Disguise Self](../spells/level-1/disguise-self.md). Each corpse can only be subject to the spell once; waiting 10 days does not allow it to be questioned again. The corpse is considered to have lost its mouth (and therefore cannot speak) if it was killed by acid, fire, lightning, necrotic, or radiant damage. Some corpses (e.g., mind flayers and myconids) communicate in ways other than speaking. |
| [Spirit Guardians](../spells/level-3/spirit-guardians.md) | Reduced AoE: 3 m (10 ft) Radius. Reduced Duration: 10 turns. | Alignment is not implemented in BG3; instead the damage type is chosen by the caster when the spell is cast. |
| [Stinking Cloud](../spells/level-3/stinking-cloud.md) | Reduced Range: 18 m (60 ft). | Cannot be dispersed with [Gust of Wind](../spells/level-2/gust-of-wind.md) or the like. |
| [Vampiric Touch](../spells/level-3/vampiric-touch.md) | - | - |
| [Warden of Vitality](../spells/level-3/warden-of-vitality.md) | - | Renamed (the 5E equivalent is Aura of Vitality). |

## Fourth level spells

| Spell name | Range and duration changes | Other changes |
|---|---|---|
| [Banishment](../spells/level-4/banishment.md) | Reduced Duration: 2 rounds turns. | Does not have the secondary effect of permanently banishing extraplanar entities (e.g., celestials, fiends) at the end of the spell. |
| [Blight](../spells/level-4/blight.md) | - | - |
| [Confusion](../spells/level-4/confusion.md) | Reduced Duration: 3 turns. Increased AoE: 6 m (20 ft) Radius. | Does not affect allies. |
| [Conjure Minor Elemental](../spells/level-4/conjure-minor-elemental.md) | Increased Duration: Until [long rest](resting.md) (concentration not required). | Renamed from plural name. Upcasting grants no benefit. Effect limited to 1–2 units. |
| [Conjure Woodland Being](../spells/level-4/conjure-woodland-being.md) | Increased Duration: Until [long rest](resting.md) (concentration not required). | Renamed from plural name. Upcasting grants no benefit. Effect limited to 1 dryad. |
| [Death Ward](../spells/level-4/death-ward.md) | Increased Range: 1.5 m (5 ft). Increased Duration: Until [long rest](resting.md). | Effect protecting from non-damaging instant death is removed. |
| [Dimension Door](../spells/level-4/dimension-door.md) | Reduced Range: 50 m (167 ft). Line of sight only. | When teleporting with another creature, they must be Medium or smaller. |
| [Dominate Beast](../spells/level-4/dominate-beast.md) | - | Upcasting grants no benefit. Target does not get [Advantage](advantage.md) on the save from being in combat. |
| [Evard's Black Tentacles](../spells/level-4/evards-black-tentacles.md) | Reduced Range: 18 m (60 ft). | Creatures must make [Strength](abilities/strength.md) [Saving Throws](saving-throws.md) against the effect, which does not use an action. |
| [Fire Shield](../spells/level-4/fire-shield.md) | Reduced Duration: 10 turns. | Despite the tooltip, does not shed light. Cannot be dismissed as an action. |
| [Freedom of Movement](../spells/level-4/freedom-of-movement.md) | Increased Duration: Until [long rest](resting.md). | Also removes the [Stunned](../conditions/stunned.md) condition (in addition to [Paralysed](../conditions/paralysed.md) and [Restrained](../conditions/restrained.md)). Doesn't affect underwater movement, as there is none in BG3. |
| [Grasping Vine](../spells/level-4/grasping-vine.md) | - | The vine is a summoned creature. |
| [Greater Invisibility](../spells/level-4/greater-invisibility.md) | - | Whenever the affected creature does something that would end the basic [Invisibility](../disambiguation/invisibility-disambiguation.md) spell, it must make a [Stealth](skills/stealth.md) check or end the spell. The DC of the Stealth check increases with each such action. |
| [Guardian of Faith](../spells/level-4/guardian-of-faith.md) | Reduced Duration: 10 turns. | The guardian is a summoned creature which can make its attack (requiring a saving throw) on its turn. It also attacks (any number of times per round, not limited by [Reactions](resources.md)) in retaliation to being attacked. It loses hit points when it deals damage, and the spell ends early if the caster dies. |
| [Ice Storm](../spells/level-4/ice-storm.md) | Reduced Range: 18 m (60 ft). | - |
| [Otiluke's Resilient Sphere](../spells/level-4/otilukes-resilient-sphere.md) | Reduced Duration: 3 turns. | The interaction with [Disintegrate](../spells/level-6/disintegrate.md) is omitted. |
| [Phantasmal Killer](../spells/level-4/phantasmal-killer.md) | Reduced Range: 18 m (60 ft). | Inflicts the [Phantasmal Killer](https://bg3.wiki/wiki/Phantasmal_Killer_(condition)) condition, which includes both the fear effect and the ongoing psychic damage. |
| [Polymorph](../spells/level-4/polymorph.md) | Reduced Duration: 5 turns. | Excess damage does not carry over to the creature's hit points. Can only turn a creature into a sheep. |
| [Staggering Smite](../spells/level-4/staggering-smite.md) | Reduced Duration: 1 turn. | This is part of the attack action, and only consumes the bonus action and spell slot if the attack hits. concentration is to maintain the [Staggering Smite](https://bg3.wiki/wiki/Staggering_Smite_(condition)) condition. |
| [Stoneskin](../spells/level-4/stoneskin.md) | Increased Duration: Until [long rest](resting.md) ([Concentration](concentration.md)). | - |
| [Wall of Fire](../spells/level-4/wall-of-fire.md) | Reduced Range: 18 m (60 ft). Increased AoE: 36 m (120 ft) Line. | There is no option to create a circular wall. |

## Fifth level spells

| Spell name | Range and duration changes | Other changes |
|---|---|---|
| [Banishing Smite](https://bg3.wiki/wiki/Banishing_Smite_(Melee)) | - | This is part of the attack action, and only consumes the bonus action and spell slot if the attack hits. The concentration is to maintain the [Banished](../conditions/banished.md) condition. |
| [Cloudkill](../spells/level-5/cloudkill.md) | Reduced Range: 18 m (60 ft). | The caster can manually reposition the cloud as an action. |
| [Cone of Cold](../spells/level-5/cone-of-cold.md) | Reduced Range: 9 m (30 ft). | - |
| [Conjure Elemental](../spells/level-5/conjure-elemental.md) | Reduced Range: 18 m (60 ft). Increased Duration: Until [long rest](resting.md) (no concentration). | Limited to four specific types (one elemental of each type). When upcast to level 6, four stronger types become available. The conjured creature never goes hostile against those who summoned them since concentration is not required. |
| [Contagion](../spells/level-5/contagion.md) | - | - |
| [Destructive Wave](../spells/level-5/destructive-wave.md) | - | - |
| [Dispel Evil and Good](../spells/level-5/dispel-evil-and-good.md) | - | Also affects aberrations and elementals. Does not offer the option to send extraplanar creatures back to their home plane. |
| [Dominate Person](../spells/level-5/dominate-person.md) | - | Always grants full control over the target without using the caster's actions to do so. Can only be used on enemies. |
| [Flame Strike](../spells/level-5/flame-strike.md) | - | Deals 1d6 more damage of each type. Both damage types are increased when upcast. |
| [Greater Restoration](../spells/level-5/greater-restoration.md) | - | Can also remove [Cursed](../conditions/technical/cursed-status-group.md) and [Stunned](../conditions/technical/stunned-status-group.md) conditions. Eliminates all such effects on the target. |
| [Hold Monster](../spells/level-5/hold-monster.md) | Reduced Range: 18 m (60 ft). | The spell itself is not changed, but the range for automatic critical hits is increased to 10 ft (3 m) for *all* [Paralysed](../conditions/technical/paralyzed-status-group.md)-type conditions which include this effect. |
| [Insect Plague](../spells/level-5/insect-plague.md) | Reduced Range: 18 m (60 ft). | - |
| [Mass Cure Wounds](../spells/level-5/mass-cure-wounds.md) | - | - |
| [Planar Binding](../spells/level-5/planar-binding.md) | Reduced Duration: 10 turns ([Concentration](concentration.md)). | Reduced casting time: 1 [Action](resources.md). Greatly simplified; just charms the target and turns it into an allied NPC for the duration if it fails the save. Upcasting does not increase the duration. |
| [Seeming](../spells/level-5/seeming.md) | Increased Range: 18 m (60 ft). Increased Duration: Until [long rest](resting.md). | Same limited set of disguises as [Disguise Self](../spells/level-1/disguise-self.md). Can only be applied to the 4 members of the active party. Requires concentration. |
| [Telekinesis](../spells/level-5/telekinesis.md) | Reduced Duration: 10 turns. | Does not require spellcasting ability checks to be able to throw things. Throwing a creature requires the creature to fail a [Strength](abilities/strength.md) [Saving Throw](saving-throws.md). |
| [Wall of Stone](../spells/level-5/wall-of-stone.md) | Reduced Range: 18 m (60 ft). | The stone panels are immune to [Psychic](damage-types/psychic.md) damage and vulnerable to [Force](damage-types/force.md) and [Thunder](damage-types/thunder.md) damage. |

## Sixth level spells

Upcasting benefits are not listed for any sixth level spells, as it is not possible to acquire spell slots of 7th level or higher in the game.

| Spell | Range and duration changes | Other changes |
|---|---|---|
| [Arcane Gate](../spells/level-6/arcane-gate.md) | Reduced Range: 18 m (60 ft). | Both portals can be anywhere within range. Does not allow using a bonus action to rotate the portals. |
| [Blade Barrier](../spells/level-6/blade-barrier.md) | Reduced Range: 18 m (60 ft). | - |
| [Chain Lightning](../spells/level-6/chain-lightning.md) | Reduced Range: 18 m (60 ft). | Secondary targets can be any creature within range. |
| [Circle of Death](../spells/level-6/circle-of-death.md) | Reduced Range: 18 m (60 ft). Reduced AoE: 9 m (30 ft) Radius. | - |
| [Create Undead](../spells/level-6/create-undead.md) | - | Creates a single undead mummy without needing a corpse. No requirement that the spell be cast at night. |
| [Disintegrate](../spells/level-6/disintegrate.md) | Reduced Range: 9 m (30 ft). | - |
| [Eyebite](../spells/level-6/eyebite.md) | - | • The Asleep effect inflicts [Sleeping](../conditions/sleeping.md), which can be ended with a bonus action ([shove](../features/actions/shove.md)).<br>• The Sickened effect inflicts [Eyebite: Sickened](https://bg3.wiki/wiki/Eyebite:_Sickened_(condition)), which can be resisted with a [CON](abilities/constitution.md) [Save](saving-throws.md) ([Spell save DC](dice-rolls.md)).<br>• The Panicked effect inflicts [Fearful](../conditions/fearful.md), which has no minimum distance before it allows a save. |
| [Flesh to Stone](../spells/level-6/flesh-to-stone.md) | Reduced Duration: 3 turns ([Concentration](concentration.md)). | The [Petrified](../conditions/petrified.md) condition is permanent as soon as it is applied; concentration is not needed afterwards. |
| [Globe of Invulnerability](../spells/level-6/globe-of-invulnerability.md) | Increased Range: 18 m (60 ft). | Makes creatures and objects inside the sphere immune to all damage. In practice this means that the globe blocks non-magical ranged attacks from outside, but spells cast from outside can still impart non-damaging effects on creatures inside. |
| [Harm](../spells/level-6/harm.md) | Increased Duration: Until [long rest](resting.md). | - |
| [Heal](../spells/level-6/heal.md) | - | Has a secondary memory restoration effect if cast on [The Dark Urge](../creatures/the-dark-urge-origin.md). |
| [Heroes' Feast](../spells/level-6/heroes-feast.md) | Increased Range: 18 m (60 ft). | Affected creatures' hit point maximum is increased by a fixed value of 12. |
| [Otiluke's Freezing Sphere](../spells/level-6/otilukes-freezing-sphere.md) | Reduced Range: 18 m (60 ft). | - |
| [Otto's Irresistible Dance](../spells/level-6/ottos-irresistible-dance.md) | - | - |
| [Planar Ally](../spells/level-6/planar-ally.md) | Reduced Duration: Until [long rest](resting.md). | Simplified into a typical summoning spell offering three options: Djinni. Deva, or Cambion. |
| [Sunbeam](../spells/level-6/sunbeam.md) | - | - |
| [Wall of Ice](../spells/level-6/wall-of-ice.md) | Reduced Range: 18 m (60 ft). | The frigid air left behind by a destroyed section of wall deals 10d6 [Cold](damage-types/cold.md) damage. |
| [Wall of Thorns](../spells/level-6/wall-of-thorns.md) | Reduced Range: 18 m (60 ft). | In addition to taking damage, creatures which fail the Dexterity save while trying to move through the wall become [Entangled](../conditions/entangled.md). |
| [Wind Walk](../spells/level-6/wind-walk.md) | Increased Duration: Until [long rest](resting.md). | Affects all party members within range. The effect is identical to [Gaseous Form](../spells/level-3/gaseous-form.md). |

## See also

- [5th Edition (2014) System Reference Document](https://5thsrd.org/) (These lists include only spells that Wizards of the Coast does not consider Product Identity and omit names such as "Tasha's".)
- [D&D System Reference Document 5.1](https://media.wizards.com/2016/downloads/DND/SRD-OGL_V5.1.pdf)

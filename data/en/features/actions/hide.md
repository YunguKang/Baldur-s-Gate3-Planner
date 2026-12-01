---
id: hide
title_en: Hide
section: features/actions
source_url: https://bg3.wiki/wiki/Hide
source_revision: 377672
source_lastmod: '2026-11-28T13:23:36Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Class actions
- Actions
- Common actions
uids:
- Shout_Hide
properties:
  Cost: Action
  Details: 'Range: Self'
---

# Hide

**Hide** is a common [Action](../../core-rules/resources.md) that allows the user to conceal their location.

## Description

Try to conceal yourself.

Hiding depends on your [Stealth](../../core-rules/skills/stealth.md) and whether you are [Obscured](https://bg3.wiki/wiki/Obscured). Attacking or casting spells reveals your location.

## Properties

- **Cost**: [Action](../../core-rules/resources.md)
- **Details**: Range: Self

## Technical details

UID

`Shout_Hide`

Spell flags

AllowMoveAndCast, CombatLogSetSingleLineRoll, ImmediateCast, [Invisible](https://bg3.wiki/wiki/Invisible_(spell_flag)), [Stealth](https://bg3.wiki/wiki/Stealth_(spell_flag)), UnavailableInDialogs

## Condition: Hiding

**[Hiding](https://bg3.wiki/wiki/Hiding)**

- Affected entity is invisible to enemies until it crosses their cone of sight.
- The entity has [Advantage](../../core-rules/advantage.md) on all [Attack Rolls](../../core-rules/attacks.md).

## Notes

- If a player character is in the line of sight of a non-allied creature, and is either in melee range or considered to be in a [Clear Area](https://bg3.wiki/wiki/Clear_Area) (see [obscurity](../../core-rules/obscurity.md) and [darkvision](../passive/darkvision.md)), then the character is spotted immediately.
- If they are in the line of sight of a non-allied creature while considered [Lightly Obscured](https://bg3.wiki/wiki/Lightly_Obscured) (with darkvision taken into account) and not in melee range, then the player character rolls a [Stealth](../../core-rules/skills/stealth.md) check contesting a [passive Perception check](../../core-rules/passive-checks.md) by the other creature. This is displayed as a *Hiding Check* in the combat log, whose [Difficulty Class](https://bg3.wiki/wiki/Difficulty_Class) is determined by the passive Perception score of the other creature. It is repeated every turn (or every 6 seconds outside of turn-based mode) and for each non-allied creature that has line of sight on the hiding player character.
- The line of sight of creatures without darkvision does not extend into [Heavily Obscured](https://bg3.wiki/wiki/Heavily_Obscured) areas, so they cannot detect a character hiding in such an area.
- Attacking automatically ends hiding, meaning that undetected [stealth attacks](https://bg3.wiki/wiki/Stealth_attack) cannot be made from within an enemies' line of sight, even if successfully hiding in obscurity prior to the attack. However, attacking from hiding is still beneficial, because it confers [Advantage](../../core-rules/advantage.md) on the [attack roll](../../core-rules/attacks.md).
- Lines of sight (aka 'vision cones') are shown with a red overlay when the selected player character is currently in hiding. They can be manipulated using distractions such as [Minor Illusion](https://bg3.wiki/wiki/Minor_Illusion) or [Meow](https://bg3.wiki/wiki/Meow), which compel creatures to turn towards a specific direction and / or walk to another location. This can create an opening for a [pickpocketing](https://bg3.wiki/wiki/Sleight_of_hand) attempt or a stealth attack.
- Hiding inside a [Fog Cloud](../../spells/level-1/fog-cloud.md) or [Darkness](../../spells/level-2/darkness.md) is an automatic success as sight cones of enemies do not reach inside unless they have a passive that grants sight through magical darkness like [Devil's Sight](https://bg3.wiki/wiki/Devil's_Sight) or [Born into Darkness](https://bg3.wiki/wiki/Born_into_Darkness). This also makes up for the [Blind](../../conditions/blinded.md) debuff, as enemies cannot target the player character from outside the cloud if they are hiding.
- In Early Access patch 9, Hide was a Bonus Action, but it was changed to an [Action](../../core-rules/resources.md) in the full release of the game. However, the [Way of Shadow](https://bg3.wiki/wiki/Way_of_Shadow) Monk subclass, the [Gloom Stalker](https://bg3.wiki/wiki/Gloom_Stalker) Ranger subclass, and the [Rogue](../../classes/rogue.md) class are still able to Hide as a [Bonus Action](https://bg3.wiki/wiki/Bonus_Action) via class features.

## See also

- [Cunning Action: Hide](https://bg3.wiki/wiki/Cunning_Action:_Hide)
- [Dread Ambusher: Hide](https://bg3.wiki/wiki/Dread_Ambusher:_Hide)
- [Shadow Arts: Hide](https://bg3.wiki/wiki/Shadow_Arts:_Hide)

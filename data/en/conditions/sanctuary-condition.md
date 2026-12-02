---
id: sanctuary-condition
title_en: Sanctuary (condition)
section: conditions
source_url: https://bg3.wiki/wiki/Sanctuary_(condition)
source_revision: 449304
source_lastmod: '2026-11-28T13:54:27Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Has stack ID
- No stack type (temp)
- No stack priority (temp)
- No status properties (temp)
- Has status groups
- Has tick type
- Bugs
- Conditions with shared stack IDs
- Conditions
uids:
- SANCTUARY
- SANCTUARY_TRANQUILITY
- SANCTUARY
---

# Sanctuary (condition)

**Sanctuary**

- Affected entity can't be targeted by enemy attacks or spells. However, it can still take damage from spells that influence a larger area. Condition ends if the affected entity attacks or harms another creature, and will receive [Sanctuary Blocked](https://bg3.wiki/wiki/Sanctuary_Blocked) for 1 turn.

## Technical details

UIDs

`SANCTUARY`

`SANCTUARY_TRANQUILITY`

[Stack ID](https://bg3.wiki/wiki/Stack_ID): `SANCTUARY`

[Status groups](https://bg3.wiki/wiki/Status_groups): [SG_RemoveOnRespec](https://bg3.wiki/wiki/SG_RemoveOnRespec)

[Loses duration](https://bg3.wiki/wiki/Conditions#Duration): start of turn

## Condition: Sanctuary Blocked

**[Sanctuary Blocked](https://bg3.wiki/wiki/Sanctuary_Blocked)**

- Affected entity can't receive Sanctuary

## Notes

- There are several actions and effects that a creature under Sanctuary can use which end the spell early:
  - Weapon attacks that hit or damage something
  - Self-inflicted damage[*verify*]
  - [Shove](https://bg3.wiki/wiki/Shove)
  - [Throw](https://bg3.wiki/wiki/Throw) – this applies to any object, including healing potions[*verify*]
  - Damage dealt by a surface created by the creature under Sanctuary or a condition inflicted by the surface – regardless of when the surface was created
  - Damage dealt by a condition the creature under Sanctuary inflicted – regardless of when the condition was inflicted
    - This does not include cases where the condition is not attributed to the creature under Sanctuary, such as [Singing Sword: Shriek](https://bg3.wiki/wiki/Singing_Sword:_Shriek)[*verify*]
  - [Reactions](https://bg3.wiki/wiki/Resources#Reaction) that target an enemy, such as:[*verify*]
    - [Counterspell](https://bg3.wiki/wiki/Counterspell)
    - [Cutting Words](https://bg3.wiki/wiki/Cutting_Words)
    - [Opportunity Attack](https://bg3.wiki/wiki/Opportunity_Attack) – only if it hits
- There are some seemingly harmful actions and effects that a creature under Sanctuary can use which do not end the spell:
  - Weapon attacks that miss
  - Damage dealt by controlled summons
  - [Bend Luck: Ability Check Penalty](https://bg3.wiki/wiki/Bend_Luck:_Ability_Check_Penalty)
  - [Chromatic Orb](https://bg3.wiki/wiki/Chromatic_Orb) – provided no damage is dealt[*verify*]
  - [Cloud of Daggers](https://bg3.wiki/wiki/Cloud_of_Daggers) – provided no damage is dealt on the initial casting[*verify*]
  - [Create or Destroy Water](https://bg3.wiki/wiki/Create_or_Destroy_Water)
  - [Crown of Madness](https://bg3.wiki/wiki/Crown_of_Madness)
  - [Flaming Revenge](https://bg3.wiki/wiki/Flaming_Revenge)
  - [Gust of Wind](https://bg3.wiki/wiki/Gust_of_Wind) – provided no damage is dealt[*verify*]
  - [Hypnotic Gaze](https://bg3.wiki/wiki/Hypnotic_Gaze)
  - [Moonbeam](https://bg3.wiki/wiki/Moonbeam) or [Move Moonbeam](https://bg3.wiki/wiki/Move_Moonbeam) – regardless of whether or not damage is dealt
  - [Portent Die](https://bg3.wiki/wiki/Portent_Die)
  - [Psionic Revenge](https://bg3.wiki/wiki/Psionic_Revenge)
  - [Sleet Storm](https://bg3.wiki/wiki/Sleet_Storm)
- The incantation for Sanctuary is *Mactē Virtutē*, Latin for "With great virtue".

## Bugs

- Creatures affected by Sanctuary can still be targeted with [Blight](https://bg3.wiki/wiki/Blight), [Chain Lightning](https://bg3.wiki/wiki/Chain_Lightning), and [Thorn Whip](https://bg3.wiki/wiki/Thorn_Whip), due to these spells lacking the `IsHarmful` spell flag. For the same reason, a large number of [NPC](https://bg3.wiki/wiki/NPC) actions (for example, [Sharp Rock](https://bg3.wiki/wiki/Sharp_Rock)) can target creatures that are affected by Sanctuary.
- Neutral NPCs (yellow outlined) with Sanctuary can be targeted with attacks. This will still make them hostile, after which they are protected.

## Sources of Sanctuary

- [Tranquillity](https://bg3.wiki/wiki/Tranquillity)
- [Sanctuary](https://bg3.wiki/wiki/Sanctuary)

## Creatures with Sanctuary

- [Barnz](https://bg3.wiki/wiki/Barnz)
- [Clotilde](https://bg3.wiki/wiki/Clotilde)
- [Deera](https://bg3.wiki/wiki/Deera)
- [Dhoria](https://bg3.wiki/wiki/Dhoria)
- [Eglantine](https://bg3.wiki/wiki/Eglantine)
- [Flo-Flo](https://bg3.wiki/wiki/Flo-Flo)
- [Gracie Scyre](https://bg3.wiki/wiki/Gracie_Scyre)
- [Gruntman](https://bg3.wiki/wiki/Gruntman)
- [Hiila](https://bg3.wiki/wiki/Hiila)
- [Liya](https://bg3.wiki/wiki/Liya)
- [Mitchia](https://bg3.wiki/wiki/Mitchia)
- [Ogga](https://bg3.wiki/wiki/Ogga)
- [Onilla](https://bg3.wiki/wiki/Onilla)
- [Reaper of Bhaal](https://bg3.wiki/wiki/Reaper_of_Bhaal)
- [Rycke](https://bg3.wiki/wiki/Rycke)
- [Shrev](https://bg3.wiki/wiki/Shrev)
- [Skoan](https://bg3.wiki/wiki/Skoan)
- [Snirr](https://bg3.wiki/wiki/Snirr)
- [Vagga](https://bg3.wiki/wiki/Vagga)
- [Varneela](https://bg3.wiki/wiki/Varneela)
- [Velki](https://bg3.wiki/wiki/Velki)
- [Viconia DeVir](https://bg3.wiki/wiki/Viconia_DeVir)
- [Zerillis](https://bg3.wiki/wiki/Zerillis)

## Conditions with the same stack ID

Conditions with the

stack ID

SANCTUARY

, only one of these can be applied at the same time:

| Condition | Effects |
|---|---|
| Sanctuary | • Affected entity can't be targeted by enemy attacks or spells. However, it can still take damage from spells that influence a larger area. Condition ends if the affected entity attacks or harms another creature, and will receive [Sanctuary Blocked](https://bg3.wiki/wiki/Sanctuary_Blocked) for 1 turn. |
| [Sanctuary of Loss](https://bg3.wiki/wiki/Sanctuary_of_Loss_(condition)) | • The Nightbringer's dark arcana stops this entity being directly targeted by spells or attacks until it takes a harmful action.<br>• Areas of effect can still harm this entity.<br>• Viconia can still use [Heartwrench](https://bg3.wiki/wiki/Heartwrench) and keep this protection. |
| [Spindleweb Sanctuary](https://bg3.wiki/wiki/Spindleweb_Sanctuary_(condition)) | • Affected entity can't be targeted by enemy attacks or spells. However, it can still take damage from spells that influence a larger area. If the affected entity attacks or harms another creature, the sanctuary will shatter, dealing 3d8 [Psychic](https://bg3.wiki/wiki/Psychic) to nearby creatures. |

## Brief preview

Can't be targeted by attacks or spells, ends when attacking another creature.

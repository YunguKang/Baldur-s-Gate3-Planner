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

- Affected entity can't be targeted by enemy attacks or spells. However, it can still take damage from spells that influence a larger area. Condition ends if the affected entity attacks or harms another creature, and will receive [Sanctuary Blocked](sanctuary-blocked.md) for 1 turn.

## Technical details

UIDs

`SANCTUARY`

`SANCTUARY_TRANQUILITY`

[Stack ID](../core-rules/conditions.md): `SANCTUARY`

[Status groups](../core-rules/status-groups.md): [SG_RemoveOnRespec](technical/sg-removeonrespec.md)

[Loses duration](../core-rules/conditions.md): start of turn

## Condition: Sanctuary Blocked

**[Sanctuary Blocked](sanctuary-blocked.md)**

- Affected entity can't receive Sanctuary

## Notes

- There are several actions and effects that a creature under Sanctuary can use which end the spell early:
  - Weapon attacks that hit or damage something
  - Self-inflicted damage[*verify*]
  - [Shove](../features/actions/shove.md)
  - [Throw](../features/actions/throw.md) – this applies to any object, including healing potions[*verify*]
  - Damage dealt by a surface created by the creature under Sanctuary or a condition inflicted by the surface – regardless of when the surface was created
  - Damage dealt by a condition the creature under Sanctuary inflicted – regardless of when the condition was inflicted
    - This does not include cases where the condition is not attributed to the creature under Sanctuary, such as [Singing Sword: Shriek](singing-sword-shriek.md)[*verify*]
  - [Reactions](../core-rules/resources.md) that target an enemy, such as:[*verify*]
    - [Counterspell](../spells/level-3/counterspell.md)
    - [Cutting Words](../features/passive/cutting-words.md)
    - [Opportunity Attack](../features/passive/opportunity-attack.md) – only if it hits
- There are some seemingly harmful actions and effects that a creature under Sanctuary can use which do not end the spell:
  - Weapon attacks that miss
  - Damage dealt by controlled summons
  - [Bend Luck: Ability Check Penalty](../features/actions/bend-luck-ability-check-penalty.md)
  - [Chromatic Orb](../spells/level-1/chromatic-orb.md) – provided no damage is dealt[*verify*]
  - [Cloud of Daggers](../spells/level-2/cloud-of-daggers.md) – provided no damage is dealt on the initial casting[*verify*]
  - [Create or Destroy Water](../spells/level-1/create-or-destroy-water.md)
  - [Crown of Madness](../spells/level-2/crown-of-madness.md)
  - [Flaming Revenge](../features/passive/flaming-revenge.md)
  - [Gust of Wind](../spells/level-2/gust-of-wind.md) – provided no damage is dealt[*verify*]
  - [Hypnotic Gaze](../features/actions/hypnotic-gaze.md)
  - [Moonbeam](../spells/level-2/moonbeam.md) or [Move Moonbeam](../spells/level-2/move-moonbeam.md) – regardless of whether or not damage is dealt
  - [Portent Die](../features/actions/portent-die.md)
  - [Psionic Revenge](../features/passive/psionic-revenge.md)
  - [Sleet Storm](../spells/level-3/sleet-storm.md)
- The incantation for Sanctuary is *Mactē Virtutē*, Latin for "With great virtue".

## Bugs

- Creatures affected by Sanctuary can still be targeted with [Blight](../spells/level-4/blight.md), [Chain Lightning](../spells/level-6/chain-lightning.md), and [Thorn Whip](../spells/level-0/thorn-whip.md), due to these spells lacking the `IsHarmful` spell flag. For the same reason, a large number of [NPC](../core-rules/non-player-characters.md) actions (for example, [Sharp Rock](../features/actions/sharp-rock.md)) can target creatures that are affected by Sanctuary.
- Neutral NPCs (yellow outlined) with Sanctuary can be targeted with attacks. This will still make them hostile, after which they are protected.

## Sources of Sanctuary

- [Tranquillity](../features/passive/tranquillity.md)
- [Sanctuary](../spells/level-1/sanctuary.md)

## Creatures with Sanctuary

- [Barnz](../creatures/barnz.md)
- [Clotilde](../creatures/clotilde.md)
- [Deera](../creatures/deera.md)
- [Dhoria](../creatures/dhoria.md)
- [Eglantine](../creatures/eglantine.md)
- [Flo-Flo](../creatures/flo-flo.md)
- [Gracie Scyre](../creatures/gracie-scyre.md)
- [Gruntman](../creatures/gruntman.md)
- [Hiila](../creatures/hiila.md)
- [Liya](../creatures/liya.md)
- [Mitchia](../creatures/mitchia.md)
- [Ogga](../creatures/ogga.md)
- [Onilla](../creatures/onilla.md)
- [Reaper of Bhaal](../creatures/reaper-of-bhaal.md)
- [Rycke](../creatures/rycke.md)
- [Shrev](../creatures/shrev.md)
- [Skoan](../creatures/skoan.md)
- [Snirr](../creatures/snirr.md)
- [Vagga](../creatures/vagga.md)
- [Varneela](../creatures/varneela.md)
- [Velki](../creatures/velki.md)
- [Viconia DeVir](../creatures/viconia-devir.md)
- [Zerillis](../creatures/zerillis.md)

## Conditions with the same stack ID

Conditions with the [stack ID](../core-rules/conditions.md) `SANCTUARY`, only one of these can be applied at the same time:

| Condition | Effects |
|---|---|
| Sanctuary | • Affected entity can't be targeted by enemy attacks or spells. However, it can still take damage from spells that influence a larger area. Condition ends if the affected entity attacks or harms another creature, and will receive [Sanctuary Blocked](sanctuary-blocked.md) for 1 turn. |
| [Sanctuary of Loss](sanctuary-of-loss-condition.md) | • The Nightbringer's dark arcana stops this entity being directly targeted by spells or attacks until it takes a harmful action.<br>• Areas of effect can still harm this entity.<br>• Viconia can still use [Heartwrench](../spells/level-4/heartwrench.md) and keep this protection. |
| [Spindleweb Sanctuary](spindleweb-sanctuary-condition.md) | • Affected entity can't be targeted by enemy attacks or spells. However, it can still take damage from spells that influence a larger area. If the affected entity attacks or harms another creature, the sanctuary will shatter, dealing 3d8 [Psychic](../core-rules/damage-types/psychic.md) to nearby creatures. |

## Brief preview

Can't be targeted by attacks or spells, ends when attacking another creature.

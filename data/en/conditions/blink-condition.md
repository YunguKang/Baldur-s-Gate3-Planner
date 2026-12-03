---
id: blink-condition
title_en: Blink (condition)
section: conditions
source_url: https://bg3.wiki/wiki/Blink_(condition)
source_revision: 446277
source_lastmod: '2026-11-28T13:54:21Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Has stack ID
- No stack type (temp)
- No stack priority (temp)
- No status properties (temp)
- Has status groups
- Has tick type
- Conditions
uids:
- BLINK
- BLINK
---

# Blink (condition)

**Blink**

- At the end of each turn, there is a chance the affected entity gets [Blinked to the Ethereal Plane](blinked-to-the-ethereal-plane.md), where it can't be harmed, seen or affected.

- While in the [Ethereal Plane](https://forgottenrealms.fandom.com/wiki/Ethereal_Plane), the entity can't move or interact with anything in the world. It can only choose to teleport up to 6 m (20 ft). When combat ends, so does this effect.

## Technical details

UID

`BLINK`

[Stack ID](../core-rules/conditions.md): `BLINK`

[Status groups](../core-rules/status-groups.md): [SG_RemoveOnRespec](technical/sg-removeonrespec.md)

[Loses duration](../core-rules/conditions.md): end of turn

## Grants:

- **[Dismiss Blink](../features/actions/dismiss-blink.md)**: Dismiss the effects of [Blink](../spells/level-3/blink.md) early.

## Condition: Blinked to the Ethereal Plane

**[Blinked to the Ethereal Plane](blinked-to-the-ethereal-plane.md)**

Duration: 1 turn

- Affected entity is in the [Ethereal Plane](https://forgottenrealms.fandom.com/wiki/Ethereal_Plane), where it can't be harmed, seen, or affected.
- While in the Ethereal Plane, the entity can't move or interact with anything in the world. It can choose to teleport up to 6 m (20 ft).
- At the end of each turn, there is a chance it reappears in the Material Plane. When combat ends, so does this effect.

## Sources of Blink

- [Hoots' Hooch](../items/consumables/hoots-hooch.md)
- [Scroll of Blink](../items/consumables/scroll-of-blink.md)
- [Blink](../spells/level-3/blink.md)

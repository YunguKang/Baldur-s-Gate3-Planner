---
id: toggle-non-lethal-attacks
title_en: Toggle Non-Lethal Attacks
section: features/passive
source_url: https://bg3.wiki/wiki/Toggle_Non-Lethal_Attacks
source_revision: 446937
source_lastmod: '2026-11-29T23:33:50Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Passive features
- Toggleable passive features
uids:
- NonLethal
properties:
  _: Toggleable
---

# Toggle Non-Lethal Attacks

**Toggle Non-Lethal Attacks** is a common toggleable passive feature that allows users to knock targets out instead of killing them. Toggling on/off will apply to the entire party of playable characters, but not to summons such as familiars.

While this passive is turned on, when an [Unarmed Strike](../actions/unarmed-strike.md) or melee weapon attack reduces a creatures [hit points](../../core-rules/hit-points.md) to zero or one, it becomes [Knocked Out](../../conditions/knocked-out.md) or [Knocked Out (Temporary)](../../conditions/knocked-out-temporary.md).

## Description

Knock someone [Unconscious](../../conditions/knocked-out.md) instead of killing them.

Must be unarmed or using a melee weapon. Does not work [undead](../../races/undead.md), [constructs](https://bg3.wiki/wiki/Constructs) or [oozes](https://bg3.wiki/wiki/Oozes).

## Properties

- **Details**

- Toggleable

## Technical details

UID

`NonLethal`

Property flags: IsToggled, ToggleForParty, ToggledDefaultAddToHotbar

## Condition: Non-Lethal Damage

**[Non-Lethal Damage](../../conditions/non-lethal-damage.md)**

- Non-lethal damage does not kill creatures if it reduces their hit points to 0, it instead leaves them unconscious.

## How to learn

Used by creatures:

- [Amphol](../../creatures/amphol.md), [Augur Harxkellan](../../creatures/augur-harxkellan.md), [Drybeldiyx](../../creatures/drybeldiyx.md), [Fallen Bhaalspawn](../../creatures/fallen-bhaalspawn.md), [Gaheid Slickjaw](../../creatures/gaheid-slickjaw.md), [Klarrvox](../../creatures/klarrvox.md), [Pritt Yellowbreath](../../creatures/pritt-yellowbreath.md), [Pythonicus](../../creatures/pythonicus.md), [Surixana](../../creatures/surixana.md), [Thomas C. Quirkilious](../../creatures/thomas-c-quirkilious.md), [Zgorrellik](../../creatures/zgorrellik.md)

## Notes

- While in combat with a creature, if they have the condition [Temporarily Hostile](../../conditions/temporarily-hostile.md), they become [Knocked Out (Temporary)](../../conditions/knocked-out-temporary.md); after a long rest they regain consciousness. If the creature does not have this condition, it disappears permanently after a long rest, and in some cases may be treated as dead by the game. Healing a knocked-out character does not restore them to consciousness; only a long rest does so.
- It is still possible to loot most things from a [Knocked Out](../../conditions/knocked-out.md) except tadpoles, heads, etc.
- The feature can be found under the "Passives" section of the hotbar (or by expanding the action radial if using a controller). The icon that shows *"Toggle Non-Lethal Attacks"* must be pressed.
- Curiously enough, some non-melee attacks, like Monk's [Deflect Missiles: Redirect](../actions/deflect-missiles-redirect.md) are capable of taking benefit from this passive, knocking targets out instead of killing them.
- Most forms of damage caused by a melee attack still knock the creature out instead of killing it ([Smite](../actions/divine-smite.md), thunder damage from [Cacophony](../../equipment/weapons/cacophony.md), etc); but all spell damage kills it.
- Damage boosts that are directly added to the melee weapon or unarmed attack damage will knock the entity unconcious but any boosts that add to the damage calculation are not considered non-lethal and will still kill the damaged entity.
- Under most circumstances, the game treats [Knocked Out](../../conditions/knocked-out.md) characters as if they are [Dead](../../conditions/dead.md). However, there are a couple of instances where the game treats knocking out characters as a legitimate outcome.
  - Normally, while playing as the [Dark Urge](../../creatures/the-dark-urge-origin.md), [Alfira](../../creatures/alfira.md) is to be unwittingly murdered upon Long Resting, after she she arrived at the camp. If Alfira is killed or knocked out before, [Quil Grootslang](../../creatures/quil-grootslang.md) appears in her stead. If Alfira survives until the end of the game, which is only possible by knocking her out before the murder event, she recognizes that the Dark Urge has stayed their hand and is grateful to them for sparing her.
  - In both circumstances where [Auntie Ethel](../../creatures/auntie-ethel.md) is fought, her Mask servants can be knocked out and after a Long Rest after Ethel is killed, they are shown to be free from her control.
  - It is possible to recruit [Minthara](../../creatures/minthara.md) while siding with the tiefling refugees by knocking her out. This allows her to show up in [Moonrise Towers](../../locations/moonrise-towers.md) where she can be recruited, while the party can still complete [Save the Refugees](../../quests/save-the-refugees.md).
  - If demanded by [Kethk](../../creatures/kethk.md) to kill [Varrl](../../creatures/varrl.md), the player character can spare him by knocking him out, allowing him to be healed after he is dragged out of the classroom.
  - [Marcus](../../creatures/marcus-falgor.md) and his Imps always try to knock out [Isobel](../../creatures/isobel.md) when attempting to capture her in the [Last Light Inn](../../locations/last-light-inn.md). Helping them kidnap her makes [Ketheric](../../creatures/ketheric-thorm.md) grateful for bringing her back to him, and allows the player character to be rewarded by the Absolute. Should Isobel be killed, however, Ketheric instead is greatly upset, and sends the party to the Absolute as punishment.
  - When fought in the sewers, [Minsc](../../creatures/minsc.md) must be knocked out in order to recruit him as well as to prevent [Jaheira](../../creatures/jaheira.md) from permanently leaving the party.
  - As long as [Auntie Ethel](../../creatures/auntie-ethel.md) has [Vanra](../../creatures/vanra-bergauz.md) in her stomach, killing her leads to Vanra's death as well, unless the player character threw a [Hag's Bane](../../items/consumables/hags-bane.md) on her beforehand. Alternatively, Vanra can still be freed by knocking Ethel out, which allows the player character to cut her stomach open to release the child from her confinement.
  - If [Korilla](../../creatures/korrilla-hearthflame.md) is knocked out rather than killed during the fight against [Raphael](../../creatures/raphael.md) in the [House of Hope](../../locations/house-of-hope.md), [Hope](../../creatures/hope.md) is grateful to the player character for sparing her.

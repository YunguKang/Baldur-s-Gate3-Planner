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

While this passive is turned on, when an [Unarmed Strike](https://bg3.wiki/wiki/Unarmed_Strike) or melee weapon attack reduces a creatures [hit points](https://bg3.wiki/wiki/Hit_points) to zero or one, it becomes [Knocked Out](https://bg3.wiki/wiki/Knocked_Out) or [Knocked Out (Temporary)](https://bg3.wiki/wiki/Knocked_Out_(Temporary)).

## Description

Knock someone [Unconscious](https://bg3.wiki/wiki/Knocked_Out) instead of killing them.

Must be unarmed or using a melee weapon. Does not work [undead](https://bg3.wiki/wiki/Undead), [constructs](https://bg3.wiki/wiki/Constructs) or [oozes](https://bg3.wiki/wiki/Oozes).

## Properties

- **Details**

- Toggleable

## Technical details

UID

`NonLethal`

Property flags: IsToggled, ToggleForParty, ToggledDefaultAddToHotbar

## Condition: Non-Lethal Damage

**[Non-Lethal Damage](https://bg3.wiki/wiki/Non-Lethal_Damage)**

- Non-lethal damage does not kill creatures if it reduces their hit points to 0, it instead leaves them unconscious.

## How to learn

Used by creatures:

- [Amphol](https://bg3.wiki/wiki/Amphol), [Augur Harxkellan](https://bg3.wiki/wiki/Augur_Harxkellan), [Drybeldiyx](https://bg3.wiki/wiki/Drybeldiyx), [Fallen Bhaalspawn](https://bg3.wiki/wiki/Fallen_Bhaalspawn), [Gaheid Slickjaw](https://bg3.wiki/wiki/Gaheid_Slickjaw), [Klarrvox](https://bg3.wiki/wiki/Klarrvox), [Pritt Yellowbreath](https://bg3.wiki/wiki/Pritt_Yellowbreath), [Pythonicus](https://bg3.wiki/wiki/Pythonicus), [Surixana](https://bg3.wiki/wiki/Surixana), [Thomas C. Quirkilious](https://bg3.wiki/wiki/Thomas_C._Quirkilious), [Zgorrellik](https://bg3.wiki/wiki/Zgorrellik)

## Notes

- While in combat with a creature, if they have the condition [Temporarily Hostile](https://bg3.wiki/wiki/Temporarily_Hostile), they become [Knocked Out (Temporary)](https://bg3.wiki/wiki/Knocked_Out_(Temporary)); after a long rest they regain consciousness. If the creature does not have this condition, it disappears permanently after a long rest, and in some cases may be treated as dead by the game. Healing a knocked-out character does not restore them to consciousness; only a long rest does so.
- It is still possible to loot most things from a [Knocked Out](https://bg3.wiki/wiki/Knocked_Out) except tadpoles, heads, etc.
- The feature can be found under the "Passives" section of the hotbar (or by expanding the action radial if using a controller). The icon that shows *"Toggle Non-Lethal Attacks"* must be pressed.
- Curiously enough, some non-melee attacks, like Monk's [Deflect Missiles: Redirect](https://bg3.wiki/wiki/Deflect_Missiles:_Redirect) are capable of taking benefit from this passive, knocking targets out instead of killing them.
- Most forms of damage caused by a melee attack still knock the creature out instead of killing it ([Smite](https://bg3.wiki/wiki/Divine_Smite), thunder damage from [Cacophony](https://bg3.wiki/wiki/Cacophony), etc); but all spell damage kills it.
- Damage boosts that are directly added to the melee weapon or unarmed attack damage will knock the entity unconcious but any boosts that add to the damage calculation are not considered non-lethal and will still kill the damaged entity.
- Under most circumstances, the game treats [Knocked Out](https://bg3.wiki/wiki/Knocked_Out) characters as if they are [Dead](https://bg3.wiki/wiki/Dead). However, there are a couple of instances where the game treats knocking out characters as a legitimate outcome.
  - Normally, while playing as the [Dark Urge](https://bg3.wiki/wiki/The_Dark_Urge_(Origin)), [Alfira](https://bg3.wiki/wiki/Alfira) is to be unwittingly murdered upon Long Resting, after she she arrived at the camp. If Alfira is killed or knocked out before, [Quil Grootslang](https://bg3.wiki/wiki/Quil_Grootslang) appears in her stead. If Alfira survives until the end of the game, which is only possible by knocking her out before the murder event, she recognizes that the Dark Urge has stayed their hand and is grateful to them for sparing her.
  - In both circumstances where [Auntie Ethel](https://bg3.wiki/wiki/Auntie_Ethel) is fought, her Mask servants can be knocked out and after a Long Rest after Ethel is killed, they are shown to be free from her control.
  - It is possible to recruit [Minthara](https://bg3.wiki/wiki/Minthara) while siding with the tiefling refugees by knocking her out. This allows her to show up in [Moonrise Towers](https://bg3.wiki/wiki/Moonrise_Towers) where she can be recruited, while the party can still complete [Save the Refugees](https://bg3.wiki/wiki/Save_the_Refugees).
  - If demanded by [Kethk](https://bg3.wiki/wiki/Kethk) to kill [Varrl](https://bg3.wiki/wiki/Varrl), the player character can spare him by knocking him out, allowing him to be healed after he is dragged out of the classroom.
  - [Marcus](https://bg3.wiki/wiki/Marcus_Falgor) and his Imps always try to knock out [Isobel](https://bg3.wiki/wiki/Isobel) when attempting to capture her in the [Last Light Inn](https://bg3.wiki/wiki/Last_Light_Inn). Helping them kidnap her makes [Ketheric](https://bg3.wiki/wiki/Ketheric_Thorm) grateful for bringing her back to him, and allows the player character to be rewarded by the Absolute. Should Isobel be killed, however, Ketheric instead is greatly upset, and sends the party to the Absolute as punishment.
  - When fought in the sewers, [Minsc](https://bg3.wiki/wiki/Minsc) must be knocked out in order to recruit him as well as to prevent [Jaheira](https://bg3.wiki/wiki/Jaheira) from permanently leaving the party.
  - As long as [Auntie Ethel](https://bg3.wiki/wiki/Auntie_Ethel) has [Vanra](https://bg3.wiki/wiki/Vanra_Bergauz) in her stomach, killing her leads to Vanra's death as well, unless the player character threw a [Hag's Bane](https://bg3.wiki/wiki/Hag%27s_Bane) on her beforehand. Alternatively, Vanra can still be freed by knocking Ethel out, which allows the player character to cut her stomach open to release the child from her confinement.
  - If [Korilla](https://bg3.wiki/wiki/Korrilla_Hearthflame) is knocked out rather than killed during the fight against [Raphael](https://bg3.wiki/wiki/Raphael) in the [House of Hope](https://bg3.wiki/wiki/House_of_Hope), [Hope](https://bg3.wiki/wiki/Hope) is grateful to the player character for sparing her.

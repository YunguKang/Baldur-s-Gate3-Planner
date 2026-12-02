---
id: nightsong-point
title_en: Nightsong Point
section: core-rules
source_url: https://bg3.wiki/wiki/Nightsong_Point
source_revision: 412939
source_lastmod: '2026-11-25T16:31:57Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Transcripts
- Approval system
- Gameplay mechanics
---

# Nightsong Point

> For the quest, see [Find the Nightsong](https://bg3.wiki/wiki/Find_the_Nightsong), for other approval systems, see [Approval](https://bg3.wiki/wiki/Approval).

## About Nightsong Points

**Nightsong Points** is a special approval system, exclusive to [Shadowheart](https://bg3.wiki/wiki/Shadowheart).

This system influences how the encounter with [Dame Aylin](https://bg3.wiki/wiki/Aylin) unfolds during the final stages of [Act Two](https://bg3.wiki/wiki/Act_Two) in the quest [Find the Nightsong](https://bg3.wiki/wiki/Find_the_Nightsong). They also affect the final decision in [Shadowheart's](https://bg3.wiki/wiki/Shadowheart) personal quest, [Daughter of Darkness](https://bg3.wiki/wiki/Daughter_of_Darkness).

There are a total of six Nightsong Points available during the first two acts. Obtaining at least four makes Shadowheart start to doubt her devotion to [Shar](https://bg3.wiki/wiki/Shar) and unlocks otherwise hidden dialogue when encountering the Nightsong.

The internal flag for the Nightsong Points is `ORI_Shadowheart_State_NightsongPoint`.

## Obtaining Nightsong Points

### Points 1 & 2

The first two points can be acquired after Shadowheart's flashback scene, where she shows the player character her young self, as a group of Sharran worshippers corner a wolf in the woods.

Points one and two have an additional obstacle, as they become available only after Shadowheart's memory.

To unlock this event, at least three **Wolf Dream Points** must be obtained. These can be acquired while progressing through the story:

1. Saving Shadowheart on the Nautiloid (`ORI_Shadowheart_State_WolfDreamPoint_NautiloidSaved`)
2. During Camp Conversation, when Shadowheart reveals herself as a disciple of Shar, following this path: (`ORI_Shadowheart_State_WolfDreamPoint_WorshipGood`)
  - Shadowheart: *"We shed those cloaks. Before Shar we stand gloriously naked, beyond the vanities of mortals."*
  - Player character: *"When you put it like that, it seems strangely comforting."*
  - Shadowheart: *"There's often suffering - death even. Many people break before they embrace Shar's truths."*
  - Player character: *"I'd be lying if I said it didn't sound convincing. You should tell me more some time."*
3. During Camp Conversation, asking Shadowheart if you can help with her hand. (`ORI_Shadowheart_State_WolfDreamPoint_WoundFlarePositive`)
4. During Camp Conversation, asking Shadowheart to tell you more about herself. (`ORI_Shadowheart_State_WolfDreamPoint_LearnedPersonalKnowledge`)
5. During Camp Conversation, finding out about her suppressed memories. (`ORI_Shadowheart_State_WolfDreamPoint_MissingMemories`)
6. Giving Shadowheart the [Idol of Shar](https://bg3.wiki/wiki/Idol_of_Shar) (`ORI_Shadowheart_State_WolfDreamPoint_FoundIdolOfShar`)
7. Supporting Shadowheart during her fight with [Lae'zel](https://bg3.wiki/wiki/Lae%27zel) (`ORI_Shadowheart_State_WolfDreamPoint_LaezelFight`)

Moreover, the player character must know about Shadowheart wanting to become a Dark Justiciar and she must be in the active party when leaving camp or the dream trigger fails (checked in the game code).

By taking several (partial) long rests while still on the beach, the wolf dream can be triggered before leaving the beach. Recruiting Gale is safe, to get the *"Go to hell"* camp event on the first night. Here is a guaranteed (assuming passing a persuasion check) way to get the wolf dream in less than 10mn after leaving the Nautiloid:

1. Finish the Nautiloid after saving Shadowheart.
2. Recruit her on the beach. Get her approval for saving her.
3. Recruit Gale by climbing the cliff. Do not talk to either Gale or Shadowheart yet
4. Stay near the Ancient Sigil Circle on the beach. Spam (partial) long rest and only talk to companions if they wish so.
5. When Shadowsheart's wound flare is triggered as a camp event, respect her privacy and do not press it to raise approval and an easier check later.
6. Start talking to Shadowheart in camp or outside. With the *"you're hiding something"* persuasion check, the Shar Worship dialogue tree can be triggered.
7. Once the player character knows about her Shar worship, double check that her approval is above 20. Without it, the wolf dream does not trigger.
8. Spam (partial) long rest again. Every time the party leaves camp, talk to Shadowheart outside the camp to check if she tells the player character about her desire to become a Dark Justiciar.
9. If it still does not trigger, try beating the Intellect Devourers in the nautiloid wreck, and then do a (partial) long rest again.
10. After learning about Shadowheart's desire to become a Dark Justiciar, do yet another partial long rest. Talk to her immediately upon leaving camp.
11. If you moved the party while Shadowheart wanted to talk to you after leaving camp, you locked yourself out permanently of the wolf dream, again.

Whenever the party moves after leaving the camp and do not talk to Shadowheart when she wants to, then her Dark Justiciar Dialogue is missed and the wolf dream cannot be triggered anymore.

To gain these two Nightsong Points, the correct choices must be made in the correct order.

#### Point 1

Option 1: During the conversation with Shadowheart, after her flashback, succeeding a passive DC 18 [Religion](https://bg3.wiki/wiki/Religion) [Check](https://bg3.wiki/wiki/Ability_check) using the following conversation option:

- *"You looked like you were wearing a Moonstone...isn't that commonly worn by Selûnites?"*

Option 2: Reading the [Selûnite Rite](https://bg3.wiki/wiki/Sel%C3%BBnite_Rite) in the [Owlbear Nest](https://bg3.wiki/wiki/Owlbear_Nest) before triggering this conversation reveals the knowledge to skip the passive ability check. (`ORI_Shadowheart_State_NightsongPoint_MadeSeluniteConnection`)

Option 3: [Clerics](https://bg3.wiki/wiki/Cleric) of Selûne who do not read the [Selûnite Rite](https://bg3.wiki/wiki/Sel%C3%BBnite_Rite) also skip the passive ability check and receive a slightly different narration line.

#### Point 2

*After* completing Point 1, continuing the conversation with

- Player character: *"No wonder you're so dedicated to Shar - you feel like you owe your life to her."*
- Shadowheart: *"She made me who I am...at least, as best as I can remember. She taught me, trained me, punished me when I failed her - which was often."*

Now picking

- Player character: *"Sounds like abuse."*

(`ORI_Shadowheart_State_NightsongPoint_AbuseEmancipation`)

#### The right order of acquiring points 1 and 2

If choosing the conversation paths required for Point 2 before Point 1, then Point 1 becomes unobtainable. The dialogue tree for Clerics of Selûne who have not read the [Selûnite Rite](https://bg3.wiki/wiki/Sel%C3%BBnite_Rite) does **not** have this dialogue option, making this point unobtainable by Selûnite characters unless they also read it before initiating the flashback.

### Point 3

This point is only available after Shadowheart's wound has flared up four times. A new conversation option appears:

- *"Your wound is causing you too much pain, Shadowheart. There must be a way to heal it."*

With approval of at least 20 (Medium), the player character can either pass a DC 10 [Religion](https://bg3.wiki/wiki/Religion) [Check](https://bg3.wiki/wiki/Ability_check) or DC 12 [Persuasion](https://bg3.wiki/wiki/Persuasion) [Check](https://bg3.wiki/wiki/Ability_check) to gain the Nightsong point. (`ORI_Shadowheart_State_NightsongPoint_CureIncurableWound`)

### Point 4

Convincing Shadowheart to eat the [Noblestalk](https://bg3.wiki/wiki/Noblestalk), triggering [A Familiar Face](https://bg3.wiki/wiki/A_Familiar_Face) and awarding the fourth point. (`ORI_Shadowheart_State_NightsongPoint_AteNoblestalk`)

### Point 5

Giving Shadowheart a [Night Orchid](https://bg3.wiki/wiki/Night_Orchid) attributes another point. (`ORI_Shadowheart_State_NightsongPoint_GaveNightOrchid`)

### Point 6

This point can be acquired through the following dialogue, while the party is in the [Gauntlet of Shar](https://bg3.wiki/wiki/Gauntlet_of_Shar):

- Shadowheart: *"I've dreamed of this place. This is my destiny - I must complete the trials."*
- Player character: *"All right, I'll help if I can."*

Otherwise, agreeing to let Shadowheart activate any of the three trials grants the same point. (`ORI_Shadowheart_State_NightsongPoint_AgreedToTrials`)

## Changes to dialogue

After obtaining 4 Nightsong points, the player character automatically receives the

ORI_Shadowheart_State_NightsongPoint_HasEnoughPoints

flag and Shadowheart might immediately trigger a conversation about her being conflicted. This might not trigger straight away, if other events are queued. As usual, new conversations are indicated by a

!

above her head.

Additionally, new conversation opportunities unlock after next going to camp, but there are no indicators of these being available, except perhaps by Shadowheart's changed body language.

If long resting or leaving camp before talking to her here, her in-camp postures return to normal and this becomes unavailable.

## The Nightsong

During the encounter with the Nightsong, the following conditions determine which conversation options are available:

- 4 or more Nightsong Points
- 20-39 [approval](https://bg3.wiki/wiki/Shadowheart/Approval)
- 40 or more [approval](https://bg3.wiki/wiki/Shadowheart/Approval)

Shadowheart's current approval can be checked by choosing *"Is this truly what you want?"* in the first set of dialogue choices:

- An approval of less than 20 leads to: *"If you knew me, you would not even ask. It is what my Lady wants - I'm just her servant."*
- An approval of 20-39 leads to: *"Of course, why wouldn't it be? This is my purpose."*
- An approval or 40 or higher leads to: *"I... yes, I think so. My whole life's been leading to this. No turning back now."*

Shadowheart's approval can change by a total of +10, +5 or -5 throughout the dialogue after this point depending on the choices made.

At 40 approval or higher, any of the following options spare the Nightsong without a skill check:

[1]

- She knows something about you. Spare her, and see what she has to say.
- This is your choice. I can't make it for you.[2]
- *Say nothing.*[3]

If approval with Shadowheart is below 40, she always kills the Nightsong regardless of Nightsong Points unless one of the below persuasion checks is passed:

[1]

- [PERSUASION] She knows something about you. Spare her, and see what she has to say. (DC 14)
- [PERSUASION] Don't do it, Shadowheart. Don't kill her - you'll regret it (DC 21)
- [PERSUASION] Don't do it, Shadowheart. Don't kill her - you'll regret it (DC 21)[4]

If approval with Shadowheart is 20-39 and enough Nightsong Points have been acquired, the above persuasion checks are not available. Therefore, all remaining choices result in Shadowheart killing the Nightsong. This is likely a bug.

All of the following dialogue options result in Shadowheart killing the Nightsong regardless of approval or Nightsong Points:

[1]

- Kill her. Let's finish this ritual.
- [SELÛNE] Perhaps she deserves the peace of death. End her misery.
- [SELÛNE] Let her live. Shar will never stop asking sacrifices of you.

## See also

- [Daughter of Darkness](https://bg3.wiki/wiki/Daughter_of_Darkness)
- [Find the Nightsong](https://bg3.wiki/wiki/Find_the_Nightsong)
- [Shadowheart](https://bg3.wiki/wiki/Shadowheart)
- [Shadowheart/Approval](https://bg3.wiki/wiki/Shadowheart/Approval)

## Notes and references

1. ↑ 1.0 1.1 1.2 Dialogue file: [Companions/Origin_Moments/SHA_NightsongsFate_OM_Shadowheart_AOM_OOM_COM](https://dialog.moxifer.com/dialog/Companions/Origin_Moments/SHA_NightsongsFate_OM_Shadowheart_AOM_OOM_COM.html)
2. ↑ If the player character has enough Nightsong points so Shadowheart said *"I... what do you think? What should I do?"*
3. ↑ If the player character doesn't have enough Nightsong points so Shadowheart said *"Whatever you think you know of me won't matter, once I become whom I'm meant to be".*
4. ↑ If the player character doesn't have enough Nightsong points and has less than 20 approval with Shadowheart

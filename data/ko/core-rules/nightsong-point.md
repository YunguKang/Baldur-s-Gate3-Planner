---
id: nightsong-point
title_en: Nightsong Point
title_ko: 나이트송 점수
translation: {status: draft, translator: fable, glossary: 0.5-draft}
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

# 나이트송 점수 (Nightsong Point)

> 퀘스트는 [나이트송을 찾아라](../quests/find-the-nightsong.md)를, 다른 호감도 시스템은 [호감도](approval.md)를 참고.

## 나이트송 점수에 대하여

**나이트송 점수**는 [섀도하트](../creatures/shadowheart.md)에게만 있는 특수한 호감도 시스템이다.

이 시스템은 [2막](../quests/acts/act-two.md) 마지막 단계의 [나이트송을 찾아라](../quests/find-the-nightsong.md) 퀘스트에서 [데임 에일린](../creatures/aylin.md)과의 조우가 어떻게 전개되는지에 영향을 준다. [섀도하트](../creatures/shadowheart.md)의 개인 퀘스트인 [어둠의 딸](../quests/daughter-of-darkness.md)의 최종 결정에도 영향을 준다.

1막과 2막에서 얻을 수 있는 나이트송 점수는 모두 6점이다. 4점 이상 얻으면 섀도하트가 [샤](../creatures/shar.md)에 대한 헌신을 의심하기 시작하고, 나이트송과 조우할 때 그렇지 않으면 숨겨져 있는 대화가 해금된다.

나이트송 점수의 내부 플래그는 `ORI_Shadowheart_State_NightsongPoint`이다.

## 나이트송 점수 얻기

### 점수 1과 2

처음 두 점수는 섀도하트의 회상 장면 이후에 얻을 수 있다. 이 장면에서 섀도하트는 샤의 추종자 무리가 숲에서 늑대를 궁지로 모는 가운데 있는 자신의 어린 시절 모습을 플레이어 캐릭터에게 보여 준다.

점수 1과 2에는 추가 장애물이 있는데, 섀도하트의 기억 이후에야 얻을 수 있게 되기 때문이다.

이 이벤트를 해금하려면 **늑대 꿈 점수**를 3점 이상 얻어야 한다. 이 점수는 이야기를 진행하면서 얻을 수 있다.

1. 노틸로이드에서 섀도하트 구하기 (`ORI_Shadowheart_State_WolfDreamPoint_NautiloidSaved`)
2. 야영지 대화에서 섀도하트가 자신이 샤의 신도임을 밝힐 때 다음 경로를 따르기: (`ORI_Shadowheart_State_WolfDreamPoint_WorshipGood`)
  - 섀도하트: *"우리는 그 망토를 벗어 던져. 샤 앞에서 우리는 필멸자의 허영을 넘어 영광스러운 알몸으로 서지."*
  - 플레이어 캐릭터: *"그렇게 말하니 묘하게 위안이 되는 것 같네."*
  - 섀도하트: *"고통이 따를 때가 많아. 죽음까지도. 많은 사람이 샤의 진리를 받아들이기 전에 무너져."*
  - 플레이어 캐릭터: *"설득력 없게 들린다고 하면 거짓말이겠지. 언제 더 이야기해 줘."*
3. 야영지 대화에서 섀도하트에게 손을 도와줄 수 있는지 묻기. (`ORI_Shadowheart_State_WolfDreamPoint_WoundFlarePositive`)
4. 야영지 대화에서 섀도하트에게 자신에 대해 더 이야기해 달라고 하기. (`ORI_Shadowheart_State_WolfDreamPoint_LearnedPersonalKnowledge`)
5. 야영지 대화에서 섀도하트의 억눌린 기억에 대해 알아내기. (`ORI_Shadowheart_State_WolfDreamPoint_MissingMemories`)
6. 섀도하트에게 [샤의 우상](../items/other/idol-of-shar.md) 주기 (`ORI_Shadowheart_State_WolfDreamPoint_FoundIdolOfShar`)
7. [레이젤](../creatures/laezel.md)과 싸울 때 섀도하트 편들기 (`ORI_Shadowheart_State_WolfDreamPoint_LaezelFight`)

또한 플레이어 캐릭터는 섀도하트가 어둠의 심판관이 되고 싶어 한다는 사실을 알고 있어야 하고, 야영지를 떠날 때 섀도하트가 활동 중인 파티에 있어야 한다. 그렇지 않으면 꿈이 발동하지 않는다(게임 코드에서 확인됨).

해변에 있는 동안 (부분) 긴 휴식을 여러 번 하면 해변을 떠나기 전에 늑대 꿈을 발동시킬 수 있다. 게일을 영입해도 문제없으며, 첫날 밤에 *"지옥에나 가"* 야영지 이벤트를 볼 수 있다. 다음은 노틸로이드를 떠난 뒤 10분 안에 늑대 꿈을 확실히(설득 판정에 성공한다는 가정하에) 보는 방법이다.

1. 섀도하트를 구한 뒤 노틸로이드를 끝낸다.
2. 해변에서 섀도하트를 영입한다. 구해 준 것에 대한 호감도를 얻는다.
3. 절벽을 올라 게일을 영입한다. 아직 게일이나 섀도하트에게 말을 걸지 않는다
4. 해변의 고대 인장 원 근처에 머문다. (부분) 긴 휴식을 반복하고, 동료가 원할 때만 대화한다.
5. 섀도하트의 상처 통증이 야영지 이벤트로 발동하면, 사생활을 존중하고 캐묻지 않아 호감도를 올리고 이후 판정을 쉽게 만든다.
6. 야영지 안이나 밖에서 섀도하트와 대화를 시작한다. *"뭔가 숨기고 있잖아"* 설득 판정으로 샤 숭배 대화 트리를 발동시킬 수 있다.
7. 플레이어 캐릭터가 섀도하트의 샤 숭배를 알게 되면, 호감도가 20을 넘는지 다시 확인한다. 그렇지 않으면 늑대 꿈이 발동하지 않는다.
8. 다시 (부분) 긴 휴식을 반복한다. 파티가 야영지를 떠날 때마다 야영지 밖에서 섀도하트와 대화해, 어둠의 심판관이 되고 싶다는 바람을 플레이어 캐릭터에게 말하는지 확인한다.
9. 그래도 발동하지 않으면 노틸로이드 잔해의 인텔렉트 디바우러들을 쓰러뜨린 다음 다시 (부분) 긴 휴식을 해 본다.
10. 섀도하트가 어둠의 심판관이 되고 싶어 한다는 것을 알게 된 뒤 부분 긴 휴식을 한 번 더 한다. 야영지를 떠나자마자 섀도하트와 대화한다.
11. 야영지를 떠난 뒤 섀도하트가 대화하고 싶어 하는데 파티를 이동시켰다면, 이번에도 늑대 꿈을 영구적으로 볼 수 없게 된다.

야영지를 떠난 뒤 섀도하트가 대화하고 싶어 할 때 대화하지 않고 파티가 이동하면, 어둠의 심판관 대화를 놓치고 늑대 꿈은 더 이상 발동할 수 없다.

이 두 나이트송 점수를 얻으려면 올바른 선택을 올바른 순서로 해야 한다.

#### 점수 1

방법 1: 회상 이후 섀도하트와의 대화에서 다음 대화 선택지를 골라 수동 난이도 18 [종교](skills/religion.md) [판정](abilities.md)에 성공한다.

- *"네가 월장석을 걸고 있는 것 같던데... 그건 셀루네 신도들이 흔히 착용하는 것 아니야?"*

방법 2: 이 대화를 발동하기 전에 [아울베어 둥지](../locations/owlbear-nest.md)에서 [셀루네 신도의 의식](../items/books/selunite-rite.md)을 읽으면 지식을 얻어 수동 능력 판정을 건너뛴다. (`ORI_Shadowheart_State_NightsongPoint_MadeSeluniteConnection`)

방법 3: [셀루네 신도의 의식](../items/books/selunite-rite.md)을 읽지 않은 셀루네의 [클레릭](../classes/cleric.md)도 수동 능력 판정을 건너뛰며, 조금 다른 내레이션 대사를 듣는다.

#### 점수 2

점수 1을 완료한 *뒤* 다음과 같이 대화를 이어 간다.

- 플레이어 캐릭터: *"네가 샤에게 그토록 헌신하는 것도 당연하네. 목숨을 빚졌다고 느끼는 거잖아."*
- 섀도하트: *"그분이 지금의 나를 만드셨어... 적어도 내가 기억하는 한은. 나를 가르치고, 훈련하고, 내가 그분을 실망시키면 벌하셨지. 그런 일이 잦았고."*

이제 다음을 고른다.

- 플레이어 캐릭터: *"학대처럼 들리는데."*

(`ORI_Shadowheart_State_NightsongPoint_AbuseEmancipation`)

#### 점수 1과 2를 얻는 올바른 순서

점수 1보다 점수 2에 필요한 대화 경로를 먼저 고르면 점수 1을 얻을 수 없게 된다. [셀루네 신도의 의식](../items/books/selunite-rite.md)을 읽지 않은 셀루네의 클레릭의 대화 트리에는 이 대화 선택지가 **없으므로**, 셀루네 신도 캐릭터는 회상을 시작하기 전에 이 책도 읽지 않으면 이 점수를 얻을 수 없다.

### 점수 3

이 점수는 섀도하트의 상처 통증이 네 번 도진 뒤에만 얻을 수 있다. 새 대화 선택지가 나타난다.

- *"상처 때문에 너무 고통스러워하잖아, 섀도하트. 치료할 방법이 분명 있을 거야."*

호감도가 20(보통) 이상이면 플레이어 캐릭터는 난이도 10 [종교](skills/religion.md) [판정](abilities.md) 또는 난이도 12 [설득](skills/persuasion.md) [판정](abilities.md)에 성공해 나이트송 점수를 얻을 수 있다. (`ORI_Shadowheart_State_NightsongPoint_CureIncurableWound`)

### 점수 4

섀도하트를 설득해 [귀족버섯](../items/other/noblestalk.md)을 먹게 하면 [낯익은 얼굴](../quests/a-familiar-face.md)이 발동하고 네 번째 점수를 얻는다. (`ORI_Shadowheart_State_NightsongPoint_AteNoblestalk`)

### 점수 5

섀도하트에게 [밤난초](../items/other/night-orchid.md)를 주면 점수를 하나 더 얻는다. (`ORI_Shadowheart_State_NightsongPoint_GaveNightOrchid`)

### 점수 6

이 점수는 파티가 [샤의 시련장](../locations/gauntlet-of-shar.md)에 있는 동안 다음 대화를 통해 얻을 수 있다.

- 섀도하트: *"이곳을 꿈에서 봤어. 이건 내 운명이야. 시련을 완수해야 해."*
- 플레이어 캐릭터: *"좋아, 할 수 있는 한 도울게."*

그렇지 않더라도, 세 시련 중 어느 것이든 섀도하트가 활성화하도록 동의하면 같은 점수를 얻는다. (`ORI_Shadowheart_State_NightsongPoint_AgreedToTrials`)

## 대화의 변화

나이트송 점수를 4점 얻으면 플레이어 캐릭터는 자동으로 `ORI_Shadowheart_State_NightsongPoint_HasEnoughPoints` 플래그를 받고, 섀도하트가 자신의 갈등에 대한 대화를 곧바로 시작할 수 있다. 다른 이벤트가 대기 중이면 바로 발동하지 않을 수 있다. 평소처럼 새 대화는 섀도하트 머리 위의 `!`로 표시된다.

또한 다음에 야영지에 가면 새 대화 기회가 해금되지만, 섀도하트의 달라진 몸짓 정도를 제외하면 이를 알려 주는 표시는 없다.

여기서 섀도하트와 대화하기 전에 긴 휴식을 하거나 야영지를 떠나면, 야영지에서의 자세가 평소대로 돌아가고 이 대화는 할 수 없게 된다.

## 나이트송

나이트송과의 조우에서는 다음 조건에 따라 가능한 대화 선택지가 정해진다.

- 나이트송 점수 4점 이상
- [호감도](../characters/subpages/shadowheart-approval.md) 20-39
- [호감도](../characters/subpages/shadowheart-approval.md) 40 이상

섀도하트의 현재 호감도는 첫 번째 대화 선택지 묶음에서 *"이게 정말 네가 원하는 거야?"*를 골라 확인할 수 있다.

- 호감도가 20 미만이면: *"나를 안다면 묻지도 않았을 거야. 이건 내 여주인께서 원하시는 일이야. 나는 그분의 종일 뿐이고."*
- 호감도가 20-39이면: *"물론이지, 아닐 이유가 있어? 이게 내 목적이야."*
- 호감도가 40 이상이면: *"나는... 그래, 그런 것 같아. 내 평생이 이 순간으로 이어져 왔어. 이제 돌이킬 수 없어."*

이 시점 이후 대화에서 선택에 따라 섀도하트의 호감도는 합계 +10, +5 또는 -5만큼 변할 수 있다.

호감도가 40 이상이면 다음 선택지 중 어느 것을 골라도 기술 판정 없이 나이트송을 살려 준다.

[1]

- 저 여자는 너에 대해 뭔가 알고 있어. 살려 주고 무슨 말을 하는지 들어 봐.
- 이건 네 선택이야. 내가 대신 해 줄 수 없어.[2]
- *아무 말도 하지 않는다.*[3]

섀도하트의 호감도가 40 미만이면 아래 설득 판정 중 하나에 성공하지 않는 한 나이트송 점수와 관계없이 섀도하트는 항상 나이트송을 죽인다.

[1]

- [설득] 저 여자는 너에 대해 뭔가 알고 있어. 살려 주고 무슨 말을 하는지 들어 봐. (난이도 14)
- [설득] 하지 마, 섀도하트. 죽이지 마. 후회할 거야 (난이도 21)
- [설득] 하지 마, 섀도하트. 죽이지 마. 후회할 거야 (난이도 21)[4]

섀도하트의 호감도가 20-39이고 나이트송 점수를 충분히 얻었다면 위의 설득 판정을 할 수 없다. 따라서 남은 선택지는 모두 섀도하트가 나이트송을 죽이는 결과로 이어진다. 이는 버그일 가능성이 높다.

다음 대화 선택지는 모두 호감도나 나이트송 점수와 관계없이 섀도하트가 나이트송을 죽이는 결과로 이어진다.

[1]

- 죽여. 이 의식을 끝내자.
- [셀루네] 어쩌면 저 여자는 죽음의 평안을 누릴 자격이 있을지도 몰라. 고통을 끝내 줘.
- [셀루네] 살려 줘. 샤는 네게 끝없이 희생을 요구할 거야.

## 참고

- [어둠의 딸](../quests/daughter-of-darkness.md)
- [나이트송을 찾아라](../quests/find-the-nightsong.md)
- [섀도하트](../creatures/shadowheart.md)
- [섀도하트/호감도](../characters/subpages/shadowheart-approval.md)

## 비고 및 각주

1. ↑ 1.0 1.1 1.2 대화 파일: [Companions/Origin_Moments/SHA_NightsongsFate_OM_Shadowheart_AOM_OOM_COM](https://dialog.moxifer.com/dialog/Companions/Origin_Moments/SHA_NightsongsFate_OM_Shadowheart_AOM_OOM_COM.html)
2. ↑ 플레이어 캐릭터가 나이트송 점수를 충분히 얻어 섀도하트가 *"나는... 넌 어떻게 생각해? 내가 어떻게 해야 하지?"*라고 말한 경우
3. ↑ 플레이어 캐릭터가 나이트송 점수를 충분히 얻지 못해 섀도하트가 *"네가 나에 대해 뭘 안다고 생각하든, 내가 되어야 할 존재가 되고 나면 아무 의미 없을 거야".*라고 말한 경우
4. ↑ 플레이어 캐릭터가 나이트송 점수를 충분히 얻지 못했고 섀도하트의 호감도가 20 미만인 경우

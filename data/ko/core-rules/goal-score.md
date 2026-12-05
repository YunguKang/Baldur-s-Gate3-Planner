---
id: goal-score
title_en: Goal Score
title_ko: 목표 수치
translation: {status: draft, translator: fable, glossary: 0.5-draft}
section: core-rules
source_url: https://bg3.wiki/wiki/Goal_Score
source_revision: 425663
source_lastmod: '2026-11-25T16:26:56Z'
retrieved: '2026-12-03'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Approval system
- Gameplay mechanics
---

# 목표 수치 (Goal Score)

|  | 이 문서는 작성 또는 재구성 중이다. 누구나 기여할 수 있다.<br>마지막 편집일은 2026-09-13이다. 그 뒤로 여러 날이 지났다면 이 틀은 제거해야 한다. |
|---|---|

목표 수치는 [게일](../creatures/gale.md)에게만 있는 특수 메커니즘이다

## 개요

목표 수치는 서로 연결된 두 개의 정수 값으로 이루어진다:

- **죽음 수치** – [2막](../quests/acts/act-two.md)이나 [3막](../quests/acts/act-three.md)의 끝에서 [네서릴 오브 폭발](../features/actions/netherese-orb-blast.md)로 자신을 희생하려는 게일의 결의
- **왕관 수치** – [카서스의 왕관](../items/other/crown-of-karsus.md)을 되찾아 다시 벼려 [야망의 신](../creatures/gale.md)이 되려는 게일의 욕망

이 메커니즘이 결과를 결정하지는 않는다[*확인 필요*]. 게일이 게임 끝까지 살아남아, 카서스의 왕관을 [네더브레인](../creatures/the-netherbrain.md)을 쓰러뜨린 뒤 왕관이 떨어지는 [치온타르 강](../locations/river-chionthar.md)에 그대로 두거나 [미스트라](../creatures/mystra.md)에게 돌려주는 것도 얼마든지 가능하다. 이 수치는 게일을 어떤 길에 올려놓을 뿐이며, 플레이어는 그를 그 길에서 벗어나게 할 수 있고, 수치는 그렇게 하기가 얼마나 어려운지를 좌우한다.

## 메커니즘

영입 시 게일의 죽음 수치와 왕관 수치는 각각 0과 3으로 초기화된다.[1] 각 수치는 값이 1, 3, 6일 때 플래그를 설정한다:

- 죽음
  - 1 – `ORI_Gale_State_WillingToDie`
  - 3 – `ORI_Gale_State_ReadyToDie`
  - 6 – `ORI_Gale_State_EagerToDie`
- 왕관
  - 1 – `ORI_Gale_State_WillingForCrown`
  - 3 – `ORI_Gale_State_SwayedTowardsCrown`
  - 6 – `ORI_Gale_State_EagerForCrown`

게임 전반의 대화 선택지로 게일을 어느 한 목표 쪽으로 기울이거나 멀어지게 할 수 있다:

- **멀어지게 하기:** 특정 목표를 만류하는 대화 선택지를 고르면 그 목표의 수치가 1 감소한다
- **기울이기:** 특정 목표를 부추기는 선택지를 고르면 그 목표의 수치가 1 증가하고, *동시에* 반대쪽 수치가 1 감소한다

한 변수가 증가하면 다른 변수가 반드시 감소하므로, 두 수치 모두에서 *의향 있음(willing)*보다 높은 플래그를 동시에 설정할 수는 없다. 플래그는 해당 수치가 기준값에 도달하면 설정되고, 수치가 그 아래로 떨어지면 해제된다. 플래그는 누적된다. 즉, *죽을 준비가 됨(Ready to die)* 판정은 *죽기를 열망함(Eager to die)*으로도 충족된다

## 비고 및 각주

1. ↑ 이 시점의 게일은 왕관의 존재를 전혀 모르는데도 왕관 수치가 0이 아닌 값으로 시작한다.

---
id: play-the-spiders-lyre
title_en: Play the Spider's Lyre
title_ko: 거미의 리라 연주
translation: {status: draft, translator: fable, glossary: 0.5-draft}
section: features/actions
source_url: https://bg3.wiki/wiki/Play_the_Spider's_Lyre
source_revision: 421844
source_lastmod: '2026-11-28T13:28:48Z'
retrieved: '2026-12-03'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Class actions
uids:
- Shout_SCL_SpiderLyre_Perform
properties:
  Details: 'Range: Self'
---

# 거미의 리라 연주 (Play the Spider's Lyre)

> 참고: [공연 (동음이의)](../../disambiguation/perform-disambiguation.md)

**거미의 리라 연주**는 장착한 [악기](../../items/other/musical-instruments.md)로 기능상 동일한 곡 '힘'을 연주할 수 있게 해 주는 자유 행동이다.

## 설명

고뇌하는 바드의 발라드를 연주해 주변 사람들을 격려하고 고무한다.

## 속성

- **세부 정보**: 사거리: 자신

## 기술 정보

UID

`Shout_SCL_SpiderLyre_Perform`

주문 플래그

DontAbortPerforming, [HasVerbalComponent](../../spells/technical/hasverbalcomponent-spell-flag.md), ImmediateCast

## 상태: 공연 중 '힘'

**[공연 중 '힘'](../../conditions/performing-the-power.md)**

- 곡을 연주하는 중이다. 근처에서 같은 곡을 공연하면 합류할 수 있다.

## 상태: 형편없는 공연

**[형편없는 공연](../../conditions/poor-performance.md)**

- 누가 돌을 던지기 전에 그만두는 편이 좋겠다.

## 습득 방법

아이템으로 부여:

- [거미의 리라](../../items/other/spiders-lyre.md)

## 비고

- 여러 캐릭터가 공연 행동을 사용하면 서로 박자를 맞춰 함께 연주한다. [최후의 날 서커스](../../locations/circus-of-the-last-days.md)에 있는 바드처럼 근처의 바드도 공연에 합류할 수 있다.
  - 여러 캐릭터가 같은 곡을 공연하면 곡이 연주되는 동안 각 악기 소리가 함께 들린다 (예: [류트](../../items/other/lute.md)와 [바이올린](../../items/other/violin.md)).
  - 게임 오디오 설정에서 주변음 음량을 0이나 그 근처로 낮추면 여러 악기 소리가 더 잘 들린다.
    - 여러 악기가 어우러지는 예로, 케더릭 쏜을 쓰러뜨린 뒤 플레이어 캐릭터가 바이올린으로 알피라의 류트 연주에 합류해 티플링 아이들을 위해 공연하는 장면이 있다.
- 근처의 NPC들이 공연을 들으러 모여들어 공연가에게 주의를 집중한다. 이는 소매치기와 도둑질의 기회가 될 수 있다. 순찰 중인 NPC 상당수는 이 방법으로 주의를 돌릴 수 없다.
- 공연가에게 [악기 숙련](../../core-rules/proficiency.md)이 있으면 [공연](../../core-rules/skills/performance.md) 판정을 한다. 성공하면 공연이 끝날 때 모인 관객이 [동전 던지기](toss-a-coin.md)로 공연가에게 팁을 준다. 다만 공연에 성공해도 모든 관객이 팁을 주는 것은 아니다.
- 공연 판정의 [난이도](../../core-rules/dice-rolls.md)는 관객 수에 따라 달라진다:
  - 관객 1명: 난이도 10
  - 관객 2-3명: 난이도 12
  - 관객 4-5명: 난이도 15
  - 관객 6-7명: 난이도 18
  - 관객 8명 이상: 난이도 20
- 악기를 장착한 캐릭터는 누구나 공연 행동을 사용할 수 있다. 그러나 악기 숙련이 없는 캐릭터가 사용하면 [형편없는 공연](../../conditions/poor-performance.md)이 된다. 관객은 짜증스러운 반응을 보이며 즉시 자리를 뜬다.
- 공연은 자유 행동이며 전투 중에도 사용할 수 있다. 공연 중인 캐릭터가 [위협받음](../../conditions/threatened.md) 같은 상태를 하나라도 받으면 공연이 끝난다.

---
id: perform-old-time-battles
title_en: Perform 'Old Time Battles'
title_ko: 공연 '옛 시절의 전투'
translation: {status: draft, translator: fable, glossary: 0.5-draft}
section: features/actions
source_url: https://bg3.wiki/wiki/Perform_'Old_Time_Battles'
source_revision: 421747
source_lastmod: '2026-11-28T13:25:02Z'
retrieved: '2026-12-03'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Class actions
- Performable music
uids:
- Shout_Bard_Perform_Stargazing_Drum
- Shout_Bard_Perform_Stargazing_Flute
- Shout_Bard_Perform_Stargazing_Lute
- Shout_Bard_Perform_Stargazing_Lyre
- Shout_Bard_Perform_Stargazing_Violin
- Shout_Bard_Perform_Stargazing_Whistle
properties:
  Details: 'Range: Self'
---

# 공연 '옛 시절의 전투' (Perform 'Old Time Battles')

**공연 '옛 시절의 전투'**는 장착한 [악기](../../items/other/musical-instruments.md)로 '옛 시절의 전투'라는 곡을 연주할 수 있게 해 주는 자유 행동이다.

## 설명

흥을 돋우는 전투가를 연주해 주변 사람들을 끌어모으고 즐겁게 한다.

## 속성

- **세부 정보**: 사거리: 자신

## 기술 정보

UID

`Shout_Bard_Perform_Stargazing_Drum`

`Shout_Bard_Perform_Stargazing_Flute`

`Shout_Bard_Perform_Stargazing_Lute`

`Shout_Bard_Perform_Stargazing_Lyre`

`Shout_Bard_Perform_Stargazing_Violin`

`Shout_Bard_Perform_Stargazing_Whistle`

주문 플래그

DontAbortPerforming, [HasVerbalComponent](../../spells/technical/hasverbalcomponent-spell-flag.md), ImmediateCast

## 상태: 공연 중 '옛 시절의 전투'

**[공연 중 '옛 시절의 전투'](../../conditions/performing-old-time-battles.md)**

- 곡을 연주하고 있다. 근처에서 같은 곡을 공연하면 합주에 참여한다.

## 상태: 형편없는 공연

**[형편없는 공연](../../conditions/poor-performance.md)**

- 누가 돌을 던지기 전에 그만두는 편이 좋을지도 모른다.

## 습득 방법

다른 습득 방법:

- [악기](../../items/other/musical-instruments.md)를 장착하고 있으면 된다.

## 비고

- 여러 캐릭터가 공연 행동을 사용하면 박자를 맞춰 함께 연주한다. [최후의 날 서커스](../../locations/circus-of-the-last-days.md)에 있는 바드처럼 근처의 바드도 공연에 합류할 수 있다.
  - 여러 캐릭터가 같은 곡을 공연하면 곡이 연주되는 동안 각 악기 소리가 함께 들린다 (예: [류트](../../items/other/lute.md)와 [바이올린](../../items/other/violin.md)).
  - 게임 오디오 설정에서 환경음 음량을 0이나 그 근처로 낮추면 여러 악기 소리를 더 쉽게 들을 수 있다.
    - 여러 악기가 조화를 이루는 예는 케더릭 쏜을 쓰러뜨린 뒤, 바이올린을 든 플레이어 캐릭터가 류트를 든 알피라와 함께 티플링 아이들을 위해 공연할 때 볼 수 있다.
- 근처의 NPC들이 공연을 들으러 모여들어 공연자에게 주의를 집중한다. 이때 소매치기와 도둑질을 할 기회가 생길 수 있다. 순찰 중인 NPC 다수는 이런 식으로 주의를 돌릴 수 없다.
- 공연자에게 [악기 숙련](../../core-rules/proficiency.md)이 있으면 [공연](../../core-rules/skills/performance.md) 판정을 한다. 성공하면 공연이 끝날 때 모인 청중이 [동전 던지기](toss-a-coin.md)로 공연자에게 팁을 준다. 다만 공연에 성공했다고 해서 참석자 전원이 반드시 팁을 주는 것은 아니다.
- 공연 판정의 [난이도](../../core-rules/dice-rolls.md)는 청중 규모에 따라 달라진다:
  - 청중 1명: 난이도 10
  - 청중 2-3명: 난이도 12
  - 청중 4-5명: 난이도 15
  - 청중 6-7명: 난이도 18
  - 청중 8명 이상: 난이도 20
- 악기를 장착한 캐릭터라면 누구나 공연 행동을 사용할 수 있다. 하지만 악기 숙련이 없는 캐릭터가 사용하면 [형편없는 공연](../../conditions/poor-performance.md)이 된다. 이 경우 청중이 짜증스러운 반응을 보이며 즉시 자리를 뜬다.
- 공연은 자유 행동이며 전투 중에도 사용할 수 있다. 공연 중인 캐릭터가 [위협받음](../../conditions/threatened.md) 같은 상태를 하나라도 받으면 공연이 끝난다.

- 옛 시절의 전투(바드 버전)의 관현악 버전([옛 시절의 전투 1부](https://www.youtube.com/watch?v=6GSMhFofV_A)와 [옛 시절의 전투 2부](https://www.youtube.com/watch?v=GR0XFRvpCKs))은 [와르가즈](../../creatures/wwargaz.md)와 싸우는 동안 들을 수 있다.[*확인 필요*]

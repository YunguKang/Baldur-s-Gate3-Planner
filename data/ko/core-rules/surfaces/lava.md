---
id: lava
title_en: Lava
title_ko: 용암
translation: {status: draft, translator: fable, glossary: 0.5-draft}
section: core-rules/surfaces
source_url: https://bg3.wiki/wiki/Lava
source_revision: 371593
source_lastmod: '2026-11-22T06:48:02Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Surfaces
- Areas
---

# 용암 (Lava)

**용암**은 [범위](../areas.md)의 하나다. 용암을 지나는 캐릭터는 느려지고 턴마다 막대한 화염 피해를 받는다.

## 설명

턴마다 10d6의 [화염](../damage-types/fire.md) 피해를 준다.

## 속성

- 유형: [지면 효과](../areas.md)

## 상태: 녹아내림

**[녹아내림](../../conditions/melting.md)**

지속 시간: 지면 효과 위에 있는 동안

- 턴마다 10d6의 [화염](../damage-types/fire.md) 피해를 받는다.

## 상태: 험지: 용암

**[험지: 용암](../../conditions/difficult-terrain-lava.md)**

지속 시간: 지면 효과 위에 있는 동안

- [이동 속도](../resources.md)가 절반이 된다.

## 생성

이 범위는 다음으로 생성할 수 있다.

### 주문과 행동

- [용암 생성](../../features/actions/create-lava.md)

## 비고

- [녹아내림](../../conditions/melting.md)으로 죽은 NPC는 *불타 재가 되며*:
  - 더 이상 [망자와 대화](../../spells/level-3/speak-with-dead.md)의 대상이 될 수 없다
  - 살펴보면 군데군데 주황색으로 빛나는 그을린 외형이 된다
  - 특정 아이템을 잃을 수 있다
    - 특히 네레가 녹아내려 불타 재가 되면 [네레의 머리](../../items/other/neres-head.md)를 얻을 수 없게 되어 [네레의 머리 전달](../../quests/deliver-neres-head.md)에 실패한다
- 캐릭터는 다음의 경우 불타 재가 되지 않는다:
  - 파티원인 경우
  - 용암 위에 서 있다가 [화염](../damage-types/fire.md) 이외의 피해로 죽은 경우
  - 특정 수단으로 용암 속으로 밀려나 그때 받은 피해로 즉시(즉, 밀어낸 쪽의 턴에) 죽은 경우. 핵심은 "쓰러진 상태에서 처치됨"이 불타 재가 되는 것보다 우선하는 것으로 보인다는 점이다. 전부는 아니지만 예를 들면 다음과 같다:
    - [투척](../../features/actions/throw.md)당하는 것으로는 불타 재가 되지 **않는다**. [염동력](../../spells/level-5/telekinesis.md)도 마찬가지다.
    - [밀쳐짐](../../features/actions/shove.md)을 당하면 불타 재가 **된다**. [거인의 장화](../../features/actions/boot-of-the-giants.md)와 [기동 검무 (원거리)](../../features/actions/mobile-flourish-ranged.md)도 마찬가지다
    - 원래라면 불타 재가 되게 했을 이동 수단도 대상이 이미 [넘어짐](../../conditions/prone.md) 상태이면 그렇게 되지 않는다

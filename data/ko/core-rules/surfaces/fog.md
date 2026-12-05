---
id: fog
title_en: Fog
title_ko: 안개
translation: {status: draft, translator: fable, glossary: 0.5-draft}
section: core-rules/surfaces
source_url: https://bg3.wiki/wiki/Fog
source_revision: 448581
source_lastmod: '2026-11-26T20:58:19Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Clouds
- Areas
---

# 안개 (Fog)

> 참고: [안개구름](../../spells/level-1/fog-cloud.md)

**안개**는 안에 있는 크리처를 실명시키고 가리며 시야를 막는 [구름](https://bg3.wiki/wiki/Cloud)이다. NPC의 시야 원뿔을 막고, 시야가 필요한 공격과 주문을 쓸 수 없게 한다.

## 설명

안에 있는 크리처를 심하게 가리고 실명시킨다.

## 속성

- 유형: [구름](../areas.md)

## 상태: 실명

**[실명](../../conditions/blinded.md)**

지속 시간: 지면 효과 위에 있는 동안

- [명중 굴림](../attacks.md)에 [불리점](../advantage.md)을 받는다. 공격과 주문의 사거리가 3 m (10 ft)로 줄어든다.
- 실명 상태인 크리처를 대상으로 한 명중 굴림은 [이점](../advantage.md)을 얻는다.

## 생성

이 범위는 다음으로 생성할 수 있다.

### 아이템

- [교활한 안개의 망토](../../equipment/cloaks/cloak-of-cunning-brume.md)
- [해머그림 안개 목걸이](../../equipment/amulets/hammergrim-mist-amulet.md)

### 주문과 행동

- [안개구름](../../spells/level-1/fog-cloud.md)
- [야생 마법: 안개](../../features/actions/wild-magic-fog.md)

## 비고

- 내부 부스트 `IgnoreSurfaceCover`와 관련해 **안개**에서 드러나는 알려진 버그가 있다. 구체적으로, 지면 효과의 속성이 `CanSeeThrough = false`이면서 `CanShootThrough = true`이면([안개구름](../../spells/level-1/fog-cloud.md)처럼), 활성화된 `IgnoreSurfaceCover` 부스트가 *어떤 것이든* 있으면 크리처가 그 너머를 볼 수 있다. 반대로 `CanShootThrough = false`이면([어둠](../../spells/level-2/darkness.md)처럼), 크리처가 그 너머를 보려면 특정 부스트인 `IgnoreSurfaceCover(SurfaceDarknessCloud)`가 있어야 한다. 그 결과 마법의 어둠 너머를 보게 해 주는 특성(예: [악마의 시야](../../features/passive/devils-sight.md))은 암묵적으로 안개 너머도 보게 해 주지만, 안개 전용 보호 효과는 어둠에는 통하지 않는다.

- [시야 메커니즘](../sight-mechanics.md) 문서에서 이 버그를 더 자세히 설명한다.

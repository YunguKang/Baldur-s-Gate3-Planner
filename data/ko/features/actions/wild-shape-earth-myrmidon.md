---
id: wild-shape-earth-myrmidon
title_en: 'Wild Shape: Earth Myrmidon'
title_ko: '야생 변신: 대지 미르미돈'
translation: {status: draft, translator: fable, glossary: 0.5-draft}
section: features/actions
source_url: https://bg3.wiki/wiki/Wild_Shape:_Earth_Myrmidon
source_revision: 424916
source_lastmod: '2026-11-28T13:25:08Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Class actions
- Bonus actions
- Wild Shape actions
uids:
- Shout_WildShape_Myrmidon_Earth
properties:
  Cost: Bonus Action + 2 Wild Shape Charges
---

# 야생 변신: 대지 미르미돈 (Wild Shape: Earth Myrmidon)

**야생 변신: 대지 미르미돈**은 [달의 회합](../../classes/subclasses/circle-of-the-moon.md) 드루이드가 사용할 수 있는 [전투 야생 변신](combat-wild-shape.md) 형상이다.

## 설명

대지 미르미돈의 형상을 취한다.

대지 미르미돈 형상은 시작 [생명력](../../core-rules/hit-points.md)이 103이며 드루이드 레벨 2마다 증가한다. [진흙을 금속으로](muck-to-metal.md), [진흙 투척](sludgy-sling.md), [땅굴 파기](burrow-earth-myrmidon.md)를 시전할 수 있다.

## 속성

- **비용**: [추가 행동](../../core-rules/resources.md) + 2 [야생 변신 충전](../other/wild-shape-charge.md)

## 상위 레벨에서

대지 미르미돈 형상의 생명력은 아래 표와 같이 드루이드 레벨에 따라 증가한다.

| 드루이드 레벨 | 생명력 |
|---|---|
| 10 | 103 |
| 12 | 124 |

## 기술 정보

UID

`Shout_WildShape_Myrmidon_Earth`

주문 플래그

[HasSomaticComponent](../../spells/technical/hassomaticcomponent-spell-flag.md), UnavailableInDialogs

## 상태: 야생 변신: 대지 미르미돈

**[야생 변신: 대지 미르미돈](../../conditions/wild-shape-earth-myrmidon-condition.md)**

지속 시간: [긴 휴식](../../core-rules/resting.md) 전까지

- 대지 미르미돈으로 야생 변신함

### 크리처: 대지 미르미돈

| [근력](../../core-rules/abilities/strength.md) **18** (+4) | [민첩](../../core-rules/abilities/dexterity.md) **10** | [건강](../../core-rules/abilities/constitution.md) **17** (+3) |
|---|---|---|
| 생명력 | 생명력 | 127 |
| 방어력 | 방어력 | 18 |

- **[땅굴 파기](burrow-earth-myrmidon.md) (추가 행동 + 이동 속도)**: 땅속으로 삼켜졌다가 흙을 무섭게 터뜨리며 다시 솟아올라 주변 적에게 피해를 준다.

- **[야생 변신 해제](dismiss-wild-shape.md)**: 야생 변신을 해제하고 원래 형상으로 돌아간다.

- **[원소 순간이동](elemental-warp.md) (추가 행동)**: 은빛 안개에 둘러싸여, 볼 수 있는 비어 있는 공간으로 순간이동한다.

- **[접지된 천둥 타격](grounded-thunder-strike.md) (행동)**: 돌과 천둥의 주먹으로 적을 후려치며, 적을 [넘어짐](../../conditions/prone.md) 상태로 만들 수 있다.

- **[달빛 치유](lunar-mend.md) (추가 행동 + 1레벨 주문 슬롯)**: 야생 변신 중에 [주문 슬롯](../../spells/spells.md)을 소모해 [생명력](../../core-rules/hit-points.md)을 회복한다. 주문 슬롯 레벨당 [생명력](../../core-rules/hit-points.md)을 1d8 회복한다.

- **[진흙을 금속으로](muck-to-metal.md) (이동 속도)**: 미끄러운 몸을 강철 같은 물질로 굳혀 [방어력](../../core-rules/armour-class.md)을 2 높인다.

- **[진흙 투척](sludgy-sling.md) (행동)**: 고통스러울 만큼 무거운 진흙으로 크리처들을 뒤덮고, 자신 주변을 걸쭉한 진흙으로 덮는다.

## 습득 방법

클래스:

- 클래스 레벨 10: [달의 회합](../../classes/subclasses/circle-of-the-moon.md)

이 주문은 다음 주문의 변형이다:<br>[야생 변신](wild-shape.md)

## 비고

- 이 형상은 야생 변신 충전을 2 소모한다
- [접지된 천둥 타격](grounded-thunder-strike.md)의 툴팁에는 피해가 1d10 + 근력 수정치 [타격](../../core-rules/damage-types/bludgeoning.md) + 1d10 [천둥](../../core-rules/damage-types/thunder.md) 피해로 잘못 표시된다.

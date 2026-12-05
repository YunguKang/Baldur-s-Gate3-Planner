---
id: wild-shape-sabre-toothed-tiger
title_en: 'Wild Shape: Sabre-Toothed Tiger'
title_ko: '야생 변신: 검치호'
translation: {status: draft, translator: fable, glossary: 0.5-draft}
section: features/actions
source_url: https://bg3.wiki/wiki/Wild_Shape:_Sabre-Toothed_Tiger
source_revision: 414439
source_lastmod: '2026-11-28T13:25:02Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Class actions
- Bonus actions
- Wild Shape actions
uids:
- Shout_Wildshape_SaberTooth_Tiger
properties:
  Cost: Bonus Action + Wild Shape Charge
---

# 야생 변신: 검치호 (Wild Shape: Sabre-Toothed Tiger)

**야생 변신: 검치호**는 [달의 회합](../../classes/subclasses/circle-of-the-moon.md) 드루이드가 사용할 수 있는 [전투 야생 변신](combat-wild-shape.md) 형상이다.

## 설명

[갑옷 찢기](shred-armour.md)를 사용하고 생명력을 [재생](../../conditions/animalistic-vitality.md)할 수 있는 **검치호**의 형상을 취한다.

검치호 형상은 시작 [생명력](../../core-rules/hit-points.md)이 62이며 드루이드 레벨 2마다 증가한다.

## 속성

- **비용**: [추가 행동](../../core-rules/resources.md) + [야생 변신 충전](../other/wild-shape-charge.md)

## 상위 레벨에서

검치호 형상의 생명력과 피해는 아래 표와 같이 드루이드 레벨에 따라 증가한다.

| 드루이드 레벨 | 생명력 | [물기](bite-sabre-toothed-tiger.md) | [경정맥 타격](jugular-strike.md) | [갑옷 찢기](shred-armour.md) |
|---|---|---|---|---|
| 8 | 62 | 1d8 | 1d8 | 1d8 |
| 10 | 74 | 1d8 | 1d8 | 1d8 |
| 12 | 89 | 1d10 | 1d10 | 1d10 |

## 기술 정보

UID

`Shout_Wildshape_SaberTooth_Tiger`

주문 플래그

[HasSomaticComponent](../../spells/technical/hassomaticcomponent-spell-flag.md), UnavailableInDialogs

## 상태: 야생 변신: 검치호

**[야생 변신: 검치호](../../conditions/wild-shape-sabre-toothed-tiger-condition.md)**

지속 시간: [긴 휴식](../../core-rules/resting.md) 전까지

- 검치호로 야생 변신함

### 크리처: 검치호

| [근력](../../core-rules/abilities/strength.md) **18** (+4) | [민첩](../../core-rules/abilities/dexterity.md) **13** (+1) | [건강](../../core-rules/abilities/constitution.md) **15** (+2) |
|---|---|---|
| 생명력 | 생명력 | 62 |
| 방어력 | 방어력 | 13 |
| 이동 속도 | 이동 속도 | 12 m (40 ft) |

- **[물기](bite-sabre-toothed-tiger.md) (행동)**: 대상을 문다.

- **[야생 변신 해제](dismiss-wild-shape.md)**: 야생 변신을 해제하고 원래 형상으로 돌아간다.

- **[강화 도약](enhanced-jump.md) (추가 행동 + 이동 속도)**: 위로, 아래로, 건너편으로 도약한다. [근력](../../core-rules/abilities/strength.md)이 도약할 수 있는 거리에 영향을 준다.

- **[경정맥 타격](jugular-strike.md) (행동)**: 크리처의 목을 향해 달려든다. 대상이 [넘어짐](../../conditions/prone.md) 상태이면 2d6 + 근력 또는 민첩 수정치 [관통](../../core-rules/damage-types/piercing.md) 피해를 추가로 준다.

- **[달빛 치유](lunar-mend.md) (추가 행동 + 1레벨 주문 슬롯)**: 야생 변신 중에 [주문 슬롯](../../spells/spells.md)을 소모해 [생명력](../../core-rules/hit-points.md)을 회복한다. 주문 슬롯 레벨당 [생명력](../../core-rules/hit-points.md)을 1d8 회복한다.

- **[갑옷 찢기](shred-armour.md) (행동)**: 대상의 약점을 찢어 [방어력](../../core-rules/armour-class.md)을 2 낮춘다.

## 습득 방법

클래스:

- 클래스 레벨 8: [달의 회합](../../classes/subclasses/circle-of-the-moon.md)

이 주문은 다음 주문의 변형이다:<br>[야생 변신](wild-shape.md)

## 비고

- 게임 내 설명과 달리 [갑옷 찢기](shred-armour.md) 공격은 실제로 대상의 방어력을 1이 아니라 2 낮춘다.

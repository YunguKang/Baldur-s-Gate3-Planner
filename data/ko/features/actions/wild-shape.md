---
id: wild-shape
title_en: Wild Shape
title_ko: 야생 변신
translation: {status: draft, translator: fable, glossary: 0.5-draft}
section: features/actions
source_url: https://bg3.wiki/wiki/Wild_Shape
source_revision: 439088
source_lastmod: '2026-11-25T16:29:08Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Class actions
- Actions
- Wild Shape actions
properties:
  Cost: Action + Wild Shape Charge
---

# 야생 변신 (Wild Shape)

> 참고: [전투 야생 변신](combat-wild-shape.md), 전용 형태가 추가된 [달의 회합](../../classes/subclasses/circle-of-the-moon.md) [드루이드](../../classes/druid.md)의 강화판.

**야생 변신**은 [드루이드](../../classes/druid.md)가 2레벨에 얻는 클래스 행동으로, 전투에서 싸우거나 주변 환경을 탐험하기 위해 마법으로 다양한 크리처로 변신할 수 있게 한다.

## 설명

마법으로 야수의 형상을 취합니다.

동물 형상일 때는 *말하거나* [주문](../../spells/spells.md)을 *시전할* 수 없습니다. [지능](../../core-rules/abilities/intelligence.md), [지혜](../../core-rules/abilities/wisdom.md), [매력](../../core-rules/abilities/charisma.md) 수치를 제외하고 야수 형태의 속성을 갖게 됩니다.

야수 형태의 [생명력](../../core-rules/hit-points.md)이 0이 되면 원래 형태로 돌아옵니다.

## 속성

- **비용**: [행동](../../core-rules/resources.md) + [야생 변신 충전](../other/wild-shape-charge.md)
- **세부 정보**

- [야생 변신: 오소리](wild-shape-badger.md), [야생 변신: 고양이](wild-shape-cat.md), [야생 변신: 거미](wild-shape-spider.md), [야생 변신: 늑대](wild-shape-wolf.md) 형태를 쓸 수 있게 된다.
- 달의 회합 드루이드만 [야생 변신: 곰](wild-shape-bear.md) 형태를 쓸 수 있게 된다.
- 야생 변신 중에는 신체 **능력치**([근력](../../core-rules/abilities/strength.md), [민첩](../../core-rules/abilities/dexterity.md), [건강](../../core-rules/abilities/constitution.md))가 해당 크리처의 능력치가 된다. [생명력](../../core-rules/hit-points.md)과 [방어력](../../core-rules/armour-class.md)도 변신한 크리처의 것이 된다. 정신 능력치([지능](../../core-rules/abilities/intelligence.md), [지혜](../../core-rules/abilities/wisdom.md), [매력](../../core-rules/abilities/charisma.md))는 원래 형태의 것을 유지한다. [이동 속도](../../core-rules/resources.md)는 종족 이동 속도를 기준으로 하지만, 일부 형태는 보너스를 더한다.
- 생명력이 0이 되면 원래 형태로 돌아온다(생명력은 야생 변신 전과 같다). 야생 변신 형태의 생명력을 0 아래로 떨어뜨리는 피해를 받으면, 남은 피해는 원래 형태에 적용된다. 남은 피해가 원래 형태의 생명력까지 0으로 만들 만큼이면, 통상의 죽음 내성 굴림을 건너뛰고 즉사한다.
- 야생 변신에 들어가기 *전에* [집중](../../core-rules/concentration.md) [주문](../../spells/spells.md)을 시전했다면, 야생 변신에 들어가도 그 주문에 대한 집중은 끝나지 *않는다*.
- 야생 변신 중에는 주문을 시전할 수 없으며, 나아가 야생 변신이 제공하는 행동 외에는 어떤 행동도 할 수 없다.
- 장착한 아이템은 야수 형태에 합쳐지며, 원래 형태로 돌아올 때까지 아무 효과도 내지 않는다.
- 야생 변신 중에도 평소의 [기술](../../core-rules/abilities.md) 숙련과 [내성 굴림 숙련](../../core-rules/saving-throws.md)은 유지되지만, 근력·민첩·건강 기반 굴림의 총 보너스는 새 동물 형태의 능력치에 영향을 받는다.
- 야수 형태에는 고정된 기본 [생명력](../../core-rules/hit-points.md)이 있으며, 각 크리처 유형을 해금한 뒤 [드루이드](../../classes/druid.md) 클래스 레벨이 두 번 오를 때마다 증가한다. 생명력 증가량은 사용하는 형태에 따른 계수로 계산한다.
  - 검치호, 표범: 1.15
  - 미르미돈, 로테, 아울베어: 1.2
  - 곰, 오소리, 거미: 1.3
  - 늑대: 1.4
- **야생 변신 향상** - 야수 형태 공격이 주는 피해는 4레벨에 사용하는 형태에 따라 추가 피해를 얻는다.
  - 1d4 피해: 곰 (발톱), 고양이 (발톱), 동굴곰 (발톱), 다이어 레이븐 (부리, 시야 찢기), 아울베어 (발톱, 파열, 짓누르는 비행), 표범 (물기)
  - 1d6 피해: 오소리 (물기, 발톱), 딥 로테 (들이받기, 돌진), 딜로포사우루스 (물기, 덮치기, 부식성 침), 표범 (경정맥 타격, 덮치기), 검치호 (물기, 경정맥 타격, 갑옷 찢기), 거미 (물기), 늑대 (물기, 약점 노출 물기)
  - 이 모든 공격의 피해 주사위는 8레벨에 한 단계(예: 1d4에서 1d6으로) 커지고, 12레벨에 다시 한 단계 커진다.
- 야생 변신 형태의 특수 공격 난이도는 다음과 같이 정해진다: 8 + 숙련 + 지혜 수정치.
- 변신한 상태에서 월드나 야영지에 있는 파티원(활성·비활성 모두, [용병](../../core-rules/hirelings.md) 포함)에게 말을 걸면 잠시 원래 형태로 돌아오며, 대화가 끝나면 야생 변신 충전을 소모하지 않고 야생 변신이 재개된다. 이 기능은 [위더스](../../creatures/withers.md)와 [미조라](../../creatures/mizora.md)에게도 작동한다. 그 밖의 동료가 아닌 NPC와 대화를 시작하려면, 변신한 캐릭터가 [야생 변신 해제](dismiss-wild-shape.md)를 한 뒤 야생 변신 충전을 추가로 소모해 야생 변신을 다시 해야 한다.
- 동물 유형 형태로 변신해 있으면 주문이나 물약 없이도 월드의 다른 동물들의 말을 자유롭게 이해할 수 있다. 다만 변신이 플레이어에게 [동물과 대화](../../conditions/speak-with-animals-condition.md) 상태를 부여하는 것은 아니다. 달의 회합 드루이드의 **전투 야생 변신**으로 얻는 미르미돈 형태에서는 작동하지 않는다.
- 많은 아이템, 재주, 클래스 특성은 야생 변신 중에 작동하지 않는다. 무엇이 작동하고 작동하지 않는지에 대한 상세한 목록은 **[야생 변신 중 작동하는 특성 목록](../../lists/list-of-features-that-work-in-wild-shape.md)** 참고.

## 상위 레벨에서

- 4레벨에 [야생 변신: 딥 로테](wild-shape-deep-rothe.md) 형태를 쓸 수 있게 된다.
- 6레벨에 [야생 변신: 표범](wild-shape-panther.md)과 [야생 변신: 아울베어](wild-shape-owlbear.md) 형태를 쓸 수 있게 된다.
- 10레벨에 [야생 변신: 딜로포사우루스](wild-shape-dilophosaurus.md) 형태를 쓸 수 있게 된다.

## 모든 야생 변신 형태

### 동물

| 크리처 | 습득<br>레벨 | 기본<br>방어력 | 방어력<br> 민첩 수정치 | 방어력 | 생명력<br>(기본) | 생명력<br>(12레벨) | 근력 | 민첩 | 건강 |
|---|---|---|---|---|---|---|---|---|---|
| [오소리](wild-shape-badger.md) | 2 | 10 | +0 | 10 | 13 | 48 | 14 | 10 | 15 |
| [곰](wild-shape-bear.md) | 2* | 12 | +0 | 12 | 30 | 111 | 19 | 10 | 16 |
| [고양이](wild-shape-cat.md) | 2 | 10 | +2 | 12 | 2 | 2 | 6 | 15 | 10 |
| [동굴곰](wild-shape-cave-bear.md) | 2** | 10 | +0 | 10 | 30 | 117 | 20 | 10 | 16 |
| [거미](wild-shape-spider.md) | 2 | 11 | +3 | 14 | 20 | 74 | 14 | 16 | 12 |
| [늑대](wild-shape-wolf.md) | 2 | 12 | +2 | 14 | 18 | 97 | 17 | 15 | 15 |
| [딥 로테](wild-shape-deep-rothe.md) | 4 | 10 | +0 | 10 | 23 | 48 | 18 | 10 | 14 |
| [다이어 레이븐](wild-shape-dire-raven.md) | 4* | 14 | +2 | 16 | 13 | 13 | 6 | 14 | 8 |
| [표범](wild-shape-panther.md) | 6 | 12 | +2 | 14 | 45 | 68 | 14 | 15 | 10 |
| [아울베어](wild-shape-owlbear.md) | 6 | 14 | +1 | 15 | 65 | 112 | 20 | 12 | 17 |
| [검치호](wild-shape-sabre-toothed-tiger.md) | 8* | 12 | +1 | 13 | 67 | 89 | 18 | 13 | 15 |
| [딜로포사우루스](wild-shape-dilophosaurus.md) | 10 | 13 | +1 | 14 | 74 | 96 | 19 | 13 | 17 |

### 미르미돈

| 크리처 | 습득<br>레벨 | 기본<br>방어력 | 방어력<br>민첩 수정치 | 방어력 | 생명력<br>(기본) | 생명력<br>(12레벨) | 근력 | 민첩 | 건강 |
|---|---|---|---|---|---|---|---|---|---|
| [공기 미르미돈](wild-shape-air-myrmidon.md) | 10* | 16 | +2 | 18 | 90 | 108 | 18 | 14 | 14 |
| [대지 미르미돈](wild-shape-earth-myrmidon.md) | 10* | 18 | +0 | 18 | 103 | 124 | 18 | 10 | 17 |
| [화염 미르미돈](wild-shape-fire-myrmidon.md) | 10* | 14 | +4 | 18 | 90 | 108 | 13 | 18 | 15 |
| [물 미르미돈](wild-shape-water-myrmidon.md) | 10* | 16 | +2 | 18 | 90 | 108 | 18 | 14 | 16 |

- * *[달의 회합](../../classes/subclasses/circle-of-the-moon.md) [드루이드](../../classes/druid.md)만 사용할 수 있다.*
- ** *[할신](../../creatures/halsin.md)만 사용할 수 있다. 할신은 이 형태를 항상 알고 있지만, 사용하려면 드루이드 2레벨이 제공하는 [야생 변신 충전](../other/wild-shape-charge.md)이 여전히 필요하다.*

## 변형

- [야생 변신: 오소리](wild-shape-badger.md)
- [야생 변신: 곰](wild-shape-bear.md)
- [야생 변신: 고양이](wild-shape-cat.md)
- [야생 변신: 딜로포사우루스](wild-shape-dilophosaurus.md)
- [야생 변신: 다이어 레이븐](wild-shape-dire-raven.md)
- [야생 변신: 딥 로테](wild-shape-deep-rothe.md)
- [야생 변신: 표범](wild-shape-panther.md)
- [야생 변신: 아울베어](wild-shape-owlbear.md)
- [야생 변신: 검치호](wild-shape-sabre-toothed-tiger.md)
- [야생 변신: 거미](wild-shape-spider.md)
- [야생 변신: 늑대](wild-shape-wolf.md)
- [야생 변신: 공기 미르미돈](wild-shape-air-myrmidon.md)
- [야생 변신: 대지 미르미돈](wild-shape-earth-myrmidon.md)
- [야생 변신: 화염 미르미돈](wild-shape-fire-myrmidon.md)
- [야생 변신: 물 미르미돈](wild-shape-water-myrmidon.md)

## 습득 방법

클래스:

- 클래스 레벨 2: [드루이드](../../classes/druid.md)

## 비고

- 2023년 만우절에 라리안 스튜디오는 드루이드의 새로운 야생 변신인 [워터딥산 치즈 덩어리](../../items/consumables/waterdhavian-cheese-wheel.md)를 "발표"하는 [트윗](https://twitter.com/larianstudios/status/1642089543389130752)을 올렸다.
- [기괴체 형상](aberrant-shape.md)은 [얼리 액세스](../../meta/early-access.md)에 있던 [일리시드 능력](../illithid-powers/illithid-powers.md) [드루이드](../../classes/druid.md) 추가 행동으로, 드루이드를 [인텔렉트 디바우러](../../creatures/intellect-devourer.md)로 변하게 했다.
- 게임 파일의 미사용 아이콘으로 보아, 출시 전에 게임에서 삭제된 야생 변신 형태가 여럿 있다. 특히 쥐, 박쥐, 멧돼지 야생 변신은 완성된 아이콘이 있다. 다소 의아하게도 [시리의 시야: 데바 소환](../../spells/level-6/sights-of-the-seelie-summon-deva.md)의 야생 변신 아이콘도 존재한다. 공식 툴킷의 미사용 주문 설명에 따르면 짧은 휴식당 한 번 [데바](../../creatures/deva.md)로 야생 변신하는 능력을 얻는 방법이 있었던 것으로 보인다.
- PS5에서는 야생 변신 중인 캐릭터를 조종할 때 컨트롤러의 라이트 색이 파란색에서 보라색으로 바뀐다.
- 내성 굴림에 고정되지 않은 [난이도](../../core-rules/dice-rolls.md)를 쓰는 야생 변신 행동은, 캐릭터가 마지막으로 1레벨을 찍은 클래스의 주문 시전 능력치 수정치를 사용한다. 캐릭터가 드루이드에서 다른 클래스로 멀티클래스했다면 이것이 지혜가 아닐 수 있다.

## 참고

- [야생 변신 중 작동하는 특성 목록](../../lists/list-of-features-that-work-in-wild-shape.md)

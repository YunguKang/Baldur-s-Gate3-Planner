---
id: lathanders-blessing
title_en: Lathander's Blessing
title_ko: 라센더의 축복
translation: {status: draft, translator: fable, glossary: 0.5-draft}
section: features/passive
source_url: https://bg3.wiki/wiki/Lathander's_Blessing
source_revision: 432734
source_lastmod: '2026-11-28T13:24:14Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Passive item features
- Bugs
- Passive features
uids:
- CRE_LathandersBlessing_Passive
properties:
  _: 'Recharge: Long rest'
---

# 라센더의 축복 (Lathander's Blessing)

**라센더의 축복**은 사용자가 전투 중 쓰러질 때 사용자를 보호하는 지속 효과 특성이다.

## 설명

[긴 휴식](../../core-rules/resting.md)마다 한 번, 생명력이 0이 되면 [생명력](../../core-rules/hit-points.md) 2d6을 회복한다. 9 m (30 ft) 내의 아군도 [생명력](../../core-rules/hit-points.md) 1d6을 회복한다.

## 속성

- **세부 정보**

- 재충전: [긴 휴식](../../core-rules/resting.md)

## 기술 정보

UID

`CRE_LathandersBlessing_Passive`

속성 플래그: OncePerLongRest

스탯 펑터 컨텍스트: `OnDamaged`, `OnHealed`, `OnStatusApplied`

## 습득 방법

다음 무기가 부여한다:

- [라센더의 피](../../equipment/weapons/the-blood-of-lathander.md)

## 비고

- 사용자가 활동 중인 파티에 없으면 라센더의 축복은 발동하지 않는다. 예를 들어 [야영지](../../locations/campsite.md)에 남겨 둔 동료가 [수호의 유대](../../spells/level-2/warding-bond.md)를 통해 피해를 받아 생명력이 0이 되어도 효과가 발동하지 않는다.
- 라센더의 축복은 밀쳐지거나 던져지거나 그 밖의 방식으로 강제로 낭떠러지에 떨어지는 것은 막아 주지 않는다.

## 버그

- 라센더의 축복은 사용자의 아군 전체가 아니라 근처에 있는 활동 중인 파티원만 치유한다.
- 치유가 코딩된 방식 때문에, 라센더의 축복을 발동시킨 공격자가 치유의 출처로 간주된다. 그 결과 사용자가 [속삭이는 약속](../../equipment/rings/the-whispering-promise.md)을 장착하고 있어도 이 치유는 [축복받은 자비](blessed-mercy.md) 같은 치유 시 효과를 발동하지 않는다.
- `TargetConditions` 필드가 잘못 설정되어 있어, 추가 [생명력](../../core-rules/hit-points.md) 1d6이 [생명력](../../core-rules/hit-points.md) 2d6에 더해 사용자에게도 적용된다.
- 치유가 적용되는 방식에서 오는 타이밍 제약 때문에, 사용자는 전투 기록에 받았다고 표시된 치유를 항상 모두 받지는 못한다. 기대되는 1d6+2d6 [생명력](../../core-rules/hit-points.md) 대신 (안정화되면서) [생명력](../../core-rules/hit-points.md) 1만 받거나 [생명력](../../core-rules/hit-points.md) 1d6만 받는 경우가 많다. 또한 사용자가 치유를 받고도 사망 상태로 남아, 생명력이 남아 있는 채로 뒤질 수 있는 시체로 표시될 수도 있다.
- 라센더의 피가 `Local Item`을 통해 게임에 생성되면서 기술적 상태 `MAG_LATHANDERS_TRACKER`가 빠져 있어, 이 지속 효과의 긴 휴식당 한 번 재사용 대기는 긴 휴식 중에 *사용자에 대해서만* 갱신된다. 긴 휴식 동안 이 무기를 들고 있지 않았던 다른 캐릭터에게 무기를 장착시켜도 지속 효과가 다시 발동하지는 않는다. 또한 라센더의 축복은 [천사의 수면 물약](../../items/consumables/potion-of-angelic-slumber.md)을 마시거나 [신의 개입: 풍성한 부활](../actions/divine-intervention-opulent-revival.md)의 영향을 받아도 초기화되지 않는다.

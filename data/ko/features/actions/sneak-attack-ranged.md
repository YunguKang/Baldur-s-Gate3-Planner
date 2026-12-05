---
id: sneak-attack-ranged
title_en: Sneak Attack (Ranged)
title_ko: 암습 (원거리)
translation: {status: draft, translator: fable, glossary: 0.5-draft}
section: features/actions
source_url: https://bg3.wiki/wiki/Sneak_Attack_(Ranged)
source_revision: 427111
source_lastmod: '2026-11-28T13:21:31Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Weapon actions
- Actions
uids:
- Projectile_SneakAttack
- Interrupt_SneakAttack
- Interrupt_SneakAttack_Critical
properties:
  Cost: Action
  'Damage: 1~6': Normal weapon damage + 1d6 Weapon
  Details:
  - 'Range: Normal weapon range'
  - 'Recharge: Per turn'
---

# 암습 (원거리) (Sneak Attack (Ranged))

> 이 문서는 이 공격의 원거리 버전을 다룬다. 근접 버전은 [암습 (근접)](sneak-attack-melee.md) 문서를, 그 밖의 용법은 [암습 (동음이의)](../../disambiguation/sneak-attack-disambiguation.md) 문서를 참고.

**암습 (원거리)**는 [로그](../../classes/rogue.md)의 무기 행동이자 반응이다. 로그는 이 능력으로 적이 주의를 빼앗긴 틈을 타 원거리 무기로 급소에 추가 피해를 준다.

## 설명

[이점](../../core-rules/advantage.md)을 얻은 적에게 추가로 1d6 피해를 줍니다.

대상의 1.5 m (5 ft) 이내에 아군이 있고 자신이 [불리점](../../core-rules/advantage.md)을 받지 않았을 때도 암습을 쓸 수 있습니다.

## 속성

- **비용**: [행동](../../core-rules/resources.md)
- **피해: 1~6**: 일반 무기 피해+ 1d6 [무기](../../equipment/weapons/weapons.md)
- **세부 정보**
  - 사거리: 일반 무기 사거리
  - 재충전: 턴마다

## 상위 레벨에서

1레벨 이후 [로그](../../classes/rogue.md) 레벨 2마다 암습이 추가로 1d6 [물리](../../core-rules/damage.md) 피해를 주며, 11레벨에 6d6까지 늘어난다.

- 3레벨에 2d6 [무기](../../equipment/weapons/weapons.md)
- 5레벨에 3d6 [무기](../../equipment/weapons/weapons.md)
- 7레벨에 4d6 [무기](../../equipment/weapons/weapons.md)
- 9레벨에 5d6 [무기](../../equipment/weapons/weapons.md)
- 11레벨에 6d6 [무기](../../equipment/weapons/weapons.md)

## 기술 정보

UID

`Projectile_SneakAttack`

주문 플래그

CannotTargetItems, CannotTargetTerrain, [HasHighGroundRangeExtension](../../spells/technical/hashighgroundrangeextension-spell-flag.md), [IsHarmful](../../spells/technical/isharmful-spell-flag.md), [RangeIgnoreVerticalThreshold](../../spells/technical/rangeignoreverticalthreshold-spell-flag.md)

## 반응: 암습 (반응)

[암습](sneak-attack-reaction.md)

[이점](../../core-rules/advantage.md)을 얻은 적에게 추가 피해를 줍니다.

[불리점](../../core-rules/advantage.md)을 받은 채 공격하는 것이 아니라면, 인접한 아군에게 [위협받음](https://bg3.wiki/wiki/Threatened_(Condition)) 상태인 대상에게도 암습을 할 수 있습니다.

- 재충전: 턴마다
- UID `Interrupt_SneakAttack`

## 반응: 암습 (치명타)

[암습 (치명타)](sneak-attack-critical-hit.md)

[이점](../../core-rules/advantage.md)을 얻은 적에게 추가 피해를 줍니다.

[불리점](../../core-rules/advantage.md)을 받은 채 공격하는 것이 아니라면, 인접한 아군에게 [위협받음](https://bg3.wiki/wiki/Threatened_(Condition)) 상태인 대상에게도 암습을 할 수 있습니다.

- 재충전: 턴마다
- UID `Interrupt_SneakAttack_Critical`

## 습득 방법

클래스:

- 클래스 레벨 1: [로그](../../classes/rogue.md)

## 비고

- 암습은 이 행동으로 직접 쓸 수도 있고, 다른 원거리 무기 공격을 적중시킨 뒤 타격 후 반응으로 발동할 수도 있다. 이 반응은 [반응 탭](../../core-rules/actions.md)에서 설정하지만 [반응](../../core-rules/resources.md) 자원을 소모하지 않는다.
- 반응 시스템을 통해 발동 공격에 암습을 적용하면 [피해 라이더 원천](https://bg3.wiki/wiki/Damage_rider_source)으로 취급된다(전술가 이하 난이도에서만).
- 보조 손 공격으로 발동한 암습은 주 무기 손에 든 원거리 무기의 피해 유형을 대신 쓴다. 예를 들어 주 무기 손에 [네어 미서](../../equipment/weapons/neer-misser.md)를 장착하면 보조 손 암습이 [역장](../../core-rules/damage-types/force.md) 피해를 준다.
  - 투척한 교묘함 무기로 발동한 암습에도 똑같이 적용된다.
- [핸드 크로스보우](../../equipment/other/hand-crossbows.md)로 쌍수 무기 사용 중일 때 이 행동은 보조 손 공격을 자동으로 발동하지 않는다.

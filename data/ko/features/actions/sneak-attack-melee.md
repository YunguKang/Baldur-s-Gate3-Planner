---
id: sneak-attack-melee
title_en: Sneak Attack (Melee)
title_ko: 암습 (근접)
translation: {status: draft, translator: fable, glossary: 0.5-draft}
section: features/actions
source_url: https://bg3.wiki/wiki/Sneak_Attack_(Melee)
source_revision: 426290
source_lastmod: '2026-11-28T13:21:31Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Weapon actions
- Actions
uids:
- Target_SneakAttack
- Interrupt_SneakAttack
- Interrupt_SneakAttack_Critical
properties:
  Cost: Action
  'Damage: 1~6': Normal weapon damage + 1d6 Weapon
  Details:
  - 'Range: Normal weapon range'
  - 'Recharge: Per turn'
---

# 암습 (근접) (Sneak Attack (Melee))

> "암습"은 이 문서로 넘어온다. 이 행동의 원거리 버전은 [암습 (원거리)](sneak-attack-ranged.md) 문서를 참고.

**암습 (근접)**은 [로그](../../classes/rogue.md)의 무기 행동이자 반응이다. 이 능력으로 로그는 적의 방심을 틈타 근접 무기로 급소에 추가 피해를 줄 수 있다.

무기에는 [교묘함](../../equipment/weapon-properties/finesse.md) 속성이 있어야 하지만, 근력이 민첩보다 높으면 근력을 쓸 수 있다.

## 설명

[이점](../../core-rules/advantage.md)을 가진 상대에게 1d6의 추가 피해를 줍니다.

대상의 1.5 m (5 ft) 안에 아군이 있고 자신에게 [불리점](../../core-rules/advantage.md)이 없을 때도 사용할 수 있습니다.

## 속성

- **비용**: [행동](../../core-rules/resources.md)
- **피해: 1~6**: 일반 무기 피해+ 1d6 [무기](../../equipment/weapons/weapons.md)
- **세부 정보**
  - 사거리: 일반 무기 사거리
  - 재충전: 턴마다

## 상위 레벨에서

1레벨 이후 [로그](../../classes/rogue.md) 레벨이 2 오를 때마다 암습이 1d6의 [무기](../../equipment/weapons/weapons.md) 피해를 추가로 주며, 11레벨에 6d6까지 오른다:

- 3레벨에 2d6 [무기](../../equipment/weapons/weapons.md)
- 5레벨에 3d6 [무기](../../equipment/weapons/weapons.md)
- 7레벨에 4d6 [무기](../../equipment/weapons/weapons.md)
- 9레벨에 5d6 [무기](../../equipment/weapons/weapons.md)
- 11레벨에 6d6 [무기](../../equipment/weapons/weapons.md)

## 기술 정보

UID

`Target_SneakAttack`

주문 플래그

[IsHarmful](../../spells/technical/isharmful-spell-flag.md), [IsMelee](../../spells/technical/ismelee-spell-flag.md)

## 반응: 암습 (반응)

[암습](sneak-attack-reaction.md)

[이점](../../core-rules/advantage.md)을 가진 상대에게 추가 피해를 줍니다.

[불리점](../../core-rules/advantage.md)을 가지고 공격하는 것이 아니라면, 인접한 아군에게 [위협받음](https://bg3.wiki/wiki/Threatened_(Condition)) 상태인 대상에게도 암습을 할 수 있습니다.

- 재충전: 턴마다
- UID `Interrupt_SneakAttack`

## 반응: 암습 (치명타)

[암습 (치명타)](sneak-attack-critical-hit.md)

[이점](../../core-rules/advantage.md)을 가진 상대에게 추가 피해를 줍니다.

[불리점](../../core-rules/advantage.md)을 가지고 공격하는 것이 아니라면, 인접한 아군에게 [위협받음](https://bg3.wiki/wiki/Threatened_(Condition)) 상태인 대상에게도 암습을 할 수 있습니다.

- 재충전: 턴마다
- UID `Interrupt_SneakAttack_Critical`

## 습득 방법

클래스:

- 클래스 레벨 1: [로그](../../classes/rogue.md)

## 비고

- 암습은 이 행동으로 직접 사용할 수도 있고, 다른 교묘함 무기 공격을 명중시킨 뒤 타격 후 반응으로 발동할 수도 있다. 이 반응은 [반응 탭](../../core-rules/actions.md)에서 설정하지만 [반응](../../core-rules/resources.md) 자원을 소모하지 않는다.
- 암습은 라운드당 한 번 쓸 수 있고 로그의 턴이 끝나면 다시 쓸 수 있게 된다. 따라서 로그의 턴에 쓸 수 있고, 그렇게 발동한 경우 같은 라운드의 적 턴에도 (예: [기회 공격](../passive/opportunity-attack.md)으로) 쓸 수 있다. 다만 같은 라운드에 적에 의해 발동되면 로그의 다음 턴에는 쓸 수 없다.
- 암습이 [반응](../../core-rules/resources.md) 시스템을 통해 발동 공격에 적용되면 [피해 라이더 원천](https://bg3.wiki/wiki/Damage_rider_source)으로 취급된다 (전술가 이하 난이도에서만).
- 암습에는 [교묘함](../../equipment/weapon-properties/finesse.md) 무기가 필요하므로 주 무기 손 비무장 공격에는 쓸 수 없지만, 교묘함 무기를 던질 때는 쓸 수 있다.
- 주 무기 손에 교묘함 무기를 든 채 [연타](flurry-of-blows.md)를 쓰면 암습 반응이 발동하며, 그 무기의 피해 유형을 쓴다.
- [회오리 공격](whirlwind-attack.md)처럼 여러 적을 맞히는 무기 공격을 쓰면, 그 공격에서 발동할 수 있는 암습 반응은 보통 처음 맞은 대상에게만 적용된다. 다만 전투 밖 실시간 상태에서 특정 조건으로 쓰면 효과 범위 안의 여러 대상에게 적용될 수 있다.
- 쌍수 무기 사용 시 보조 무기 손 암습은 주 무기 손 무기의 피해 유형을 쓴다. 예를 들어 주 무기 손에 [연습용 검](../../equipment/weapons/practice-sword.md)을 들고 있으면, 보조 무기 손 무기 자체가 관통 무기라도 보조 무기 손 암습은 타격 피해를 준다. 주 무기 손 무기가 마법 무기인지도 여기에 포함된다. 예를 들어 연습용 검은 알맞은 도포제를 바르지 않으면 비마법 피해를 준다.

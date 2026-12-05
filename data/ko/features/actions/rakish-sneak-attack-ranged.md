---
id: rakish-sneak-attack-ranged
title_en: Rakish Sneak Attack (Ranged)
title_ko: 난봉꾼의 암습 (원거리)
translation: {status: draft, translator: fable, glossary: 0.5-draft}
section: features/actions
source_url: https://bg3.wiki/wiki/Rakish_Sneak_Attack_(Ranged)
source_revision: 426311
source_lastmod: '2026-11-28T13:28:47Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Weapon actions
- Ranged weapon attacks
- Actions
- Bugs
- Patch 8 content
uids:
- Projectile_SneakAttack_Rakish
- Interrupt_SneakAttack_Rakish
- Interrupt_SneakAttack_Rakish_Critical
properties:
  Cost: Action
  'Damage: 2~12': Normal weapon damage + 2d6 Weapon
  Details:
  - Ranged Weapon Attack Roll
  - 'Range: 18 m (60 ft)'
  - 'Recharge: Per turn'
---

# 난봉꾼의 암습 (원거리) (Rakish Sneak Attack (Ranged))

> 이 문서는 이 공격의 원거리 버전을 다룬다. 근접 버전은 [난봉꾼의 암습 (근접)](rakish-sneak-attack-melee.md) 문서를 참고.

**난봉꾼의 암습 (원거리)**는 [칼잡이](../../classes/subclasses/swashbuckler.md) 로그의 무기 행동이다. 이 능력으로 로그는 적의 주의가 흐트러진 틈을 타 원거리 무기로 급소에 추가 피해를 줄 수 있다.

## 설명

내가 [이점](../../core-rules/advantage.md)을 가진 적에게 추가 피해를 준다. 대상으로부터 2 m (7 ft) 이내에 다른 전투 참가자가 없거나 그 범위 안에 아군이 있으면 이점 없이도 이 공격을 사용할 수 있다.

[불리점](../../core-rules/advantage.md)이 있으면 이 공격을 사용할 수 없다.

## 속성

- **비용**: [행동](../../core-rules/resources.md)
- **피해: 2~12**: 일반 무기 피해+ 2d6 [무기](../../equipment/weapons/weapons.md)
- **세부 정보**
  - 원거리 무기 [명중 굴림](../../core-rules/attacks.md)
  - 사거리: 18 m (60 ft)
  - 재충전: 턴마다

## 상위 레벨에서

[칼잡이](../../classes/subclasses/swashbuckler.md) 레벨이 3을 넘어 2 오를 때마다 난봉꾼의 암습은 1d6 [무기](../../equipment/weapons/weapons.md) 피해를 추가로 주며, 11레벨에 최대 6d6이 된다:

- 5레벨에 3d6 [무기](../../equipment/weapons/weapons.md)
- 7레벨에 4d6 [무기](../../equipment/weapons/weapons.md)
- 9레벨에 5d6 [무기](../../equipment/weapons/weapons.md)
- 11레벨에 6d6 [무기](../../equipment/weapons/weapons.md)

## 기술 정보

UID

`Projectile_SneakAttack_Rakish`

주문 플래그

CannotTargetItems, CannotTargetTerrain, [HasHighGroundRangeExtension](../../spells/technical/hashighgroundrangeextension-spell-flag.md), [IsHarmful](../../spells/technical/isharmful-spell-flag.md), [RangeIgnoreVerticalThreshold](../../spells/technical/rangeignoreverticalthreshold-spell-flag.md)

## 반응: 난봉꾼의 암습 (반응)

[난봉꾼의 암습](rakish-sneak-attack-reaction.md)

내가 [이점](../../core-rules/advantage.md)을 가진 적에게 추가 피해를 준다. 대상으로부터 2 m (7 ft) 이내에 다른 전투 참가자가 없거나, 5 m (17 ft) 이내에 다른 전투 참가자가 없고 그 범위 안에 아군이 있으면 이점 없이도 이 공격을 사용할 수 있다.

[불리점](../../core-rules/advantage.md)이 있으면 이 공격을 사용할 수 없다.

- 재충전: 턴마다
- UID `Interrupt_SneakAttack_Rakish`

## 반응: 난봉꾼의 암습 (치명타)

[난봉꾼의 암습 (치명타)](rakish-sneak-attack-critical-hit.md)

내가 [이점](../../core-rules/advantage.md)을 가진 적에게 추가 피해를 준다. 대상으로부터 2 m (7 ft) 이내에 다른 전투 참가자가 없거나, 5 m (17 ft) 이내에 다른 전투 참가자가 없고 그 범위 안에 아군이 있으면 이점 없이도 이 공격을 사용할 수 있다.

[불리점](../../core-rules/advantage.md)이 있으면 이 공격을 사용할 수 없다.

- 재충전: 턴마다
- UID `Interrupt_SneakAttack_Rakish_Critical`

## 습득 방법

클래스:

- 클래스 레벨 3: [칼잡이](../../classes/subclasses/swashbuckler.md)

## 비고

*(일반 버전인 [암습 (원거리)](sneak-attack-ranged.md)의 비고를 참고)*

## 버그

- 툴팁에는 2 m (7 ft)라고 나와 있지만 실제 거리는 1.5 m (5 ft)이다.
- 적 전투 참가자 근처에 다른 적이 몇 명 더 있든, 그 적들이 공격자로부터 1.5 m (5 ft) 이내에 있지만 않으면 그 적에게 사용할 수 있다.
  - 공격자의 아군이 공격자로부터 1.5 m (5 ft) 이내에 있지만 대상으로부터 1.5 m (5 ft) 이내에 있지 않으면 이 공격을 사용할 수 없다.
  - 이점이 있는 공격에 대한 `TargetConditions`가 근접 무기 공격을 잘못 참조하고 있어, 위 조건이 함께 충족되지 않으면 이점이 있어도 이 공격을 사용할 수 없다.
- 전투 밖 실시간 상태에서는 난봉꾼의 암습이 한 번의 공격에 두 번 적용될 수 있다. 암습을 '묻기'로 설정한 채 난봉꾼 행동을 직접 사용하면 된다.

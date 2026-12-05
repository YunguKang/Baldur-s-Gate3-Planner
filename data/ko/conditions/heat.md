---
id: heat
title_en: Heat
title_ko: 열기
translation: {status: draft, translator: fable, glossary: 0.5-draft}
section: conditions
source_url: https://bg3.wiki/wiki/Heat
source_revision: 443664
source_lastmod: '2026-11-28T13:54:21Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Has stack ID
- No status groups (temp)
- No stack priority (temp)
- Has tick type
- Has stack type
- Has status properties
- Bugs
- Conditions
uids:
- MAG_FIRE_HEAT
- MAG_FIRE_HEAT
---

# 열기 (Heat)

> 이 문서는 상태를 다룬다. 이 상태를 부여하거나 이 상태와 상호작용하는 아이템은 [열기 세트](../equipment/sets/heat-set.md) 참조.

**열기**

- 복수심에 찬 불길에 휩싸였다. 턴마다 1d4 [화염](../core-rules/damage-types/fire.md) 피해를 받지만 [열기 수렴](../features/passive/heat-convergence.md)을 사용할 수 있다.
- **열기 수렴**은 **열기**의 남은 턴을 모두 소모해 다음 화염 주문이나 공격에 추가 [화염](../core-rules/damage-types/fire.md) 피해를 준다.
- **열기**의 최대 지속 시간: 7턴.

## 기술 정보

UID

`MAG_FIRE_HEAT`

[중첩 ID](../core-rules/conditions.md): `MAG_FIRE_HEAT`

[지속 시간 감소](../core-rules/conditions.md): 턴 시작 시

[이미 적용된 경우](../core-rules/conditions.md): 지속 시간에 더함

[추가 속성](../core-rules/conditions.md): [Burning](technical/status-properties-burning.md), [DisableOverhead](technical/status-properties-disableoverhead.md)

## 지속 효과: 열기 수렴

[열기 수렴](../features/passive/heat-convergence.md)

[열기](heat.md)를 소모해 강력한 공격의 동력으로 삼는다.

다음에 화염 피해를 줄 때, 남은 [열기](heat.md) 턴마다 1 [화염](../core-rules/damage-types/fire.md) 피해를 추가로 준다.

- 켜고 끌 수 있음

## 버그

- 열기 상태의 출처에 따라, 일부 피해 라이더는 캐릭터가 턴마다 받는 피해를 증가시킨다. 다음이 포함된다:
  - [번개 충전](lightning-charges.md)
  - [냉담한 빛의 반지](../equipment/rings/callous-glow-ring.md)의 [광휘](../core-rules/damage-types/radiant.md) 피해
  - [초능력 과부하](../features/illithid-powers/psionic-overload.md)

## 열기의 출처

- [케레스카의 불꽃에 사로잡힘](gripped-by-kereskas-flame.md)
- [열발전 도끼](../equipment/weapons/thermodynamo-axe.md)
- [비전의 재](../features/passive/arcane-ashes.md)
- [잿불](../features/passive/cinders.md)
- [열렬한 불꽃](../features/passive/fervent-flames.md)
- [열발전](../features/passive/thermodynamo.md)
- [분신](../features/actions/self-immolation.md)

---
id: shell-of-resistance-condition
title_en: Shell of Resistance (condition)
title_ko: 저항의 껍질 (상태)
translation: {status: draft, translator: fable, glossary: 0.5-draft}
section: conditions
source_url: https://bg3.wiki/wiki/Shell_of_Resistance_(condition)
source_revision: 436908
source_lastmod: '2026-11-28T13:56:25Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Has stack ID
- No status groups
- No tick type
- Has stack type
- Has stack priority
- No status properties
- Bugs
- Conditions with shared stack IDs
- Conditions
uids:
- WYR_GORTASH_SHIELD_BUFF
- WYR_GORTASH_SHIELD
---

# 저항의 껍질 (상태) (Shell of Resistance (condition))

**저항의 껍질**

- 고타쉬는 한 턴 동안 [천둥](../core-rules/damage-types/thunder.md) 피해에 [면역](../core-rules/resistances.md), 물리 및 원소 피해에 [저항](../core-rules/resistances.md)을 얻고,*[참고: 버그]* [추가 행동](../core-rules/resources.md) 하나와 [이동 속도](../core-rules/resources.md) 3 m (10 ft)를 추가로 얻는다.

## 기술 정보

UID

`WYR_GORTASH_SHIELD_BUFF`

[중첩 ID](../core-rules/conditions.md): `WYR_GORTASH_SHIELD`

[지속 시간 감소](../core-rules/conditions.md): 턴 시작 시

[이미 적용된 경우](../core-rules/conditions.md): 현재 효과를 대체

[중첩 우선순위](../core-rules/conditions.md): 2

## 비고

- 고타쉬가 받는 효과:
  - [화염](../core-rules/damage-types/fire.md) 및 [천둥](../core-rules/damage-types/thunder.md) 피해에 면역.
  - [타격](../core-rules/damage-types/bludgeoning.md), [관통](../core-rules/damage-types/piercing.md), [참격](../core-rules/damage-types/slashing.md), [냉기](../core-rules/damage-types/cold.md), [번개](../core-rules/damage-types/lightning.md), [독](../core-rules/damage-types/poison.md), [사령](../core-rules/damage-types/necrotic.md), [광휘](../core-rules/damage-types/radiant.md) 피해에 저항.
- 흔히 "원소 피해"로 불리지만, 고타쉬는 [산성](../core-rules/damage-types/acid.md) 피해에 대한 저항은 받지 않는다.

## 버그

- 툴팁에는 언급이 없지만 고타쉬는 [화염](../core-rules/damage-types/fire.md) 피해에도 면역이 된다. 이는 `WYR_GORTASH_SHIELD_BUFF_TACTICIAN`과 관련이 있을 수 있다. 이 상태는 게임 파일에 존재하지만 적용되는 일이 없고 정의가 불완전한 것으로 보인다. 아마도 전술가 및 명예 [난이도](../core-rules/difficulty.md)에서만 고타쉬에게 천둥과 화염 면역을 부여하려던 것으로 추정되나, 실제로는 모든 난이도에 적용되는 일반 버전이 두 면역을 모두 부여한다.

## 저항의 껍질의 출처

- [저항의 껍질](../features/actions/shell-of-resistance.md)

## 중첩 ID가 같은 상태

다음 상태는 [중첩 ID](../core-rules/conditions.md) `WYR_GORTASH_SHIELD`를 공유하며, 이 중 하나만 동시에 적용될 수 있다:

| 상태 | 효과 |
|---|---|
| [오작동하는 저항의 껍질](malfunctioning-shell-of-resistance-condition.md) | • [마이크로모드론 역장 장막](../world/micromodron-force-curtain.md)이 오작동해, 이 캐릭터는 한 턴 동안 원소 피해에 [취약](../core-rules/resistances.md)해진다. |
| 저항의 껍질 | • 고타쉬는 한 턴 동안 [천둥](../core-rules/damage-types/thunder.md) 피해에 [면역](../core-rules/resistances.md), 물리 및 원소 피해에 [저항](../core-rules/resistances.md)을 얻고,*[참고: 버그]* [추가 행동](../core-rules/resources.md) 하나와 [이동 속도](../core-rules/resources.md) 3 m (10 ft)를 추가로 얻는다. |

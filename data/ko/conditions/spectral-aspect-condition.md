---
id: spectral-aspect-condition
title_en: Spectral Aspect (condition)
title_ko: 유령의 형상 (상태)
translation: {status: draft, translator: fable, glossary: 0.5-draft}
section: conditions
source_url: https://bg3.wiki/wiki/Spectral_Aspect_(condition)
source_revision: 447885
source_lastmod: '2026-11-28T13:55:55Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Has stack ID
- No stack type (temp)
- No stack priority (temp)
- No status properties (temp)
- Honour mode
- Has status groups
- Has tick type
- Bugs
- Conditions
uids:
- SHA_NECROMANCER_SPECTRALFORM
- SHA_NECROMANCER_SPECTRALFORM
---

# 유령의 형상 (상태) (Spectral Aspect (condition))

이 문서는 [명예 모드](../core-rules/difficulty.md) 전용 콘텐츠를 다룬다.

**유령의 형상**

- 이 크리처는 [산성](../core-rules/damage-types/acid.md), [화염](../core-rules/damage-types/fire.md), [번개](../core-rules/damage-types/lightning.md), [천둥](../core-rules/damage-types/thunder.md) 피해에 [저항](../core-rules/resistances.md)을 가지며, [냉기](../core-rules/damage-types/cold.md)와 [사령](../core-rules/damage-types/necrotic.md) 피해에 [면역](../core-rules/resistances.md)이다.
- 이 크리처를 타격한 크리처는 2턴 동안 [뼈 냉기에 걸림](bone-chilled.md) 상태가 된다.
- [공포](frightened.md), [마비](paralysed.md), [석화](petrified.md), [포박](restrained.md), [넘어짐](prone.md) 상태가 되지 않는다.
- 이 유령 같은 형상인 동안에는 [비행](../features/actions/fly-class-action.md)도 할 수 있다.

## 기술 정보

UID

`SHA_NECROMANCER_SPECTRALFORM`

[중첩 ID](../core-rules/conditions.md): `SHA_NECROMANCER_SPECTRALFORM`

[상태 그룹](../core-rules/status-groups.md): [SG_Ignore_AOO](technical/sg-ignore-aoo.md)

[지속 시간 감소](../core-rules/conditions.md): 턴 종료 시

## 버그

- 이 상태에는 `SG_Ignore_AOO` [상태 그룹](https://bg3.wiki/wiki/Status_group) 플래그가 붙어 있어, 발타자르가 [기회 공격](../features/passive/opportunity-attack.md)을 유발하지 않는다. 이 기능은 상태 설명에 적혀 있지 않다.

## 유령의 형상의 출처

- [유령의 형상](../features/actions/spectral-aspect.md)

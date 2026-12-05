---
id: holy-fire-condition
title_en: Holy Fire (condition)
title_ko: '성스러운 불 (상태)'
translation: {status: draft, translator: fable, glossary: 0.5-draft}
section: conditions
source_url: https://bg3.wiki/wiki/Holy_Fire_(condition)
source_revision: 446486
source_lastmod: '2026-11-28T13:55:37Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Has stack ID
- Has status groups
- Has tick type
- No stack type
- No stack priority
- Has status properties
- Conditions with shared stack IDs
- Conditions
uids:
- BURNING_HOLY
- BURNING
---

# 성스러운 불 (상태) (Holy Fire (condition))

**성스러운 불**

- 턴마다 1~4 [광휘](../core-rules/damage-types/radiant.md) 피해를 받는다.

## 기술 정보

UID

`BURNING_HOLY`

[중첩 ID](../core-rules/conditions.md): `BURNING`

[상태 그룹](../core-rules/status-groups.md): [SG_Surface](technical/sg-surface.md), [SG_Light](technical/sg-light.md)

[지속 시간 감소](../core-rules/conditions.md): 턴 시작 시

[추가 속성](../core-rules/conditions.md): [Burning](technical/status-properties-burning.md), [DisableOverhead](technical/status-properties-disableoverhead.md), [IgnoreResting](technical/status-properties-ignoreresting.md), [InitiateCombat](technical/status-properties-initiatecombat.md)

## 성스러운 불의 출처

- [성스러운 불](../core-rules/surfaces/holy-fire.md)
- [달의 강타](../spells/level-1/lunar-smite.md)

## 중첩 ID가 같은 상태

다음 상태는 [중첩 ID](../core-rules/conditions.md) `BURNING`를 공유하며, 이 중 하나만 동시에 적용될 수 있다:

| 상태 | 효과 |
|---|---|
| [연소](burning.md) | • 턴마다 1d4 [화염](../core-rules/damage-types/fire.md) 피해를 받는다. |
| [연소](burning-orthonic.md) | • 턴마다 1d4 [화염](../core-rules/damage-types/fire.md) 피해를 받는다. |
| [맹렬한 연소](burning-fiercely.md) | • 턴마다 1d10 [화염](../core-rules/damage-types/fire.md) 피해를 받는다. |
| 성스러운 불 | • 턴마다 1~4 [광휘](../core-rules/damage-types/radiant.md) 피해를 받는다. |
| [녹아내림](melting.md) | • 턴마다 10d6 [화염](../core-rules/damage-types/fire.md) 피해를 받는다. |
| [들끓는 지옥불](roiling-hellfire.md) | • 아베르누스 심장부의 불길이 이 개체를 휩싸 턴마다 6d6 [화염](../core-rules/damage-types/fire.md) 피해를 준다. |
| [작열 오라](scorching-aura.md) | • 이 개체의 공격은 개체가 [젖음](wet.md) 상태가 되지 않는 한 1d6 [화염](../core-rules/damage-types/fire.md) 피해를 추가로 준다. |

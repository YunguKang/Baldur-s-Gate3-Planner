---
id: hypnotic-gaze-condition
title_en: Hypnotic Gaze (condition)
title_ko: 최면 응시 (상태)
translation: {status: draft, translator: fable, glossary: 0.5-draft}
section: conditions
source_url: https://bg3.wiki/wiki/Hypnotic_Gaze_(condition)
source_revision: 446878
source_lastmod: '2026-11-28T13:55:08Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Has stack ID
- No stack type (temp)
- No stack priority (temp)
- Has status groups
- Has tick type
- Has status properties
- Conditions
uids:
- HYPNOTIC_GAZE
- HYPNOTIC_GAZE
---

# 최면 응시 (상태) (Hypnotic Gaze (condition))

**최면 응시**

- 이동할 수 없고 행동, 추가 행동, 반응을 할 수 없다.
- 주문시전자는 대화 중 [능력 판정](../core-rules/abilities.md)에 [이점](../core-rules/advantage.md)을 얻는다.
- 피해를 받으면 제거된다.
- [최면 응시 유지](../features/actions/maintain-hypnotic-gaze.md)로 지속 시간을 연장할 수 있다

[매혹](technical/charmed-status-group.md), [행동 불능](technical/incapacitated-status-group.md)

## 기술 정보

UID

`HYPNOTIC_GAZE`

[중첩 ID](../core-rules/conditions.md): `HYPNOTIC_GAZE`

[상태 그룹](../core-rules/status-groups.md): [SG_Charmed](https://bg3.wiki/wiki/SG_Charmed), [SG_Condition](technical/sg-condition.md), [SG_Incapacitated](technical/incapacitated-status-group.md)

[지속 시간 감소](../core-rules/conditions.md): 턴 종료 시

[추가 속성](../core-rules/conditions.md): [TickingWithSource](technical/status-properties-tickingwithsource.md)

## 부여:

- **[최면 응시 유지](../features/actions/maintain-hypnotic-gaze.md) (행동)**: [최면 응시](../features/actions/hypnotic-gaze.md)를 유지해 지속 시간을 연장한다.

## 최면 응시의 출처

- [최면 응시](../features/actions/hypnotic-gaze.md)
- [최면 응시 유지](../features/actions/maintain-hypnotic-gaze.md)

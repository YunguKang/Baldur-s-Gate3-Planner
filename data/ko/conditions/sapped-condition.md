---
id: sapped-condition
title_en: Sapped (condition)
title_ko: 기력 소진 (상태)
translation: {status: draft, translator: fable, glossary: 0.5-draft}
section: conditions
source_url: https://bg3.wiki/wiki/Sapped_(condition)
source_revision: 436810
source_lastmod: '2026-11-28T13:54:54Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Has stack ID
- No stack type (temp)
- Has status groups
- Has tick type
- Has stack priority
- Has status properties
- Conditions with shared stack IDs
- Conditions
uids:
- TUT_SAPPED
- KNOCKED_OUT_SURRENDER
---

# 기력 소진 (상태) (Sapped (condition))

**기력 소진**

대상이 사이오닉으로 기력을 빼앗겼다.

[행동 불능](technical/incapacitated-status-group.md), [의식 불명](technical/unconscious-status-group.md)

## 기술 정보

UID

`TUT_SAPPED`

[중첩 ID](../core-rules/conditions.md): `KNOCKED_OUT_SURRENDER`

[상태 그룹](../core-rules/status-groups.md): [SG_Incapacitated](technical/incapacitated-status-group.md), [SG_Condition](technical/sg-condition.md), [SG_Unconscious](technical/unconscious-status-group.md)

[지속 시간 감소](../core-rules/conditions.md): N/A

[중첩 우선순위](../core-rules/conditions.md): 1

[추가 속성](../core-rules/conditions.md): [AllowLeaveCombat](technical/status-properties-allowleavecombat.md), [ForceNeutralInteractions](technical/status-properties-forceneutralinteractions.md), [GiveExp](technical/status-properties-giveexp.md), [InitiateCombat](technical/status-properties-initiatecombat.md)

## 기력 소진을 가진 크리처

- [희생된 광신도 (하이 엘프)](../creatures/sacrificed-cultist-high-elf.md)
- [희생된 광신도 (인간)](../creatures/sacrificed-cultist-human.md)

## 중첩 ID가 같은 상태

다음 상태는 [중첩 ID](../core-rules/conditions.md) `KNOCKED_OUT_SURRENDER`를 공유하며, 이 중 하나만 동시에 적용될 수 있다:

| 상태 | 효과 |
|---|---|
| [꿰뚫림](impaled.md) | • 구울의 가시 때문에 이 크리처는 이동할 수 없다. |
| 기력 소진 | 대상이 사이오닉으로 기력을 빼앗겼다. |

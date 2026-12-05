---
id: knocked-out-temporary
title_en: Knocked Out (Temporary)
title_ko: 의식 불명 (임시)
translation: {status: draft, translator: fable, glossary: 0.5-draft}
section: conditions
source_url: https://bg3.wiki/wiki/Knocked_Out_(Temporary)
source_revision: 446941
source_lastmod: '2026-11-28T13:54:27Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Has stack ID
- No status groups (temp)
- No tick type (temp)
- No stack type (temp)
- No status properties (temp)
- Conditions without sources
- Has stack priority
- Conditions with shared stack IDs
- Conditions
uids:
- KNOCKED_OUT_TEMPORARILY
- KNOCKED_OUT_PLAYERINFO
---

# 의식 불명 (임시) (Knocked Out (Temporary))

> [의식 불명](knocked-out.md)과 혼동하지 말 것

**의식 불명**

- 이전에 [일시적 적대](temporarily-hostile.md) 상태였던 영향을 받은 개체는 [이동](../core-rules/resources.md)할 수 없고 [행동](../core-rules/resources.md), [추가 행동](../core-rules/resources.md), [반응](../core-rules/resources.md)을 할 수 없다.
- 영향을 받은 개체는 [긴 휴식](../core-rules/resting.md) 후에 의식을 되찾는다.

## 기술 정보

UID

`KNOCKED_OUT_TEMPORARILY`

[중첩 ID](../core-rules/conditions.md): `KNOCKED_OUT_PLAYERINFO`

[중첩 우선순위](../core-rules/conditions.md): 1

## 중첩 ID가 같은 상태

[중첩 ID](../core-rules/conditions.md)가 `KNOCKED_OUT_PLAYERINFO`인 상태는 이 중 하나만 동시에 적용될 수 있다:

| 상태 | 효과 |
|---|---|
| [의식 불명](knocked-out.md) | • 이전에 영구적으로 [적대적](../core-rules/hostile.md)이었던 영향을 받은 개체는 [이동](../core-rules/resources.md)할 수 없고 [행동](../core-rules/resources.md), [추가 행동](../core-rules/resources.md), [반응](../core-rules/resources.md)을 할 수 없다. |
| 의식 불명 | • 이전에 [일시적 적대](temporarily-hostile.md) 상태였던 영향을 받은 개체는 [이동](../core-rules/resources.md)할 수 없고 [행동](../core-rules/resources.md), [추가 행동](../core-rules/resources.md), [반응](../core-rules/resources.md)을 할 수 없다.<br>• 영향을 받은 개체는 [긴 휴식](../core-rules/resting.md) 후에 의식을 되찾는다. |

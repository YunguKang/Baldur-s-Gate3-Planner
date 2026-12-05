---
id: detect-thoughts-condition
title_en: Detect Thoughts (condition)
title_ko: 생각 탐지 (상태)
translation: {status: draft, translator: fable, glossary: 0.5-draft}
section: conditions
source_url: https://bg3.wiki/wiki/Detect_Thoughts_(condition)
source_revision: 435079
source_lastmod: '2026-11-28T13:54:08Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Conditions without UIDs
- Has stack ID
- No tick type (temp)
- No stack type (temp)
- No stack priority (temp)
- No status properties (temp)
- Has status groups
- Conditions with shared stack IDs
- Conditions
uids:
- DETECT_THOUGHTS
---

# 생각 탐지 (상태) (Detect Thoughts (condition))

**생각 탐지**

- 영향을 받은 크리처는 특정 크리처와 대화하는 동안 그 생각을 읽을 수 있다.

## 기술 정보

[중첩 ID](../core-rules/conditions.md): `DETECT_THOUGHTS`

[상태 그룹](../core-rules/status-groups.md): [SG_DetectThoughts](technical/sg-detectthoughts.md), [SG_RemoveOnRespec](technical/sg-removeonrespec.md)

## 생각 탐지의 출처

- [독심술 물약](../items/consumables/potion-of-mind-reading.md)
- [생각 탐지 두루마리](../items/consumables/scroll-of-detect-thoughts.md)
- [생각 탐지](../spells/level-2/detect-thoughts.md)
- [생각 읽기](../features/actions/read-thoughts.md)

## 중첩 ID가 같은 상태

다음 상태는 [중첩 ID](../core-rules/conditions.md) `DETECT_THOUGHTS`를 공유하며, 이 중 하나만 동시에 적용될 수 있다:

| 상태 | 효과 |
|---|---|
| 생각 탐지 | • 영향을 받은 크리처는 특정 크리처와 대화하는 동안 그 생각을 읽을 수 있다. |
| [후츠의 밀주: 재능](hoots-hooch-gifted.md) | • 마음을 읽을 수 있지만 [정신](../core-rules/damage-types/psychic.md) 피해에 [취약](../core-rules/resistances.md)해진다. |

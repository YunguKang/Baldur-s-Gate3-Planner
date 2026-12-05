---
id: lightly-obscured
title_en: Lightly Obscured
title_ko: 약간 가려짐
translation: {status: draft, translator: fable, glossary: 0.5-draft}
section: conditions
source_url: https://bg3.wiki/wiki/Lightly_Obscured
source_revision: 443916
source_lastmod: '2026-11-28T13:54:27Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Has stack ID
- No status groups (temp)
- No tick type (temp)
- No stack type (temp)
- No stack priority (temp)
- Conditions without sources
- Has status properties
- Conditions with shared stack IDs
- Conditions
uids:
- SNEAKING_LIGHTLY_OBSCURED
- OBSCURED
---

# 약간 가려짐 (Lightly Obscured)

> 이 문서는 상태를 다룬다. 게임 메커니즘 전체에 대한 설명은 [가려짐](../core-rules/obscurity.md) 문서를, 이와 상호작용하는 아이템은 [가려짐 세트](../equipment/sets/obscured-set.md) 문서를 참고.

**약간 가려짐**

- 약간 [가려짐](../core-rules/obscurity.md) 구역에 숨어 있다. 발각되면 [은신](../core-rules/skills/stealth.md) 판정을 해야 한다.

## 기술 정보

UID

`SNEAKING_LIGHTLY_OBSCURED`

[중첩 ID](../core-rules/conditions.md): `OBSCURED`

[추가 속성](../core-rules/conditions.md): [DisableCombatlog](technical/status-properties-disablecombatlog.md), [DisableOverhead](technical/status-properties-disableoverhead.md)

## 중첩 ID가 같은 상태

다음 상태는 [중첩 ID](../core-rules/conditions.md) `OBSCURED`를 공유하며, 이 중 하나만 동시에 적용될 수 있다:

| 상태 | 효과 |
|---|---|
| [가려지지 않은 구역](clear-area.md) | • [가려지지 않은](../core-rules/obscurity.md) 구역에 숨어 있다. 눈에 띄면 바로 발각된다. |
| [심하게 가려짐](heavily-obscured.md) | • 심하게 [가려짐](../core-rules/obscurity.md) 구역에 숨어 있다. 다른 크리처에게 너무 가까이 가지 않는 한 발각되지 않는다. |
| 약간 가려짐 | • 약간 [가려짐](../core-rules/obscurity.md) 구역에 숨어 있다. 발각되면 [은신](../core-rules/skills/stealth.md) 판정을 해야 한다. |
| [은신 중](sneaking.md) | • 가려지지 않은 구역에 숨어 있다. 눈에 띄면 바로 발각된다. |

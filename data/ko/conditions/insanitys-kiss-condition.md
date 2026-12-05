---
id: insanitys-kiss-condition
title_en: Insanity's Kiss (condition)
title_ko: 실성의 입맞춤 (상태)
translation: {status: draft, translator: fable, glossary: 0.5-draft}
section: conditions
source_url: https://bg3.wiki/wiki/Insanity's_Kiss_(condition)
source_revision: 446914
source_lastmod: '2026-11-28T13:55:31Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Has stack ID
- No tick type (temp)
- No stack type (temp)
- No stack priority (temp)
- Has status groups
- Has status properties
- Conditions with shared stack IDs
- Conditions
uids:
- HAG_INSANITYS_KISS
- MADNESS
---

# 실성의 입맞춤 (상태) (Insanity's Kiss (condition))

**실성의 입맞춤**

- 상태가 지속되는 동안 다른 모든 크리처에게 [적대적](../core-rules/hostile.md)이 된다.

[저주](technical/cursed-status-group.md)

## 기술 정보

UID

`HAG_INSANITYS_KISS`

[중첩 ID](../core-rules/conditions.md): `MADNESS`

[상태 그룹](../core-rules/status-groups.md): [SG_Mad](technical/sg-mad.md), [SG_Cursed](https://bg3.wiki/wiki/SG_Cursed)

[추가 속성](../core-rules/conditions.md): [LoseControl](technical/status-properties-losecontrol.md)

## 비고

- 영향을 받은 파티원은 게임의 AI가 전적으로 조종하며, 예상치 못한 방식으로 행동할 수 있다.

## 실성의 입맞춤의 출처

- [실성의 입맞춤](../items/consumables/insanitys-kiss.md)

## 중첩 ID가 같은 상태

[중첩 ID](../core-rules/conditions.md)가 `MADNESS`인 상태는 이 중 하나만 동시에 적용될 수 있다:

| 상태 | 효과 |
|---|---|
| [혼란](confused.md) | • 영향을 받은 개체는 모두에게 [적대적](../core-rules/hostile.md)이 되고, 정처 없이 돌아다니며, 멍한 상태로 가끔 턴을 건너뛴다 |
| 실성의 입맞춤 | • 상태가 지속되는 동안 다른 모든 크리처에게 [적대적](../core-rules/hostile.md)이 된다. |
| [광기](madness.md) | • 주변의 모두에게 [적대적](../core-rules/hostile.md)이 된다. |

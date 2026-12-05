---
id: malefic-possession
title_en: Malefic Possession
title_ko: 악의적 빙의
translation: {status: draft, translator: fable, glossary: 0.5-draft}
section: conditions
source_url: https://bg3.wiki/wiki/Malefic_Possession
source_revision: 447032
source_lastmod: '2026-11-28T13:55:06Z'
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
- LOW_GHOST_POSSESSED
- LOW_OSKARSBELOVED_AURA
---

# 악의적 빙의 (Malefic Possession)

**악의적 빙의**

- 영향받은 개체는 [빙의 중](../spells/level-5/possession.md)인 유령의 뜻대로 행동하며, 죽거나 [퇴치됨](turned.md) 상태가 될 때까지 턴마다 4d8 [사령](../core-rules/damage-types/necrotic.md) 피해를 받는다.

## 기술 정보

UID

`LOW_GHOST_POSSESSED`

[중첩 ID](../core-rules/conditions.md): `LOW_OSKARSBELOVED_AURA`

[상태 그룹](../core-rules/status-groups.md): [SG_Possessed](https://bg3.wiki/wiki/SG_Possessed)

[지속 시간 감소](../core-rules/conditions.md): 턴 시작 시

[중첩 우선순위](../core-rules/conditions.md): 8

[추가 속성](../core-rules/conditions.md): [ForceOverhead](technical/status-properties-forceoverhead.md), [LoseControl](technical/status-properties-losecontrol.md), [OverheadOnTurn](technical/status-properties-overheadonturn.md)

## 비고

- 영향받은 파티원은 게임의 AI가 완전히 조종하며, AI는 예상치 못한 방식으로 행동할 수 있다.

## 악의적 빙의의 출처

- [빙의](../spells/level-5/possession.md)

## 중첩 ID가 같은 상태

다음 상태는 [중첩 ID](../core-rules/conditions.md) `LOW_OSKARSBELOVED_AURA`를 공유하며, 이 중 하나만 동시에 적용될 수 있다:

| 상태 | 효과 |
|---|---|
| [고통에 시달림](harrowed.md) | • 영향받은 개체는 강력한 유령에게 정신적으로 억눌려 있다. 매력 및 지혜 [내성 굴림](../core-rules/saving-throws.md)에 [불리점](../core-rules/advantage.md)을 받는다. |
| 악의적 빙의 | • 영향받은 개체는 [빙의 중](../spells/level-5/possession.md)인 유령의 뜻대로 행동하며, 죽거나 [퇴치됨](turned.md) 상태가 될 때까지 턴마다 4d8 [사령](../core-rules/damage-types/necrotic.md) 피해를 받는다. |

---
id: psionic-visages
title_en: Psionic Visages
title_ko: 사이오닉 환영
translation: {status: draft, translator: fable, glossary: 0.5-draft}
section: conditions
source_url: https://bg3.wiki/wiki/Psionic_Visages
source_revision: 445063
source_lastmod: '2026-11-28T13:55:56Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Has stack ID
- Reactions defined in other pages
- Honour mode
- No status groups
- No tick type
- No stack type
- No stack priority
- Has status properties
- Conditions
uids:
- UND_NERE_PSYCHICMIRROR_1
- UND_NERE_PSYCHICMIRROR_1
- Interrupt_UND_Nere_PsychicMirror_Break_01
---

# 사이오닉 환영 (Psionic Visages)

이 문서는 [명예 모드](../core-rules/difficulty.md) 전용 콘텐츠를 다룬다.

**사이오닉 환영**

- 사이오닉 환영이 서 있는 동안 영향받은 개체는 [타격](../core-rules/damage-types/bludgeoning.md), [관통](../core-rules/damage-types/piercing.md), [참격](../core-rules/damage-types/slashing.md) 피해에 [면역](../core-rules/resistances.md)이다.
- 시전자가 공격받으면 환영 하나가 [분쇄](../features/actions/shatter-visage.md)되어 공격자를 직접 타격한다.

## 기술 정보

UID

`UND_NERE_PSYCHICMIRROR_1`

[중첩 ID](../core-rules/conditions.md): `UND_NERE_PSYCHICMIRROR_1`

[지속 시간 감소](../core-rules/conditions.md): 턴 시작 시

[추가 속성](../core-rules/conditions.md): [DisableCombatlog](technical/status-properties-disablecombatlog.md), [DisableOverhead](technical/status-properties-disableoverhead.md)

## 반응: 사이오닉 환영 분쇄

사이오닉 환영 분쇄

공격받으면 첫 번째 사이오닉 환영을 [기폭](../features/actions/shatter-visage.md)해 공격자의 정신을 부수고 3만큼 밀어낸다.

- UID `Interrupt_UND_Nere_PsychicMirror_Break_01`

## 비고

- 사이오닉 환영은 한 번에 최대 3개까지 활성화될 수 있다.

## 사이오닉 환영의 출처

- [사이오닉 환영](../features/actions/psionic-visage.md)

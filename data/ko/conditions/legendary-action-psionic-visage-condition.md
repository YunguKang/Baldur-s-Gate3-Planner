---
id: legendary-action-psionic-visage-condition
title_en: 'Legendary Action: Psionic Visage (condition)'
title_ko: '전설적 행동: 사이오닉 환영 (상태)'
translation: {status: draft, translator: fable, glossary: 0.5-draft}
section: conditions
source_url: https://bg3.wiki/wiki/Legendary_Action:_Psionic_Visage_(condition)
source_revision: 435988
source_lastmod: '2026-11-28T13:56:05Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Reactions defined in other pages
- Honour mode
- No stack ID
- No status groups
- Has tick type
- No stack type
- No stack priority
- No status properties
- Bugs
- Conditions
uids:
- LEGENDARYACTION_UND_NERE_PSYCHICMIRROR
- Interrupt_UND_Nere_PsychicMirror
---

# 전설적 행동: 사이오닉 환영 (상태) (Legendary Action: Psionic Visage (condition))

이 문서는 [명예 모드](../core-rules/difficulty.md) 전용 콘텐츠를 다룬다.

**전설적 행동: 사이오닉 환영**

- 네레는 공격받으면 즉시 자신에게 [사이오닉 환영](../features/actions/psionic-visage.md)을 시전할 수 있다.

## 기술 정보

UID

`LEGENDARYACTION_UND_NERE_PSYCHICMIRROR`

[지속 시간 감소](../core-rules/conditions.md): N/A

## 반응: 사이오닉 환영

사이오닉 환영

자신을 보호할 정신체 분신 3개를 소환한다. 분신이 하나라도 남아 있는 동안 타격, 관통, 참격 피해에 [면역](../core-rules/resistances.md)이 되지만, 정신 피해에는 [취약](../core-rules/resistances.md)해진다.

시전자가 공격에 맞으면 사이오닉 환영 하나가 [기폭](../features/actions/shatter-visage.md)한다.

- UID `Interrupt_UND_Nere_PsychicMirror`

## 비고

- 이 반응이 발동하면 [사이오닉 환영](../features/actions/psionic-visage.md)을 시전한다.

## 버그

- 이 반응에는 "공격"의 출처가 적인지 확인하는 코드가 없어, 네레가 자신에게 [질주](../features/actions/dash.md)를 사용할 때도 이 반응이 발동한다.

## 전설적 행동: 사이오닉 환영의 출처

- [전설적 행동: 사이오닉 환영](../features/passive/legendary-action-psionic-visage.md)

## 전설적 행동: 사이오닉 환영을 가진 크리처

- [네레](../creatures/nere.md)

## 간단 미리보기

네레는 공격에 맞으면 자신을 보호하기 위해 [사이오닉 환영](../features/actions/psionic-visage.md)을 시전할 수 있다.

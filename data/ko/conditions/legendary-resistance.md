---
id: legendary-resistance
title_en: Legendary Resistance
title_ko: 전설적 저항
translation: {status: draft, translator: fable, glossary: 0.5-draft}
section: conditions
source_url: https://bg3.wiki/wiki/Legendary_Resistance
source_revision: 443890
source_lastmod: '2026-11-28T13:55:06Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Reactions defined in other pages
- No stack ID
- No status groups
- Has tick type
- No stack type
- No stack priority
- No status properties
- Bugs
- Conditions
uids:
- LEGENDARY_RESISTANCE
- Interrupt_LegendaryResistance
---

# 전설적 저항 (Legendary Resistance)

**전설적 저항**

- 영향받은 개체는 다음 [내성 굴림](../core-rules/saving-throws.md)에 +10 보너스를 받는다. 3회 사용할 수 있다.

## 기술 정보

UID

`LEGENDARY_RESISTANCE`

[지속 시간 감소](../core-rules/conditions.md): N/A

## 반응: 전설적 저항

전설적 저항

[내성 굴림](../core-rules/saving-throws.md) 결과를 10 높인다.

- UID `Interrupt_LegendaryResistance`

## 비고

- 전설적 저항은 `SavingThrow()` 함수로 직접 굴리는 내성 굴림에만 발동하며, `ApplyStatus()` 함수의 일부로 굴리거나 `ConditionResult()` 함수 안에서 굴리는 경우에는 발동하지 않는다.

## 버그

- 전설적 저항은 `IsFlatValueInterruptInteresting()` 함수를 조건으로 사용하는데, 이 함수의 코드 결함 때문에 내성 굴림에서 1이나 20이 나오면 10 미만의 차이로 실패했더라도 발동하지 않는다.

## 전설적 저항 상태를 가진 크리처

- [발타자르](../creatures/balthazar.md)
- [카사도르 자르](../creatures/cazador-szarr.md)
- [엔버 고타쉬](../creatures/enver-gortash.md)
- [하라크](../creatures/harrak.md)
- [리르신도르](../creatures/lyrthindor.md)
- [폭정의 현신](../creatures/manifestation-of-tyranny.md)
- [신비술사 캐리온](../creatures/mystic-carrion.md)
- [프타리스](../creatures/ptaris.md)
- [사레복 안체프](../creatures/sarevok-anchev.md)
- [츠카안](../creatures/tskaan.md)
- [와르가즈](../creatures/wwargaz.md)

## 간단 미리보기

다음 3회의 [내성 굴림](../core-rules/saving-throws.md)에 +10

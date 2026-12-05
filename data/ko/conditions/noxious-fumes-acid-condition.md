---
id: noxious-fumes-acid-condition
title_en: Noxious Fumes (acid, condition)
title_ko: 유독 연기 (산성, 상태)
translation: {status: draft, translator: fable, glossary: 0.5-draft}
section: conditions
source_url: https://bg3.wiki/wiki/Noxious_Fumes_(acid,_condition)
source_revision: 447186
source_lastmod: '2026-11-28T13:54:21Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Has stack ID
- No status groups (temp)
- No stack type (temp)
- No stack priority (temp)
- Damage Rider As Source
- Has tick type
- Has status properties
- Bugs
- Conditions
uids:
- MAG_ACID_NOXIOUS_FUMES
- MAG_ACID_NOXIOUS_FUMES
---

# 유독 연기 (산성, 상태) (Noxious Fumes (acid, condition))

> 대신 [독](../core-rules/damage-types/poison.md) 피해를 주는 비슷한 상태는 [유독 연기](noxious-fumes-bibberbang-condition.md)를 참고

**유독 연기**

- 반경 3 m (10 ft) 안의 적대적 크리처는 1d4 [산성](../core-rules/damage-types/acid.md)[DRS](../core-rules/damage-mechanics.md) 피해를 받는다.

## 기술 정보

UID

`MAG_ACID_NOXIOUS_FUMES`

[중첩 ID](../core-rules/conditions.md): `MAG_ACID_NOXIOUS_FUMES`

[지속 시간 감소](../core-rules/conditions.md): 턴 시작 시

[추가 속성](../core-rules/conditions.md): [BringIntoCombat](technical/status-properties-bringintocombat.md), [InitiateCombat](technical/status-properties-initiatecombat.md)

## 비고

- **유독 연기**는 이 상태를 가진 크리처에게*도* 턴마다 1d4 [산성](../core-rules/damage-types/acid.md) 피해를 준다.

## 버그

- 주변 크리처에게 주는 [독](../core-rules/damage-types/poison.md) 피해는 처음 유독 연기를 적용한 캐릭터의 피해 보너스가 아니라 *영향받은 크리처*의 피해 보너스에 따라 증가한다.

## 유독 연기의 출처

- [케레스카의 산성액에 젖음](adrip-with-kereskas-acid.md)
- [농액 부식](../features/passive/ichorous-corrosion.md)

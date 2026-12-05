---
id: sacrificial-lamb
title_en: Sacrificial Lamb
title_ko: 희생양
translation: {status: draft, translator: fable, glossary: 0.5-draft}
section: conditions
source_url: https://bg3.wiki/wiki/Sacrificial_Lamb
source_revision: 445252
source_lastmod: '2026-11-28T13:56:14Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Conditions without sources
- No stack ID
- Has status groups
- Has tick type
- No stack type
- No stack priority
- Has status properties
- Conditions
uids:
- LOW_CAZADORSPALACE_RITUAL_CRYSTALLISED
---

# 희생양 (Sacrificial Lamb)

**희생양**

- 개체는 흡혈 마법에 휩싸여 있는 동안 이동할 수 없고 행동, 추가 행동, 반응을 할 수 없다.
- 카사도르가 이렇게 결속된 모든 스폰에게서 힘을 세 번 끌어내면 그는 승천한다.

[행동 불능](technical/incapacitated-status-group.md)

## 기술 정보

UID

`LOW_CAZADORSPALACE_RITUAL_CRYSTALLISED`

[상태 그룹](../core-rules/status-groups.md): [SG_Incapacitated](technical/incapacitated-status-group.md), [SG_Condition](technical/sg-condition.md)

[지속 시간 감소](../core-rules/conditions.md): N/A

[추가 속성](../core-rules/conditions.md): [IgnoreResting](technical/status-properties-ignoreresting.md), [InitiateCombat](technical/status-properties-initiatecombat.md)

## 비고

- 이 상태에 걸린 개체는 추가로:
  - 모든 피해 유형에 [저항](../core-rules/resistances.md)이 있다
  - 모든 [중독](technical/poisoned-status-group.md) 상태에 면역이다
  - 자신을 대상으로 한 모든 공격이 [이점](../core-rules/advantage.md)을 얻는다
  - [근력](../core-rules/abilities/strength.md) 및 [민첩](../core-rules/abilities/dexterity.md) 내성 굴림에 자동으로 실패한다
  - 절도나 살인 같은 범죄를 감지할 수 없다[*확인 필요*]
  - [집중](../core-rules/concentration.md)을 잃는다

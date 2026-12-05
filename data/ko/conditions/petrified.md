---
id: petrified
title_en: Petrified
title_ko: 석화
translation: {status: draft, translator: fable, glossary: 0.5-draft}
section: conditions
source_url: https://bg3.wiki/wiki/Petrified
source_revision: 444952
source_lastmod: '2026-11-28T13:54:38Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- No stack ID
- Has status groups
- Has tick type
- No stack type
- No stack priority
- Has status properties
- Conditions
uids:
- PETRIFIED
---

# 석화 (Petrified)

**석화**

- 돌로 변했다. 이동할 수 없고 [행동](../core-rules/resources.md), [추가 행동](../core-rules/resources.md), [반응](../core-rules/resources.md)을 할 수 없다.

[행동 불능](technical/incapacitated-status-group.md)

## 기술 정보

UID

`PETRIFIED`

[상태 그룹](../core-rules/status-groups.md): [SG_Incapacitated](technical/incapacitated-status-group.md), [SG_Condition](technical/sg-condition.md), [SG_Petrified](https://bg3.wiki/wiki/SG_Petrified)

[지속 시간 감소](../core-rules/conditions.md): N/A

[추가 속성](../core-rules/conditions.md): [IgnoreResting](technical/status-properties-ignoreresting.md), [InitiateCombat](technical/status-properties-initiatecombat.md)

## 비고

- 석화 상태의 크리처는 추가로:
  - 모든 피해 유형에 [저항](../core-rules/resistances.md)을 얻는다
  - 모든 [중독](technical/poisoned-status-group.md) 상태에 면역이다
  - 자신을 대상으로 한 모든 공격이 [이점](../core-rules/advantage.md)을 받는다
  - [근력](../core-rules/abilities/strength.md) 및 [민첩](../core-rules/abilities/dexterity.md) 내성 굴림에 자동으로 실패한다
  - 절도나 살인 같은 범죄를 감지하지 못한다[*확인 필요*]
  - [소매치기](../core-rules/stealing.md)를 당하지 않는다
  - [쓰러짐](downed.md) 상태가 되지 않으며, 대신 생명력이 0이 되면 분해된다
  - [무기 떨어뜨림!](weapon-dropped.md)에 면역이다
  - 말하거나 대화에 참여할 수 없다
  - [집중](../core-rules/concentration.md)을 잃는다
- 석화 상태의 크리처는 다음으로 치료할 수 있다:
  - [바실리스크 기름](../items/consumables/basilisk-oil.md)
  - [상급 회복](../spells/level-5/greater-restoration.md)

## 석화의 출처

- [살점을 돌로: 포박 3단계](flesh-to-stone-restrained-stage-3.md)

---
id: mental-fatigue
title_en: Mental Fatigue
title_ko: 정신적 피로
translation: {status: draft, translator: fable, glossary: 0.5-draft}
section: conditions
source_url: https://bg3.wiki/wiki/Mental_Fatigue
source_revision: 447051
source_lastmod: '2026-11-28T13:54:31Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Has stack ID
- No status groups (temp)
- No tick type (temp)
- No stack priority (temp)
- Damage Rider As Source
- Has stack type
- Has status properties
- Bugs
- Conditions
uids:
- MAG_PSYCHIC_MENTAL_FATIGUE
- MAG_PSYCHIC_MENTAL_FATIGUE
---

# 정신적 피로 (Mental Fatigue)

**정신적 피로**

- 영향받은 개체는 남은 턴 하나마다 [지혜](../core-rules/abilities/wisdom.md), [지능](../core-rules/abilities/intelligence.md), [매력](../core-rules/abilities/charisma.md) [내성 굴림](../core-rules/saving-throws.md)에 -1 페널티를 받는다.
- 이 상태가 5턴 이상 남은 채로 지혜, 지능 또는 매력 내성 굴림에 실패하면, 개체는 1d4 [정신](../core-rules/damage-types/psychic.md)[DRS](../core-rules/damage-mechanics.md) 피해를 받고 정신적 피로 상태가 풀린다.
- 정신적 피로의 최대 지속 시간: 7턴.

## 기술 정보

UID

`MAG_PSYCHIC_MENTAL_FATIGUE`

[중첩 ID](../core-rules/conditions.md): `MAG_PSYCHIC_MENTAL_FATIGUE`

[이미 적용된 경우](../core-rules/conditions.md): 지속 시간에 더함

[추가 속성](../core-rules/conditions.md): [MultiplyEffectsByDuration](technical/status-properties-multiplyeffectsbyduration.md)

## 비고

- 정신적 피로의 피해는 전투 기록에 "정신 방출"로 표시된다.

## 버그

- 툴팁과 달리, 정신적 피로는 화면상으로는 얼마든지 중첩될 수 있다. 내성 굴림 페널티의 실제 상한은 -7인 것으로 보인다.[*확인 필요*]

## 정신적 피로의 출처

- [두뇌 흡수 망토](../equipment/cloaks/braindrain-cape.md)
- [두뇌 흡수 장갑](../equipment/handwear/braindrain-gloves.md)
- [정신 억제의 반지](../equipment/rings/ring-of-mental-inhibition.md)
- [정신 쇠약](../features/passive/mental-debilitation.md)
- [정신 억제](../features/passive/mental-inhibition.md)
- [정신 간섭](../features/passive/mental-interference.md)

---
id: force-conduit
title_en: Force Conduit
title_ko: 역장 전도체
translation: {status: draft, translator: fable, glossary: 0.5-draft}
section: conditions
source_url: https://bg3.wiki/wiki/Force_Conduit
source_revision: 446748
source_lastmod: '2026-11-28T13:54:21Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Has stack ID
- No status groups (temp)
- No stack priority (temp)
- Damage Rider As Source
- Has tick type
- Has stack type
- Has status properties
- Bugs
- Conditions
- Sources of damage reduction
uids:
- MAG_ZOC_FORCE_CONDUIT
- MAG_ZOC_FORCE_CONDUIT
---

# 역장 전도체 (Force Conduit)

**역장 전도체**

- 영향받은 개체가 받는 [타격](../core-rules/damage-types/bludgeoning.md), [관통](../core-rules/damage-types/piercing.md), [참격](../core-rules/damage-types/slashing.md) 피해가 남은 턴당 1 감소한다.
- 남은 턴이 5 이상일 때 개체가 피해를 받으면, 반경 6 m (20 ft)에 1d4의 [역장](../core-rules/damage-types/force.md)[DRS](../core-rules/damage-mechanics.md) 피해를 준다.
- 최대 지속 시간: 7턴.

## 기술 정보

UID

`MAG_ZOC_FORCE_CONDUIT`

[중첩 ID](../core-rules/conditions.md): `MAG_ZOC_FORCE_CONDUIT`

[지속 시간 감소](../core-rules/conditions.md): 턴 시작 시

[이미 적용된 경우](../core-rules/conditions.md): 지속 시간에 더함

[추가 속성](../core-rules/conditions.md): [MultiplyEffectsByDuration](technical/status-properties-multiplyeffectsbyduration.md)

## 비고

- 1d4의 [역장](../core-rules/damage-types/force.md) 피해는 근접 공격이 피해 감소와 저항을 넘어설 만큼 큰 피해를 준 뒤에만 발동한다.
- 역장 전도체는 [수호의 유대](../spells/level-2/warding-bond.md)를 통해 받는 물리 피해도 줄이지만, 역장 피해는 근접 공격이 있어야 하므로 발동하지 않는다.
- [번개 충전](lightning-charges.md)과 마찬가지로, 역장 피해가 발동하면 충전이 모두 소모된다.

## 버그

- 역장 피해를 적용하는 숨겨진 기술적 상태는 적 대상에게 [비전 반향 저주](../features/passive/arcane-echomalefaction.md)와 [냉기 챙의 한기](../features/passive/coldbrim-chill.md)도 발동시킨다.

## 역장 전도체의 출처

- [역장 흡수](../features/passive/force-absorption.md)
- [방패 전도체](../features/passive/shield-conduit.md)
- [살갗파열 역장](../features/passive/skinburster-force.md)

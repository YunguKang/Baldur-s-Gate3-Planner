---
id: lightning-charges
title_en: Lightning Charges
title_ko: '번개 충전'
translation: {status: draft, translator: fable, glossary: 0.5-draft}
section: conditions
source_url: https://bg3.wiki/wiki/Lightning_Charges
source_revision: 447003
source_lastmod: '2026-11-28T13:54:33Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Has stack ID
- No status groups (temp)
- No stack priority (temp)
- No status properties (temp)
- Damage Rider As Source
- Has tick type
- Has stack type
- Bugs
- Conditions
uids:
- MAG_CHARGED_LIGHTNING
- MAG_CHARGED_LIGHTNING
---

# 번개 충전 (Lightning Charges)

> 이 문서는 상태를 다룬다. 이 상태를 부여하거나 이 상태와 상호작용하는 아이템은 [전격 세트](../equipment/sets/sparkstruck-set.md)를 참고.

**번개 충전**

- 번개가 몸을 타고 흐른다. [명중 굴림](../core-rules/attacks.md)에 +1을 받고 1 [번개](../core-rules/damage-types/lightning.md) 피해를 추가로 준다.
- 충전이 5개 모이면 다음에 피해를 줄 때 소모되며, 1d8 [번개](../core-rules/damage-types/lightning.md)[DRS](../core-rules/damage-mechanics.md) 피해를 추가로 준다.
- 턴마다 충전을 1개 잃는다.

## 기술 정보

UID

`MAG_CHARGED_LIGHTNING`

[중첩 ID](../core-rules/conditions.md): `MAG_CHARGED_LIGHTNING`

[지속 시간 감소](../core-rules/conditions.md): 턴 시작 시

[이미 적용된 경우](../core-rules/conditions.md): 지속 시간에 더함

## 비고

- 번개 충전을 가진 누군가에게 밀쳐지거나 밀려나 떨어진 크리처의 [낙하 피해](../core-rules/falling-damage.md)에 추가 피해가 더해진다.
- 번개 저항이 있는 적은 추가 1 [번개](../core-rules/damage-types/lightning.md) 피해를 받지 않는다.
- 패치 #3에서 번개 충전이 적에게 피해를 주는 방식이 바뀌었다:
  - [분쇄](../spells/level-2/shatter.md) 같은 효과 범위 주문의 경우, 이제 번개 충전 피해가 명중한 모든 대상에게 들어간다.
  - [얼음 칼](../spells/level-1/ice-knife.md)이나 [얼음 폭풍](../spells/level-4/ice-storm.md)처럼 피해 요소가 두 개인 주문의 경우, 대상에게 피해를 주는 모든 요소에 번개 충전 피해가 더해진다.
  - 번개 선조를 둔 [용의 혈통](../classes/subclasses/draconic-bloodline.md) [소서러](../classes/sorcerer.md)는 더 이상 [원소 친화](../features/passive/elemental-affinity-damage.md)로 번개 충전 피해를 늘릴 수 없다.

## 버그

- 번개 피해를 적용하는 숨겨진 기술적 상태가 적 대상에게 [비전 반향 저주](../features/passive/arcane-echomalefaction.md)와 [냉기 챙의 한기](../features/passive/coldbrim-chill.md)도 발동시킨다.

## 번개 충전의 출처

- [케레스카의 번개로 지직거림](crackling-with-kereskas-lightning.md)
- [전도성 일격](../features/passive/conductive-strikes.md)
- [전류의 피](../features/passive/electric-blood.md)
- [전류의 혈관](../features/passive/electric-veins.md)
- [신속한 불꽃](../features/passive/speedy-sparks.md)
- [물불꽃](../features/passive/watersparks.md)

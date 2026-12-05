---
id: encrusted-with-frost
title_en: Encrusted with Frost
title_ko: 서리로 뒤덮임
translation: {status: draft, translator: fable, glossary: 0.5-draft}
section: conditions
source_url: https://bg3.wiki/wiki/Encrusted_with_Frost
source_revision: 442780
source_lastmod: '2026-11-28T13:54:21Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Conditions without UIDs
- Has stack ID
- No status groups (temp)
- No stack priority (temp)
- No status properties (temp)
- Damage Rider As Source
- Vulnerable to Bludgeoning
- Vulnerable to Thunder
- Vulnerable to Force
- Resistant to all Fire
- Has tick type
- Has stack type
- Bugs
- Conditions
- Constitution saving throws
uids:
- MAG_FROST
---

# 서리로 뒤덮임 (Encrusted with Frost)

**서리로 뒤덮임**

- 영향받은 개체는 [민첩](../core-rules/abilities/dexterity.md) [내성 굴림](../core-rules/saving-throws.md)에 [불리점](../core-rules/advantage.md)을 받는다.
- 남은 지속 시간이 7턴 이상이면 이 개체는 [난이도](../core-rules/dice-rolls.md) 12 [건강](../core-rules/abilities/constitution.md) [내성 굴림](../core-rules/saving-throws.md)에 성공해야 하며, 실패하면 1d4 [냉기](../core-rules/damage-types/cold.md)[DRS](../core-rules/damage-mechanics.md) 피해를 받고 [빙결](frozen.md) 상태가 된다. 내성 굴림에 성공하면 피해를 절반만 받는다. 그 뒤 서리는 떨어져 나간다.
- [연소](burning.md)로 제거된다.

## 기술 정보

[중첩 ID](../core-rules/conditions.md): `MAG_FROST`

[지속 시간 감소](../core-rules/conditions.md): 턴 시작 시

[이미 적용된 경우](../core-rules/conditions.md): 지속 시간에 더함

## 상태: 빙결

**[빙결](frozen.md)**

지속 시간: 2턴

[건강](../core-rules/abilities/constitution.md) [내성 굴림](../core-rules/saving-throws.md) ([난이도](../core-rules/dice-rolls.md) 12)

- 영향받은 개체는 얼음에 완전히 뒤덮여 [행동 불능](technical/incapacitated-status-group.md) 상태가 된다. 타격, 천둥, 역장 피해를 받으면 얼음이 부서지며 상태가 끝난다.
- [타격](../core-rules/damage-types/bludgeoning.md), [천둥](../core-rules/damage-types/thunder.md), [역장](../core-rules/damage-types/force.md) 피해에 [취약](../core-rules/resistances.md)해진다.
- [화염](../core-rules/damage-types/fire.md) 피해에 [저항](../core-rules/resistances.md)을 얻는다.
- [연소](burning.md)와 서리로 뒤덮임에 면역을 얻는다.

## 비고

- [마코헤시키르](../equipment/weapons/markoheshkir.md)의 서리로 뒤덮임 상태는 [케레스카의 호의](../spells/level-4/kereskas-favour.md)의 변형인 [어두운 겨울의 서리](../spells/level-4/frost-of-dark-winter.md)에서 나온다.
- 패치 7 기준 테스트 결과, 전투 기록에는 숙련 및 주문 시전 능력치 수정치 보너스가 들어간 가변 난이도 계산이 표시되지만 내성 굴림은 난이도 12로 고정되어 있음이 확인되었다.

## 버그

- 게임 내 설명은 완전히 정확하지는 않다: [난이도](../core-rules/dice-rolls.md) 12 [건강](../core-rules/abilities/constitution.md) [내성 굴림](../core-rules/saving-throws.md)에 실패하면 개체가 [빙결](frozen.md) 상태가 되고, 성공하면 1d4 [냉기](../core-rules/damage-types/cold.md) 피해를 받는다. 설명과 달리 이 피해는 절반으로 줄지 않는다.

## 서리로 뒤덮임의 출처

- [빙결의 기름 도포](coated-in-oil-of-freezing.md)
- [케레스카의 얼음의 도관](conduit-of-kereskas-ice.md)
- [빙결의 기름](../items/consumables/oil-of-freezing.md)
- [냉기 챙의 한기](../features/passive/coldbrim-chill.md)
- [겨울의 손아귀](../features/passive/winters-clutches-passive-feature.md)

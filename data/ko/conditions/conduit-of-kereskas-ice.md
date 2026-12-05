---
id: conduit-of-kereskas-ice
title_en: Conduit of Kereska's Ice
title_ko: 케레스카의 얼음의 도관
translation: {status: draft, translator: fable, glossary: 0.5-draft}
section: conditions
source_url: https://bg3.wiki/wiki/Conduit_of_Kereska's_Ice
source_revision: 446397
source_lastmod: '2026-11-28T13:54:21Z'
retrieved: '2026-12-02'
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
- Conditions with shared stack IDs
- Conditions
uids:
- MAG_LEGENDARY_CHROMATIC_ATTUNEMENT_COLD
- MAG_LEGENDARY_CHROMATIC_ATTUNEMENT_FIRE
---

# 케레스카의 얼음의 도관 (Conduit of Kereska's Ice)

**케레스카의 얼음의 도관**

- 영향을 받은 개체가 [냉기](../core-rules/damage-types/cold.md) 피해에 [저항](../core-rules/resistances.md)을 가진다.
- 이 개체의 냉기 주문은 [숙련 보너스](../core-rules/proficiency.md)만큼 추가 피해를 준다.
- 주문 피해를 주면 대상에게 [서리로 뒤덮임](encrusted-with-frost.md)을 2턴 부여한다.
- 케레스카의 얼음에 조율된 동안, 짧은 휴식마다 한 번 [냉기 원뿔](../spells/level-5/cone-of-cold.md)을 5레벨로, [얼음 폭풍](../spells/level-4/ice-storm.md)을 4레벨로 시전할 수 있다.

## 기술 정보

UID

`MAG_LEGENDARY_CHROMATIC_ATTUNEMENT_COLD`

[중첩 ID](../core-rules/conditions.md): `MAG_LEGENDARY_CHROMATIC_ATTUNEMENT_FIRE`

[지속 시간 감소](../core-rules/conditions.md): 턴 시작 시

[이미 적용된 경우](../core-rules/conditions.md): 현재 상태를 대체

## 부여:

- **[냉기 원뿔](../spells/level-5/cone-of-cold.md) (행동 + 5레벨 주문 슬롯)**: 서리와 차가운 공기, 응축된 눈 결정의 돌풍을 손에서 뿜어낸다.

- **[얼음 폭풍](../spells/level-4/ice-storm.md) (행동 + 4레벨 주문 슬롯)**: 우박과 얼음의 폭풍을 하늘에서 떨어뜨려 지면을 뒤덮고 범위 안의 모든 물체와 크리처를 강타해 [타격](../core-rules/damage-types/bludgeoning.md) 및 [냉기](../core-rules/damage-types/cold.md) 피해를 준다. 2턴 동안 지속되는 [얼음](../core-rules/surfaces/ice.md) 지면 효과도 만든다.

## 상태: 서리로 뒤덮임

**[서리로 뒤덮임](encrusted-with-frost.md)**

지속 시간: 2턴

- 영향을 받은 개체가 [민첩](../core-rules/abilities/dexterity.md) [내성 굴림](../core-rules/saving-throws.md)에 [불리점](../core-rules/advantage.md)을 받는다.
- 남은 턴이 7 이상이면, 개체는 [난이도](../core-rules/dice-rolls.md) 12 [건강](../core-rules/abilities/constitution.md) [내성 굴림](../core-rules/saving-throws.md)에 성공하지 못하면 1d4 [냉기](../core-rules/damage-types/cold.md)[DRS](../core-rules/damage-mechanics.md) 피해를 받고 [빙결](frozen.md) 상태가 된다. 내성 굴림에 성공하면 피해를 절반만 받는다. 그 후 서리는 떨어져 나간다.
- [연소](burning.md)로 제거된다.

## 비고

- 게임 내 툴팁에는 이 효과가 서리로 뒤덮임을 1턴 부여한다고 나오지만, 실제로는 2턴을 부여한다.
- 서리로 뒤덮임은 공격당 한 번만 적용된다. [냉기 원뿔](../spells/level-5/cone-of-cold.md)처럼 여러 대상에 명중하는 주문도 이 상태를 한 대상에게만 적용한다.

## 버그

- 추가 피해는 사용한 행동의 `DamageType` 플래그만을 기준으로 더해진다. 그 행동이 주문이었는지는 실제로 확인하지 *않는다*.

## 케레스카의 얼음의 도관의 출처

- [어두운 겨울의 서리](../spells/level-4/frost-of-dark-winter.md)

## 중첩 ID가 같은 상태

다음은 [중첩 ID](../core-rules/conditions.md) `MAG_LEGENDARY_CHROMATIC_ATTUNEMENT_FIRE` 을(를) 가진 상태이며, 이 중 하나만 동시에 적용될 수 있다:

| 상태 | 효과 |
|---|---|
| [케레스카의 산성액에 젖음](adrip-with-kereskas-acid.md) | • 영향을 받은 개체가 [산성](../core-rules/damage-types/acid.md) 피해에 [저항](../core-rules/resistances.md)을 가진다.<br>• 이 개체의 산성 주문은 [숙련 보너스](../core-rules/proficiency.md)만큼 추가 피해를 준다.<br>• 주문 피해를 주면 대상에게 [유독 연기](noxious-fumes-acid-condition.md)를 3턴 부여할 수 있다.<br>• 케레스카의 산성에 조율된 동안, 짧은 휴식마다 한 번 [멜프의 산성 화살](../spells/level-2/melfs-acid-arrow.md)과 [하다르의 굶주림](../spells/level-3/hunger-of-hadar.md)을 5레벨로 시전할 수 있다. |
| 케레스카의 얼음의 도관 | • 영향을 받은 개체가 [냉기](../core-rules/damage-types/cold.md) 피해에 [저항](../core-rules/resistances.md)을 가진다.<br>• 이 개체의 냉기 주문은 [숙련 보너스](../core-rules/proficiency.md)만큼 추가 피해를 준다.<br>• 주문 피해를 주면 대상에게 [서리로 뒤덮임](encrusted-with-frost.md)을 2턴 부여한다.<br>• 케레스카의 얼음에 조율된 동안, 짧은 휴식마다 한 번 [냉기 원뿔](../spells/level-5/cone-of-cold.md)을 5레벨로, [얼음 폭풍](../spells/level-4/ice-storm.md)을 4레벨로 시전할 수 있다. |
| [케레스카의 번개로 지직거림](crackling-with-kereskas-lightning.md) | • 영향을 받은 개체가 [번개](../core-rules/damage-types/lightning.md) 피해에 [저항](../core-rules/resistances.md)을 가진다.<br>• 이 개체의 번개 주문은 [숙련 보너스](../core-rules/proficiency.md)만큼 추가 피해를 준다.<br>• 주문 피해를 주면 [번개 충전](lightning-charges.md) 2를 얻는다.<br>• 케레스카의 번개에 조율된 동안, 짧은 휴식마다 한 번 [연쇄 번개](../spells/level-6/chain-lightning.md)를 6레벨로, [번개 줄기](../spells/level-3/lightning-bolt.md)를 3레벨로 시전할 수 있다. |
| [케레스카의 불꽃에 사로잡힘](gripped-by-kereskas-flame.md) | • 영향을 받은 개체가 [화염](../core-rules/damage-types/fire.md) 피해에 [저항](../core-rules/resistances.md)을 가진다.<br>• 이 개체의 화염 주문은 [숙련 보너스](../core-rules/proficiency.md)만큼 추가 피해를 준다.<br>• 주문 피해를 주면 [열기](heat.md)를 2턴 얻는다.<br>• 케레스카의 불꽃에 조율된 동안, 짧은 휴식마다 한 번 [화염구](../spells/level-3/fireball.md)를 3레벨로, [화염 벽](../spells/level-4/wall-of-fire.md)을 5레벨로 시전할 수 있다. |
| [케레스카의 천둥으로 울림](rumbling-with-kereskas-thunder.md) | • 영향을 받은 개체가 [천둥](../core-rules/damage-types/thunder.md) 피해에 [저항](../core-rules/resistances.md)을 가진다.<br>• 이 개체의 천둥 주문은 [숙련 보너스](../core-rules/proficiency.md)만큼 추가 피해를 준다.<br>• 주문 피해를 주면 대상에게 [반향](reverberation.md)을 2턴 부여한다.<br>• 케레스카의 천둥에 조율된 동안, 짧은 휴식마다 한 번 [분쇄](../spells/level-2/shatter.md)와 [파괴의 파도](../spells/level-5/destructive-wave.md)를 5레벨로 시전할 수 있다. |
| [케레스카의 독의 그릇](vessel-for-kereskas-poison.md) | • 영향을 받은 개체가 [독](../core-rules/damage-types/poison.md) 피해에 [저항](../core-rules/resistances.md)을 가진다.<br>• 이 개체의 독 주문은 [숙련 보너스](../core-rules/proficiency.md)만큼 추가 피해를 준다.<br>• 주문 피해를 주면 대상에게 [중독](poisoned.md)을 2턴 부여한다.<br>• 케레스카의 독에 조율된 동안, 짧은 휴식마다 한 번 [죽음의 구름](../spells/level-5/cloudkill.md)과 [질병 광선](../spells/level-1/ray-of-sickness.md)을 5레벨로 시전할 수 있다. |

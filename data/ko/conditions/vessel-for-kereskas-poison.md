---
id: vessel-for-kereskas-poison
title_en: Vessel for Kereska's Poison
title_ko: 케레스카의 독의 그릇
translation: {status: draft, translator: fable, glossary: 0.5-draft}
section: conditions
source_url: https://bg3.wiki/wiki/Vessel_for_Kereska's_Poison
source_revision: 445631
source_lastmod: '2026-11-28T13:54:21Z'
retrieved: '2026-12-03'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Conditions without UIDs
- Has stack ID
- No status groups (temp)
- No stack priority (temp)
- No status properties (temp)
- Has tick type
- Has stack type
- Bugs
- Conditions with shared stack IDs
- Conditions
uids:
- MAG_LEGENDARY_CHROMATIC_ATTUNEMENT_FIRE
---

# 케레스카의 독의 그릇 (Vessel for Kereska's Poison)

**케레스카의 독의 그릇**

- 영향을 받은 개체가 [독](../core-rules/damage-types/poison.md) 피해에 [저항](../core-rules/resistances.md)을 가진다.
- 이 개체의 독 주문은 [숙련 보너스](../core-rules/proficiency.md)만큼 추가 피해를 준다.
- 주문 피해를 주면 대상에게 [중독](poisoned.md)을 2턴 부여한다.
- 케레스카의 독에 조율된 동안, 짧은 휴식마다 한 번 [죽음의 구름](../spells/level-5/cloudkill.md)과 [질병 광선](../spells/level-1/ray-of-sickness.md)을 5레벨로 시전할 수 있다.

## 기술 정보

[중첩 ID](../core-rules/conditions.md): `MAG_LEGENDARY_CHROMATIC_ATTUNEMENT_FIRE`

[지속 시간 감소](../core-rules/conditions.md): 턴 시작 시

[이미 적용된 경우](../core-rules/conditions.md): 현재 효과를 대체

## 부여:

- **[죽음의 구름](../spells/level-5/cloudkill.md) (행동 + 5레벨 주문 슬롯)**: 턴마다 5d8 [독](../core-rules/damage-types/poison.md) 피해를 주는 큰 구름을 만든다. 매 턴 구름의 위치를 옮길 수 있다.

- **[질병 광선](../spells/level-1/ray-of-sickness.md) (행동 + 1레벨 주문 슬롯)**: 대상을 [중독](poisoned.md)시킬 수 있다.

## 상태: 중독

**[중독](poisoned.md)**

지속 시간: 2턴

- [명중 굴림](../core-rules/attacks.md)과 [능력 판정](../core-rules/abilities.md)에 [불리점](../core-rules/advantage.md)을 받는다.

## 비고

- 게임 내 툴팁에는 이 효과가 중독을 1턴 부여한다고 나오지만, 실제로는 2턴을 부여한다.
- 중독은 공격 한 번에 한 번만 부여될 수 있다. [죽음의 구름](../spells/level-5/cloudkill.md)처럼 여러 대상에 명중하는 주문도 한 대상에게만 이 상태를 부여한다.

## 버그

- 추가 피해는 사용한 행동의 `DamageType` 플래그만을 기준으로 더해진다. 그 행동이 주문이었는지는 실제로 확인하지 *않는다*.

## 케레스카의 독의 그릇의 출처

- [비소보다 치명적인](../spells/level-4/deadlier-than-arsenic.md)

## 중첩 ID가 같은 상태

다음은 [중첩 ID가](../core-rules/conditions.md) `MAG_LEGENDARY_CHROMATIC_ATTUNEMENT_FIRE`인 상태로, 이 중 하나만 동시에 적용될 수 있다:

| 상태 | 효과 |
|---|---|
| [케레스카의 산성액에 젖음](adrip-with-kereskas-acid.md) | • 영향을 받은 개체가 [산성](../core-rules/damage-types/acid.md) 피해에 [저항](../core-rules/resistances.md)을 가진다.<br>• 이 개체의 산성 주문은 [숙련 보너스](../core-rules/proficiency.md)만큼 추가 피해를 준다.<br>• 주문 피해를 주면 대상에게 [유독 연기](noxious-fumes-acid-condition.md)를 3턴 부여할 수 있다.<br>• 케레스카의 산성에 조율된 동안, 짧은 휴식마다 한 번 [멜프의 산성 화살](../spells/level-2/melfs-acid-arrow.md)과 [하다르의 굶주림](../spells/level-3/hunger-of-hadar.md)을 5레벨로 시전할 수 있다. |
| [케레스카의 얼음의 도관](conduit-of-kereskas-ice.md) | • 영향을 받은 개체가 [냉기](../core-rules/damage-types/cold.md) 피해에 [저항](../core-rules/resistances.md)을 가진다.<br>• 이 개체의 냉기 주문은 [숙련 보너스](../core-rules/proficiency.md)만큼 추가 피해를 준다.<br>• 주문 피해를 주면 대상에게 [서리로 뒤덮임](encrusted-with-frost.md)을 2턴 부여한다.<br>• 케레스카의 얼음에 조율된 동안, 짧은 휴식마다 한 번 [냉기 원뿔](../spells/level-5/cone-of-cold.md)을 5레벨로, [얼음 폭풍](../spells/level-4/ice-storm.md)을 4레벨로 시전할 수 있다. |
| [케레스카의 번개로 지직거림](crackling-with-kereskas-lightning.md) | • 영향을 받은 개체가 [번개](../core-rules/damage-types/lightning.md) 피해에 [저항](../core-rules/resistances.md)을 가진다.<br>• 이 개체의 번개 주문은 [숙련 보너스](../core-rules/proficiency.md)만큼 추가 피해를 준다.<br>• 주문 피해를 주면 [번개 충전](lightning-charges.md)을 2 얻는다.<br>• 케레스카의 번개에 조율된 동안, 짧은 휴식마다 한 번 [연쇄 번개](../spells/level-6/chain-lightning.md)를 6레벨로, [번개 줄기](../spells/level-3/lightning-bolt.md)를 3레벨로 시전할 수 있다. |
| [케레스카의 불꽃에 사로잡힘](gripped-by-kereskas-flame.md) | • 영향을 받은 개체가 [화염](../core-rules/damage-types/fire.md) 피해에 [저항](../core-rules/resistances.md)을 가진다.<br>• 이 개체의 화염 주문은 [숙련 보너스](../core-rules/proficiency.md)만큼 추가 피해를 준다.<br>• 주문 피해를 주면 [열기](heat.md)를 2턴 얻는다.<br>• 케레스카의 불꽃에 조율된 동안, 짧은 휴식마다 한 번 [화염구](../spells/level-3/fireball.md)를 3레벨로, [화염 벽](../spells/level-4/wall-of-fire.md)을 5레벨로 시전할 수 있다. |
| [케레스카의 천둥으로 울림](rumbling-with-kereskas-thunder.md) | • 영향을 받은 개체가 [천둥](../core-rules/damage-types/thunder.md) 피해에 [저항](../core-rules/resistances.md)을 가진다.<br>• 이 개체의 천둥 주문은 [숙련 보너스](../core-rules/proficiency.md)만큼 추가 피해를 준다.<br>• 주문 피해를 주면 대상에게 [반향](reverberation.md)을 2턴 부여한다.<br>• 케레스카의 천둥에 조율된 동안, 짧은 휴식마다 한 번 [분쇄](../spells/level-2/shatter.md)와 [파괴의 파도](../spells/level-5/destructive-wave.md)를 5레벨로 시전할 수 있다. |
| 케레스카의 독의 그릇 | • 영향을 받은 개체가 [독](../core-rules/damage-types/poison.md) 피해에 [저항](../core-rules/resistances.md)을 가진다.<br>• 이 개체의 독 주문은 [숙련 보너스](../core-rules/proficiency.md)만큼 추가 피해를 준다.<br>• 주문 피해를 주면 대상에게 [중독](poisoned.md)을 2턴 부여한다.<br>• 케레스카의 독에 조율된 동안, 짧은 휴식마다 한 번 [죽음의 구름](../spells/level-5/cloudkill.md)과 [질병 광선](../spells/level-1/ray-of-sickness.md)을 5레벨로 시전할 수 있다. |

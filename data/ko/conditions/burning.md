---
id: burning
title_en: Burning
title_ko: 연소
translation: {status: draft, translator: fable, glossary: 0.5-draft}
section: conditions
source_url: https://bg3.wiki/wiki/Burning
source_revision: 446484
source_lastmod: '2026-11-28T13:54:04Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Has stack ID
- Has status groups
- Has tick type
- No stack type
- No stack priority
- Has status properties
- Conditions with shared stack IDs
- Conditions
uids:
- BURNING
- BURNING
---

# 연소 (Burning)

> [지옥의 연소](infernal-burning.md) 및 [연소 (오르손)](burning-orthonic.md)과 혼동하지 말 것

**연소**

- 턴마다 1d4 [화염](../core-rules/damage-types/fire.md) 피해를 받는다.

## 기술 정보

UID

`BURNING`

[중첩 ID](../core-rules/conditions.md): `BURNING`

[상태 그룹](../core-rules/status-groups.md): [SG_Surface](technical/sg-surface.md), [SG_Light](technical/sg-light.md)

[지속 시간 감소](../core-rules/conditions.md): 턴 시작 시

[추가 속성](../core-rules/conditions.md): [Burning](technical/status-properties-burning.md), [DisableOverhead](technical/status-properties-disableoverhead.md), [IgnoreResting](technical/status-properties-ignoreresting.md), [InitiateCombat](technical/status-properties-initiatecombat.md)

## 비고

- 이 상태는 [돕기](../features/actions/help.md) 행동, [치유 물약](../items/consumables/potion-of-healing.md) 사용, 또는 [젖음](wet.md) 상태가 되는 것으로 제거할 수 있다. 젖음은 연소에 대한 면역도 부여한다.
- [담그기](../features/actions/dip.md) 행동을 연소 상태인 캐릭터나 물체에 사용하면 무기에 [불에 담금](dipped-in-fire.md)을 3 턴 동안 부여할 수 있다.
- 연소와 [녹아내림](melting.md)은 중첩 ID가 같으므로, 원래 상태의 지속 시간이 끝날 때까지 한쪽이 다른 쪽의 적용을 막는다. 그 결과 연소에 걸린 캐릭터는 녹아내림에 걸리지 않으며, 용암 속을 자유롭게 걸어 다녀도 1d4 [화염](../core-rules/damage-types/fire.md) 피해만 받고 10d6 [화염](../core-rules/damage-types/fire.md) 피해는 받지 않는다.
- 연소 상태인 크리처는 [화염 정령](../creatures/fire-elemental.md)의 [다중 공격](../features/actions/multiattack-fire-elemental.md)에 두 배의 피해를 받고, [물 정령](../creatures/water-elemental.md)의 [겨울의 숨결](../features/actions/winters-breath.md)에 [부서지기 쉬움](brittle.md) 상태가 된다.
- 연소 상태인 크리처는 [용의 손아귀](../equipment/weapons/dragons-grasp.md)나 [불지피개](../equipment/weapons/firestoker.md)로 공격받으면 1d4의 추가 [무기](../equipment/weapons/weapons.md) 피해를 받는다.

## 연소의 출처

- [화염](../core-rules/surfaces/fire-surface.md)
- [화염 벽](../spells/areas/wall-of-fire-area.md)
- [연금술사의 불](../items/consumables/alchemists-fire.md)
- [화염 화살](../items/consumables/arrow-of-fire.md)
- [불나방 망토](../equipment/cloaks/cindermoth-cloak.md)
- [타오르는 가죽](../features/passive/blazing-hide.md)
- [소작기](../features/passive/cauteriser.md)
- [시대의 원소](../features/passive/elements-of-an-epoch.md)
- [화염 되갚기](../features/passive/fiery-return.md)
- [불타는 장막](../features/passive/flaming-shroud.md)
- [지옥 추적자](../features/passive/hellstalker.md)
- [뜨거운 작은 손](../features/passive/hot-little-hands.md)
- [전설적 행동: 용의 분노](../features/passive/legendary-action-draconic-fury.md)
- [자연의 복수](../features/passive/natures-vengeance.md)
- [속박 없는 불](../features/passive/unfettered-fire.md)
- [연금술사의 불 (행동)](../features/actions/alchemists-fire-action.md)
- [연소 범람](../features/actions/burning-overflow.md)
- [화염 숨결 (드래곤)](../features/actions/fire-breath-dragons.md)
- [가연성 점액 폭탄 (행동)](../features/actions/flammable-slime-bomb-action.md)
- [점화 불꽃](../spells/level-4/igniting-spark.md)
- [다중 공격 (레드 드래곤)](../features/actions/multiattack-red-dragon.md)
- [그을리는 접촉](../features/actions/smouldering-touch.md)
- [눈부신 광선 재시전](../features/actions/recast-dazzling-ray.md)
- [작열 일격](../features/actions/scorching-strike.md)
- [타오르는 피](../features/actions/searing-blood.md)

## 연소 상태인 크리처

- [세워진 횃불](../world/standing-torch.md)

## 중첩 ID가 같은 상태

다음 상태는 [중첩 ID](../core-rules/conditions.md) `BURNING`를 공유하며, 이 중 하나만 동시에 적용될 수 있다:

| 상태 | 효과 |
|---|---|
| 연소 | • 턴마다 1d4 [화염](../core-rules/damage-types/fire.md) 피해를 받는다. |
| [연소](burning-orthonic.md) | • 턴마다 1d4 [화염](../core-rules/damage-types/fire.md) 피해를 받는다. |
| [맹렬한 연소](burning-fiercely.md) | • 턴마다 1d10 [화염](../core-rules/damage-types/fire.md) 피해를 받는다. |
| [성스러운 불](holy-fire-condition.md) | • 턴마다 1~4 [광휘](../core-rules/damage-types/radiant.md) 피해를 받는다. |
| [녹아내림](melting.md) | • 턴마다 10d6 [화염](../core-rules/damage-types/fire.md) 피해를 받는다. |
| [들끓는 지옥불](roiling-hellfire.md) | • 아베르누스 심장부의 불길이 이 개체를 휘감아 턴마다 6d6 [화염](../core-rules/damage-types/fire.md) 피해를 준다. |
| [작열 오라](scorching-aura.md) | • 이 개체의 공격은 [젖음](wet.md) 상태가 되지 않는 한 1d6의 추가 [화염](../core-rules/damage-types/fire.md) 피해를 준다. |

## 간단 미리보기

턴마다 1d4 [화염](../core-rules/damage-types/fire.md) 피해를 받는다. [돕기](../features/actions/help.md), [치유 물약](../items/consumables/potion-of-healing.md), 또는 [젖음](wet.md) 상태가 되는 것으로 제거할 수 있다.

---
id: drenched
title_en: Drenched
title_ko: '흠뻑 젖음'
translation: {status: draft, translator: fable, glossary: 0.5-draft}
section: conditions
source_url: https://bg3.wiki/wiki/Drenched
source_revision: 442725
source_lastmod: '2026-11-28T13:54:41Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Conditions without UIDs
- Has stack ID
- No tick type (temp)
- No stack type (temp)
- Has status groups
- Has stack priority
- Has status properties
- Conditions with shared stack IDs
- Conditions
uids:
- WET
---

# 흠뻑 젖음 (Drenched)

**흠뻑 젖음**

- 근접 공격이 대상에게 [젖음](wet.md)을 건다.

## 기술 정보

[중첩 ID](../core-rules/conditions.md): `WET`

[상태 그룹](../core-rules/status-groups.md): [SG_Surface](technical/sg-surface.md)

[중첩 우선순위](../core-rules/conditions.md): 9

[추가 속성](../core-rules/conditions.md): [DisableCombatlog](technical/status-properties-disablecombatlog.md), [DisableOverhead](technical/status-properties-disableoverhead.md)

## 흠뻑 젖음 상태를 가진 크리처

- [저주받은 쿠오토아 (근접)](../creatures/cursed-kuo-toa-melee.md)
- [저주받은 쿠오토아 (원거리)](../creatures/cursed-kuo-toa-ranged.md)
- [저주받은 쿠오토아 족장](../creatures/cursed-kuo-toa-chief.md)

## 중첩 ID가 같은 상태

다음 상태는 [중첩 ID](../core-rules/conditions.md) `WET`를 공유하며, 이 중 하나만 동시에 적용될 수 있다:

| 상태 | 효과 |
|---|---|
| [부식성 침: 용해됨](corrosive-spit-dissolved.md) | • 영향을 받은 개체의 [방어력](../core-rules/armour-class.md)이 5 감소했다. 침은 물로 제거할 수 있다. |
| [부식성 침: 용해 중](corrosive-spit-dissolving-2.md) | • 턴마다 1d10 [산성](../core-rules/damage-types/acid.md) 피해를 받는다.<br>• 영향을 받은 개체의 [방어력](../core-rules/armour-class.md)이 2 감소했다. 물로 씻어 내지 않으면 침이 계속 방어를 갉아먹어 방어력이 더 감소한다. |
| [부식성 침: 용해 중](corrosive-spit-dissolving-4.md) | • 턴마다 1d10 [산성](../core-rules/damage-types/acid.md) 피해를 받는다.<br>• 영향을 받은 개체의 [방어력](../core-rules/armour-class.md)이 4 감소했다. 물로 씻어 내지 않으면 침이 계속 방어를 갉아먹어 방어력이 더 감소한다. |
| [부식성 침: 용해 중](corrosive-spit-dissolving-3.md) | • 턴마다 1d10 [산성](../core-rules/damage-types/acid.md) 피해를 받는다.<br>• 영향을 받은 개체의 [방어력](../core-rules/armour-class.md)이 3 감소했다. 물로 씻어 내지 않으면 침이 계속 방어를 갉아먹어 방어력이 더 감소한다. |
| [부식성 침: 용해 중](corrosive-spit-dissolving-1.md) | • 턴마다 1d10 [산성](../core-rules/damage-types/acid.md) 피해를 받는다.<br>• 영향을 받은 개체의 [방어력](../core-rules/armour-class.md)이 1 감소했다. 물로 씻어 내지 않으면 침이 계속 방어를 갉아먹어 방어력이 더 감소한다. |
| 흠뻑 젖음 | • 근접 공격이 대상에게 [젖음](wet.md)을 건다. |
| [젖음](wet.md) | • [연소](burning.md)와 [야생 마법: 연소](wild-magic-burning-condition.md)에 [면역](../core-rules/resistances.md)이다.<br>• [화염](../core-rules/damage-types/fire.md) 피해에 [저항](../core-rules/resistances.md)을 가진다.<br>• [번개](../core-rules/damage-types/lightning.md) 및 [냉기](../core-rules/damage-types/cold.md) 피해에 [취약](../core-rules/resistances.md)하다. |

## 간단 미리보기

근접 공격이 대상에게 [젖음](wet.md)을 건다.

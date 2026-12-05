---
id: shadow-cursed-undead-condition
title_en: Shadow-Cursed Undead (condition)
title_ko: '그림자 저주에 걸린 언데드 (상태)'
translation: {status: draft, translator: fable, glossary: 0.5-draft}
section: conditions
source_url: https://bg3.wiki/wiki/Shadow-Cursed_Undead_(condition)
source_revision: 447816
source_lastmod: '2026-11-28T13:54:32Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Has stack ID
- No status groups (temp)
- No tick type (temp)
- No stack priority (temp)
- Has stack type
- Has status properties
- Conditions
uids:
- SCL_SHADOW_CURSE_UNDEAD
- SCL_SHADOW_CURSE_UNDEAD_HALSINLAKESIDE
- SCL_SHADOW_CURSE_UNDEAD_NEW
- SCL_SHADOW_CURSE_UNDEAD
---

# 그림자 저주에 걸린 언데드 (상태) (Shadow-Cursed Undead (condition))

**그림자 저주에 걸린 언데드**

- 그림자 속에서 죽은 자는 영원히 그곳에 머무는 저주를 받는다.
- 이 언데드는 [생명력](../core-rules/hit-points.md)과 [근력](../core-rules/abilities/strength.md)이 감소하고, [사령](../core-rules/damage-types/necrotic.md) 피해에 [저항](../core-rules/damage.md)을 가지며, [주문](../spells/spells.md)이나 [무기 행동](../features/actions/weapon-actions.md)을 쓸 수 없다.

## 기술 정보

UIDs

`SCL_SHADOW_CURSE_UNDEAD`

`SCL_SHADOW_CURSE_UNDEAD_HALSINLAKESIDE`

`SCL_SHADOW_CURSE_UNDEAD_NEW`

[중첩 ID](../core-rules/conditions.md): `SCL_SHADOW_CURSE_UNDEAD`

[이미 적용된 경우](../core-rules/conditions.md): 적용하지 않음

[추가 속성](../core-rules/conditions.md): [ApplyToDead](technical/status-properties-applytodead.md), [DisableCombatlog](technical/status-properties-disablecombatlog.md), [DisableOverhead](technical/status-properties-disableoverhead.md), [DisablePortraitIndicator](technical/status-properties-disableportraitindicator.md), [IgnoreResting](technical/status-properties-ignoreresting.md), [LoseControl](technical/status-properties-losecontrol.md)

## 비고

- 영향을 받은 파티원은 게임 AI가 완전히 조종하며, 예상치 못한 방식으로 행동할 수 있다.
- 영향을 받은 개체의 공격은 2d4+2의 [사령](../core-rules/damage-types/necrotic.md) 피해를 추가로 준다.
- 크리처 유형과 종족이 [언데드](../races/undead.md) [좀비](../races/zombie.md)로 바뀐다. 크리처가 이 상태를 잃으면 원래 유형과 종족으로 돌아간다.
- ⚠️양으로 변한 물체에 피해를 주면 이 상태는 [변이 (상태)](polymorphed.md) 상태와 함께 제거된다 (패치 #6에서 작동).

## 그림자 저주에 걸린 언데드의 출처

- [그림자 유입](umbral-influx.md)
- [그림자 저주](../lore/shadow-curse.md)

## 그림자 저주에 걸린 언데드를 가진 크리처

- [저주받은 쿠오토아 (근접)](../creatures/cursed-kuo-toa-melee.md)
- [저주받은 쿠오토아 (원거리)](../creatures/cursed-kuo-toa-ranged.md)
- [저주받은 쿠오토아 족장](../creatures/cursed-kuo-toa-chief.md)
- [그림자 저주에 걸린 불주먹](../creatures/shadow-cursed-flaming-fist.md)
- [그림자 저주에 걸린 기스양키 전사](../creatures/shadow-cursed-githyanki-warrior.md)
- [그림자 저주에 걸린 하퍼](../creatures/shadow-cursed-harper.md)
- [그림자 저주에 걸린 순례자](../creatures/shadow-cursed-pilgrim.md)
- [그림자 저주에 걸린 큰까마귀](../creatures/shadow-cursed-raven.md)
- [그림자 저주에 걸린 광신도](../creatures/shadow-cursed-zealot.md)

## 간단 미리보기

생명력과 근력이 감소하고, 사령 피해에 저항을 가지며, 주문이나 무기 행동을 쓸 수 없다.

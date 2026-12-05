---
id: wet
title_en: Wet
title_ko: 젖음
translation: {status: draft, translator: fable, glossary: 0.5-draft}
section: conditions
source_url: https://bg3.wiki/wiki/Wet
source_revision: 445688
source_lastmod: '2026-11-28T13:54:17Z'
retrieved: '2026-12-01'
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

# 젖음 (Wet)

**젖음**

- [연소](burning.md)와 [야생 마법: 연소](wild-magic-burning-condition.md)에 [면역](../core-rules/resistances.md)이다.
- [화염](../core-rules/damage-types/fire.md) 피해에 [저항](../core-rules/resistances.md)을 가진다.
- [번개](../core-rules/damage-types/lightning.md)와 [냉기](../core-rules/damage-types/cold.md) 피해에 [취약](../core-rules/resistances.md)하다.

## 기술 정보

[중첩 ID](../core-rules/conditions.md): `WET`

[상태 그룹](../core-rules/status-groups.md): [SG_Surface](technical/sg-surface.md)

[중첩 우선순위](../core-rules/conditions.md): 10

[추가 속성](../core-rules/conditions.md): [DisableCombatlog](technical/status-properties-disablecombatlog.md), [DisableOverhead](technical/status-properties-disableoverhead.md)

## 비고

- 이미 [오한](chilled.md) 상태인 크리처가 젖음 상태가 되면 두 상태 모두 [빙결](frozen.md)로 대체된다.
- 젖음 상태의 개체가 [번개](../core-rules/damage-types/lightning.md)나 [냉기](../core-rules/damage-types/cold.md) 피해에 저항이 있으면, 취약해지는 대신 그 저항이 무효화된다.
- 젖으면 일반 [투명](invisible.md)이 즉시 풀린다.
- 젖음은 캐릭터와 갑옷에 쌓인 피와 먼지를 씻어낸다.
- 젖음은 캐릭터가 장착한 무기의 [도포제](../items/consumables/coatings.md)를 제거한다.

## 젖음의 출처

- [깊은 물](../core-rules/surfaces/deep-water.md)
- [감전된 증기](../core-rules/surfaces/electrified-steam.md)
- [증기 구름](../core-rules/surfaces/steam-cloud.md)
- [물병](../items/other/carafe-of-water.md)
- [거의 끝없는 물의 디캔터](../items/other/decanter-of-nearly-endless-water.md)
- [거꾸로 내리는 비의 망토](../equipment/cloaks/reverse-rain-cloak.md)
- [물](../items/other/water.md)
- [물을 부르는 자](../features/passive/the-water-caller.md)
- [물 생성](../spells/level-1/create-water.md)
- [물 생성 (변형)](../spells/level-1/create-water-variant.md)
- [어울리지 않는 물보라](../spells/level-1/incongruent-splash.md)
- [하급 소환술: 물 생성](../features/actions/minor-conjuration-create-water.md)

## 중첩 ID가 같은 상태

다음 상태는 [중첩 ID](../core-rules/conditions.md) `WET`를 공유하며, 이 중 하나만 동시에 적용될 수 있다:

| 상태 | 효과 |
|---|---|
| [부식성 침: 용해됨](corrosive-spit-dissolved.md) | • 영향을 받은 개체의 [방어력](../core-rules/armour-class.md)이 5 감소했다. 침은 물로 제거할 수 있다. |
| [부식성 침: 용해 중](corrosive-spit-dissolving-2.md) | • 턴마다 1d10 [산성](../core-rules/damage-types/acid.md) 피해를 받는다.<br>• 영향을 받은 개체의 [방어력](../core-rules/armour-class.md)이 2 감소했다. 물로 씻어내지 않으면 침이 계속 방어를 갉아먹어 방어력이 더 감소한다. |
| [부식성 침: 용해 중](corrosive-spit-dissolving-4.md) | • 턴마다 1d10 [산성](../core-rules/damage-types/acid.md) 피해를 받는다.<br>• 영향을 받은 개체의 [방어력](../core-rules/armour-class.md)이 4 감소했다. 물로 씻어내지 않으면 침이 계속 방어를 갉아먹어 방어력이 더 감소한다. |
| [부식성 침: 용해 중](corrosive-spit-dissolving-3.md) | • 턴마다 1d10 [산성](../core-rules/damage-types/acid.md) 피해를 받는다.<br>• 영향을 받은 개체의 [방어력](../core-rules/armour-class.md)이 3 감소했다. 물로 씻어내지 않으면 침이 계속 방어를 갉아먹어 방어력이 더 감소한다. |
| [부식성 침: 용해 중](corrosive-spit-dissolving-1.md) | • 턴마다 1d10 [산성](../core-rules/damage-types/acid.md) 피해를 받는다.<br>• 영향을 받은 개체의 [방어력](../core-rules/armour-class.md)이 1 감소했다. 물로 씻어내지 않으면 침이 계속 방어를 갉아먹어 방어력이 더 감소한다. |
| [흠뻑 젖음](drenched.md) | • 근접 공격이 대상에게 젖음을 부여한다. |
| 젖음 | • [연소](burning.md)와 [야생 마법: 연소](wild-magic-burning-condition.md)에 [면역](../core-rules/resistances.md)이다.<br>• [화염](../core-rules/damage-types/fire.md) 피해에 [저항](../core-rules/resistances.md)을 가진다.<br>• [번개](../core-rules/damage-types/lightning.md)와 [냉기](../core-rules/damage-types/cold.md) 피해에 [취약](../core-rules/resistances.md)하다. |

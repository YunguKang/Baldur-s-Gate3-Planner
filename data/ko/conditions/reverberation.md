---
id: reverberation
title_en: Reverberation
title_ko: 반향
translation: {status: draft, translator: fable, glossary: 0.5-draft}
section: conditions
source_url: https://bg3.wiki/wiki/Reverberation
source_revision: 445218
source_lastmod: '2026-11-28T13:54:21Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Has stack ID
- Damage Rider As Source
- No status groups
- No tick type
- Has stack type
- No stack priority
- Has status properties
- Bugs
- Conditions
- Constitution saving throws
uids:
- MAG_THUNDER_REVERBERATION
- MAG_THUNDER_REVERBERATION
---

# 반향 (Reverberation)

> 이 문서는 상태를 다룬다. 이 상태를 부여하거나 이 상태와 상호작용하는 아이템은 [반향 세트](../equipment/sets/reverberation-set.md) 문서를 참고.

|  | 이 주제에는 [커뮤니티 가이드](https://bg3.wiki/wiki/Guide:Reverberation)가 있다. |
|---|---|

**반향**

- 영향받은 개체는 남은 턴 하나마다 [근력](../core-rules/abilities/strength.md), [민첩](../core-rules/abilities/dexterity.md), [건강](../core-rules/abilities/constitution.md) [내성 굴림](../core-rules/saving-throws.md)에 -1 페널티를 받는다.

- 개체의 반향이 5 턴 이상이 되면 1d4 [천둥](../core-rules/damage-types/thunder.md)[DRS](../core-rules/damage-mechanics.md) 피해를 받고, [난이도](../core-rules/dice-rolls.md) 10 [건강](../core-rules/abilities/constitution.md) [내성 굴림](../core-rules/saving-throws.md)에 성공하지 못하면 [넘어짐](prone.md) 상태가 된다. 그 뒤 이 상태는 제거된다.

- [천둥](../core-rules/damage-types/thunder.md) 피해에 [면역](../core-rules/damage.md)인 크리처는 반향을 받을 수 없다.

## 기술 정보

UID

`MAG_THUNDER_REVERBERATION`

[중첩 ID](../core-rules/conditions.md): `MAG_THUNDER_REVERBERATION`

[지속 시간 감소](../core-rules/conditions.md): 턴 시작 시

[이미 적용된 경우](../core-rules/conditions.md): 지속 시간에 더함

[추가 속성](../core-rules/conditions.md): [MultiplyEffectsByDuration](technical/status-properties-multiplyeffectsbyduration.md)

## 상태: 넘어짐

**[넘어짐](prone.md)**

지속 시간: 2턴

[건강](../core-rules/abilities/constitution.md) [내성 굴림](../core-rules/saving-throws.md) ([난이도](../core-rules/dice-rolls.md) 10)

- 이동하거나 [행동](../core-rules/resources.md), [추가 행동](../core-rules/resources.md), [반응](../core-rules/resources.md)을 할 수 없으며, [근력](../core-rules/abilities/strength.md) 및 [민첩](../core-rules/abilities/dexterity.md) [내성 굴림](../core-rules/saving-throws.md)에 [불리점](../core-rules/advantage.md)을 받는다.
- 넘어진 크리처에 대한 공격은 그 크리처로부터 3 m (10 ft) 안에서 하면 [이점](../core-rules/advantage.md)을 얻는다.
- 넘어진 크리처는 일어서는 데 [이동 속도](../core-rules/resources.md)의 절반을 써야 한다.
- 넘어지면 [집중](../core-rules/concentration.md)이 즉시 끝난다.
- 크리처가 자신의 턴에 넘어지면 그 턴은 즉시 끝난다.

## 비고

- 건강 내성 굴림 페널티는 반향이 5 턴 쌓인 뒤 [넘어짐](prone.md)에 대해 하는 내성 굴림에도 적용되므로, 이 내성 굴림의 난이도는 사실상 15이다.

## 버그

- 설명과 달리, 천둥 면역 크리처가 반향을 받지 못하게 하는 메커니즘은 존재하지 않는다.
- 실시간 모드에서는 5 턴 이상 적용했을 때의 효과가 전혀 일어나지 않지만, 지속 시간은 여전히 5 턴으로 제한된다.
- [넘어짐](prone.md)에 대한 내성 굴림이 플레이어의 확인이 필요한 반응을 유발하면 넘어짐 상태가 적용되지 않는다. 이는 내성 굴림의 결과나 플레이어가 반응을 사용하기로 했는지와 관계없이 일어나며, 굴림 자체도 전투 기록에 나타나지 않는다. 또한 여러 반향 출처가 동시에 내성 굴림을 유발하면 게임이 반응 확인 창을 여러 번 연달아 띄울 수 있다. 이 경우 관련 개체를 알려 주는 문구가 확인 창에서 빠진다.

## 반향의 출처

- [케레스카의 천둥으로 울림](rumbling-with-kereskas-thunder.md)
- [비전 반향 저주](../features/passive/arcane-echomalefaction.md)
- [탁탁 튀는 공명](../features/passive/crackling-resonance.md)
- [천둥 변환](../features/passive/thunderous-conversion.md)

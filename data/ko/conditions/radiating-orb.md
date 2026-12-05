---
id: radiating-orb
title_en: Radiating Orb
title_ko: '광휘 구체'
translation: {status: draft, translator: fable, glossary: 0.5-draft}
section: conditions
source_url: https://bg3.wiki/wiki/Radiating_Orb
source_revision: 447655
source_lastmod: '2026-11-28T13:54:22Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Has stack ID
- No status groups (temp)
- No tick type (temp)
- No stack priority (temp)
- Has stack type
- Has status properties
- Conditions with shared stack IDs
- Conditions
- Light Emitting
uids:
- MAG_RADIANT_RADIATING_ORB
- MAG_RADIANT_RADIATING_ORB
---

# 광휘 구체 (Radiating Orb)

> 이 문서는 상태를 다룬다. 이 상태를 부여하거나 이 상태와 상호작용하는 아이템은 [빛나는 세트](../equipment/sets/luminous-set.md)를 참고.

**광휘 구체**

- 영향을 받은 개체는 남은 턴당 [명중 굴림](../core-rules/attacks.md)에 **-1**을 받는다. 또한 주변 범위에 밝은 빛을 낸다.

- 개체가 공격할 때마다 지속 시간이 2 감소한다.

## 기술 정보

UID

`MAG_RADIANT_RADIATING_ORB`

[중첩 ID](../core-rules/conditions.md): `MAG_RADIANT_RADIATING_ORB`

[이미 적용된 경우](../core-rules/conditions.md): 지속 시간에 더함

[추가 속성](../core-rules/conditions.md): [MultiplyEffectsByDuration](technical/status-properties-multiplyeffectsbyduration.md)

## 비고

- 이 상태의 밝은 빛은 [태양광](../spells/level-3/daylight.md)으로 취급되지 않는다.
- 상태의 지속 시간은 최대 지속 시간: 10 턴으로 제한되며, 이 상태로 받는 효과는 최대 [명중 굴림](../core-rules/attacks.md) **-10**이다.

## 광휘 구체의 출처

- [섬광의 반지](../equipment/rings/coruscation-ring.md)
- [조립식 아발레스트](../equipment/weapons/fabricated-arbalest.md)
- [빛나는 갑옷](../equipment/armour/luminous-armour.md)
- [빛나는 장갑](../equipment/handwear/luminous-gloves.md)
- [신성한 별](../equipment/weapons/the-sacred-star.md)
- [비전 광휘](../features/passive/arcane-radiance.md)
- [광휘의 일격](../features/passive/radiant-strike.md)
- [광휘 구체 장갑](../features/passive/radiating-orb-gloves.md)
- [광휘 충격파](../features/actions/radiant-shockwave.md)
- [조명 사격](../features/actions/illuminating-shot.md)

## 중첩 ID가 같은 상태

다음 상태는 [중첩 ID](../core-rules/conditions.md) `MAG_RADIANT_RADIATING_ORB`를 공유하며, 이 중 하나만 동시에 적용될 수 있다:

| 상태 | 효과 |
|---|---|
| [달의 광휘](lunar-radiance.md) | • 영향을 받은 개체는 [명중 굴림](../core-rules/attacks.md)에 -2를 받는다. 또한 주변 범위에 밝은 빛을 낸다. |
| 광휘 구체 | • 영향을 받은 개체는 남은 턴당 [명중 굴림](../core-rules/attacks.md)에 **-1**을 받는다. 또한 주변 범위에 밝은 빛을 낸다. • 개체가 공격할 때마다 지속 시간이 2 감소한다. |

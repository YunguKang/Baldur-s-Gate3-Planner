---
id: blade-ward-condition
title_en: Blade Ward (condition)
title_ko: 칼날 보호 (상태)
translation: {status: draft, translator: fable, glossary: 0.5-draft}
section: conditions
source_url: https://bg3.wiki/wiki/Blade_Ward_(condition)
source_revision: 446260
source_lastmod: '2026-11-28T13:54:04Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Has stack ID
- No status groups (temp)
- Has tick type
- Has stack type
- Has stack priority
- Has status properties
- Bugs
- Conditions
uids:
- BLADE_WARD
- MAG_BLADE_WARD
- MAG_MONK_MOUNTAIN_BLADE_WARD
- BLADE_WARD
---

# 칼날 보호 (상태) (Blade Ward (condition))

**칼날 보호**

- [타격](../core-rules/damage-types/bludgeoning.md), [관통](../core-rules/damage-types/piercing.md), [참격](../core-rules/damage-types/slashing.md) 피해에 [저항](../core-rules/damage.md)을 가진다.

## 기술 정보

UIDs

`BLADE_WARD`

`MAG_BLADE_WARD`

`MAG_MONK_MOUNTAIN_BLADE_WARD`

[중첩 ID](../core-rules/conditions.md): `BLADE_WARD`

[지속 시간 감소](../core-rules/conditions.md): 턴 종료 시

[이미 적용된 경우](../core-rules/conditions.md): 적용하지 않음

[중첩 우선순위](../core-rules/conditions.md): 10

[추가 속성](../core-rules/conditions.md): [ApplyToDead](technical/status-properties-applytodead.md), [IgnoreResting](technical/status-properties-ignoreresting.md)

## 버그

- 저항과 취약은 보통 서로 상쇄되지만, **칼날 보호** 상태인 캐릭터는 원래 물리 피해에 취약하더라도 물리 피해에 저항을 가진다.
  - 예를 들어 [살점 부패에 걸림](stricken-with-flesh-rot.md) 상태인 캐릭터는 모든 피해에 취약하지만, 칼날 보호 상태인 동안에는 (물리 피해에 대해) 두 효과가 상쇄되는 대신 물리 피해에 저항을 가지게 된다.
  - 마찬가지로 보통 [타격](../core-rules/damage-types/bludgeoning.md) 피해에 취약한 [스켈레톤](../races/skeleton.md)도 칼날 보호 상태인 동안에는 두 효과가 상쇄되는 대신 타격 피해에 저항을 가지게 된다. 이런 스켈레톤을 조사하면 UI에는 원래 예상되는 [참격](../core-rules/damage-types/slashing.md) 및 [관통](../core-rules/damage-types/piercing.md) 저항만 표시된다.

## 칼날 보호의 출처

- [끈기의 갑옷](../equipment/armour/armour-of-persistence.md)
- [보호막 손바닥](../features/passive/aegis-palms.md)
- [헬름의 보호](../features/passive/helms-protection.md)
- [산 같은 평정](../features/passive/mountainous-poise.md)
- [칼날 보호](../spells/level-0/blade-ward.md)

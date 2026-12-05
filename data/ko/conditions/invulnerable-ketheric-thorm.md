---
id: invulnerable-ketheric-thorm
title_en: Invulnerable (Ketheric Thorm)
title_ko: '무적 (케더릭 쏜)'
translation: {status: draft, translator: fable, glossary: 0.5-draft}
section: conditions
source_url: https://bg3.wiki/wiki/Invulnerable_(Ketheric_Thorm)
source_revision: 446924
source_lastmod: '2026-11-28T13:57:12Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Has stack ID
- No tick type (temp)
- No stack type (temp)
- No stack priority (temp)
- Conditions without sources
- Has status groups
- Has status properties
- Conditions with shared stack IDs
- Conditions
uids:
- MOO_KETHERIC_INVULNERABLE
- INVULNERABLE
---

# 무적 (케더릭 쏜) (Invulnerable (Ketheric Thorm))

> 이 문서는 케더릭 쏜에게 부여되는 상태를 다룬다. 일반 상태는 [무적](invulnerable.md)을 참고. [무적의 구체](../spells/level-6/globe-of-invulnerability.md) 주문이 부여하는 상태는 [무적 (무적의 구체)](invulnerable-globe-of-invulnerability.md)을 참고.

**무적**

- 케더릭은 나이트송을 가두고 있는 동안 모든 피해에 [면역](../core-rules/resistances.md)이다.

## 기술 정보

UID

`MOO_KETHERIC_INVULNERABLE`

[중첩 ID](../core-rules/conditions.md): `INVULNERABLE`

[상태 그룹](../core-rules/status-groups.md): [SG_RemoveOnRespec](technical/sg-removeonrespec.md), [SG_Ignore_AOO](technical/sg-ignore-aoo.md)

[추가 속성](../core-rules/conditions.md): [IsInvulnerable](technical/status-properties-isinvulnerable.md), [IsInvulnerableVisible](technical/status-properties-isinvulnerablevisible.md)

## 중첩 ID가 같은 상태

다음 상태는 [중첩 ID](../core-rules/conditions.md) `INVULNERABLE`를 공유하며, 이 중 하나만 동시에 적용될 수 있다:

| 상태 | 효과 |
|---|---|
| [영원히 속박됨](eternally-bound.md) | • 카사도르는 이 스폰이 죽게 두지 않는다 - 모든 피해에 [면역](../core-rules/resistances.md)이다. |
| 무적 | • 케더릭은 나이트송을 가두고 있는 동안 모든 피해에 [면역](../core-rules/resistances.md)이다. |
| [무적](invulnerable.md) | • 영향을 받은 개체는 모든 피해에 [면역](../core-rules/resistances.md)이다. |
| [무적](invulnerable-globe-of-invulnerability.md) | • 영향을 받은 개체는 모든 피해에 [면역](../core-rules/resistances.md)이다.<br>• 모든 [내성 굴림](../core-rules/saving-throws.md)에 [이점](../core-rules/advantage.md)을 부여한다. |
| [그림자 형상](shadow-visage-condition.md) | • 이 형상은 그림자 림보를 떠돌고 있다. 전투에 끌려 들어오기 전까지는 피해를 받지 않는다. |
| [은빛 방벽](silvered-bulwark-condition.md) | • 영향을 받은 개체는 모든 피해에 [면역](../core-rules/resistances.md)이다. 이 보호는 방벽 안의 모든 크리처와 물체가 공유한다. |

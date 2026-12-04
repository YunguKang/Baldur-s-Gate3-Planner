---
id: symbiotic-entity-condition
title_en: Symbiotic Entity (condition)
title_ko: 공생체 (상태)
translation: {status: draft, translator: fable, glossary: 0.5-draft}
section: conditions
source_url: https://bg3.wiki/wiki/Symbiotic_Entity_(condition)
source_revision: 447959
source_lastmod: '2026-11-28T13:54:33Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Has stack ID
- No tick type (temp)
- No stack type (temp)
- No stack priority (temp)
- No status properties (temp)
- Has status groups
- Bugs
- Conditions
uids:
- SYMBIOTIC_ENTITY
- SYMBIOTIC_ENTITY
---

# 공생체 (상태) (Symbiotic Entity (condition))

**공생체**

- 영향을 받은 개체는 [드루이드](../classes/druid.md) 레벨당 임시 생명력 4를 얻었고, 근접 무기 공격이나 비무장 공격이 추가로 1d6 [사령](../core-rules/damage-types/necrotic.md) 피해를 주며, [포자의 후광](../features/actions/halo-of-spores.md)으로 두 배의 피해를 준다. *[참고: 버그]*
- 개체가 [야생 변신](../features/actions/wild-shape.md)을 사용하면 일찍 끝난다.

## 기술 정보

UID

`SYMBIOTIC_ENTITY`

[중첩 ID](../core-rules/conditions.md): `SYMBIOTIC_ENTITY`

[상태 그룹](../core-rules/status-groups.md): [SG_RemoveOnRespec](technical/sg-removeonrespec.md)

## 부여:

- **[포자 확산](../features/actions/spreading-spores.md) (추가 행동)**: 한 범위에 치명적인 포자를 퍼뜨려, 자신과 아군을 제외하고 포자를 들이마신 모든 크리처에게 턴마다 2d8 [사령](../core-rules/damage-types/necrotic.md) 피해를 준다.

## 버그

- 툴팁에는 이 능력이 근접 무기 공격에만 적용된다고 되어 있지만, 원거리 무기 공격에도 적용된다.

## 공생체의 출처

- [공생체](../features/actions/symbiotic-entity.md)

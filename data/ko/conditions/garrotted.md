---
id: garrotted
title_en: Garrotted
title_ko: '목 졸림'
translation: {status: draft, translator: fable, glossary: 0.5-draft}
section: conditions
source_url: https://bg3.wiki/wiki/Garrotted
source_revision: 446762
source_lastmod: '2026-11-28T13:54:33Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Has stack ID
- No stack type (temp)
- Has status groups
- Has tick type
- Has stack priority
- Has status properties
- Conditions with shared stack IDs
- Conditions
uids:
- GARROTE_TARGET
- GARROTE_TARGET_HUMANOID
- MAG_GARROTE_TARGET
- MAG_GARROTE_TARGET_HUMANOID
- SILENCED
---

# 목 졸림 (Garrotted)

**목 졸림**

- 영향받은 개체가 교살 줄에 목이 졸리고 있다. [침묵](silenced.md) 상태가 되며 턴마다 3d6 [타격](../core-rules/damage-types/bludgeoning.md) 피해를 받는다.
- 이 상태가 끝날 때까지 개체와 목을 조르는 자 모두 이동할 수 없다.
- 개체와 목을 조르는 자가 강제로 5 m (17 ft) 넘게 떨어지면 이 상태가 끝난다.

## 기술 정보

UIDs

`GARROTE_TARGET`

`GARROTE_TARGET_HUMANOID`

`MAG_GARROTE_TARGET`

`MAG_GARROTE_TARGET_HUMANOID`

[중첩 ID](../core-rules/conditions.md): `SILENCED`

[상태 그룹](../core-rules/status-groups.md): [SG_Condition](technical/sg-condition.md), [SG_DropForNonMutingDialog](technical/sg-dropfornonmutingdialog.md), [SG_Restrained](technical/restrained-status-group.md)

[지속 시간 감소](../core-rules/conditions.md): 턴 종료 시

[중첩 우선순위](../core-rules/conditions.md): 2

[추가 속성](../core-rules/conditions.md): [BringIntoCombat](technical/status-properties-bringintocombat.md), [InitiateCombat](technical/status-properties-initiatecombat.md)

## 목 졸림의 출처

- [교살](../features/actions/garrotte.md)
- [교살 (미젤)](../features/actions/garrotte-meazel.md)
- [교살 (미젤, 전술가)](../features/actions/garrotte-meazel-tactician.md)
- [교살 (소른 올리스)](../features/actions/garrotte-sorn-orlith.md)

## 중첩 ID가 같은 상태

[중첩 ID](../core-rules/conditions.md)가 `SILENCED`인 상태로, 이 중 하나만 동시에 적용될 수 있다:

| 상태 | 효과 |
|---|---|
| 목 졸림 | • 영향받은 개체가 교살 줄에 목이 졸리고 있다. [침묵](silenced.md) 상태가 되며 턴마다 3d6 [타격](../core-rules/damage-types/bludgeoning.md) 피해를 받는다.<br>• 이 상태가 끝날 때까지 개체와 목을 조르는 자 모두 이동할 수 없다.<br>• 개체와 목을 조르는 자가 강제로 5 m (17 ft) 넘게 떨어지면 이 상태가 끝난다. |
| [침묵](silenced.md) | • 크리처는 말을 하거나 음성 구성요소가 있는 주문을 시전할 수 없으며, [천둥](../core-rules/damage-types/thunder.md) 피해에 면역이다. |
| [노래](singing.md) | • 하피가 마법의 선율로 주변 크리처를 [유인](luring-song-condition.md)한다.<br>• 하피가 행동 불능이 되거나 집중을 잃으면 노래가 끝난다. |

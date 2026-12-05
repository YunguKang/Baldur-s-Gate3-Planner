---
id: silenced
title_en: Silenced
title_ko: '침묵'
translation: {status: draft, translator: fable, glossary: 0.5-draft}
section: conditions
source_url: https://bg3.wiki/wiki/Silenced
source_revision: 447835
source_lastmod: '2026-11-28T13:54:22Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Has stack ID
- No tick type (temp)
- No stack type (temp)
- Has status groups
- Has stack priority
- Has status properties
- Conditions with shared stack IDs
- Conditions
uids:
- SILENCED
- SHA_SILENTLIBRARY_LIBRARIANSILENCE_STATUS
- SILENCED
---

# 침묵 (Silenced)

**침묵**

- 크리처는 말을 하거나 음성 구성요소가 있는 주문을 시전할 수 없으며, [천둥](../core-rules/damage-types/thunder.md) 피해에 면역이 된다.

## 기술 정보

UIDs

`SILENCED`

`SHA_SILENTLIBRARY_LIBRARIANSILENCE_STATUS`

사서가 사용

[중첩 ID](../core-rules/conditions.md): `SILENCED`

[상태 그룹](../core-rules/status-groups.md): [SG_Condition](technical/sg-condition.md), [SG_DropForNonMutingDialog](technical/sg-dropfornonmutingdialog.md)

[중첩 우선순위](../core-rules/conditions.md): 1

[추가 속성](../core-rules/conditions.md): [ApplyToDead](technical/status-properties-applytodead.md)

## 침묵의 출처

- [침묵](../spells/areas/silence-area.md)
- [불경한 자궁에 속박됨](profane-womb-bound.md)
- [격노하는 소용돌이 오라](raging-vortex-aura.md)
- [침묵 오라](silence-aura.md)
- [비전 간섭의 화살](../items/consumables/arrow-of-arcane-interference.md)
- [서서 단검](../equipment/weapons/sussur-dagger.md)
- [서서 대검](../equipment/weapons/sussur-greatsword.md)
- [서서 낫](../equipment/weapons/sussur-sickle.md)
- [폭탄 (번뜩이는 레토르트)](../features/actions/bomb-brilliant-retort.md)
- [광신도의 응징](../spells/level-3/fanatic-retaliation.md)
- [도덕적 구속](../features/actions/moral-confinement.md)
- [사이오닉 암시: 침묵](../spells/level-1/psionic-suggestion-hush.md)
- [목 치기](../features/actions/throat-punch.md)
- [조용히 해!](../features/actions/hush-you.md)

## 중첩 ID가 같은 상태

다음 상태는 [중첩 ID](../core-rules/conditions.md) `SILENCED`를 공유하며, 이 중 하나만 동시에 적용될 수 있다:

| 상태 | 효과 |
|---|---|
| [목 졸림](garrotted.md) | • 영향을 받은 개체는 교살 끈에 목이 졸리고 있다. [침묵](silenced.md) 상태가 되고 턴마다 3d6의 [타격](../core-rules/damage-types/bludgeoning.md) 피해를 받는다.<br>• 상태가 끝날 때까지 개체와 목을 조르는 자 모두 이동할 수 없다.<br>• 개체와 목을 조르는 자가 강제로 5 m (17 ft) 넘게 떨어지면 이 상태는 끝난다. |
| 침묵 | • 크리처는 말을 하거나 음성 구성요소가 있는 주문을 시전할 수 없으며, [천둥](../core-rules/damage-types/thunder.md) 피해에 면역이 된다. |
| [노래](singing.md) | • 하피가 마법의 선율로 주변 크리처를 [유인](luring-song-condition.md)한다.<br>• 하피가 행동 불능이 되거나 집중을 잃으면 노래가 끝난다. |

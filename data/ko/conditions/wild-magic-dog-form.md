---
id: wild-magic-dog-form
title_en: 'Wild Magic: Dog Form'
title_ko: '야생 마법: 개 형상'
translation: {status: draft, translator: fable, glossary: 0.5-draft}
section: conditions
source_url: https://bg3.wiki/wiki/Wild_Magic:_Dog_Form
source_revision: 445696
source_lastmod: '2026-11-28T13:54:54Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Conditions without UIDs
- Has stack ID
- No tick type (temp)
- No stack type (temp)
- No stack priority (temp)
- No status properties (temp)
- Conditions without sources
- Has status groups
- Conditions with shared stack IDs
- Conditions
uids:
- WILDMAGIC_CAT
---

# 야생 마법: 개 형상 (Wild Magic: Dog Form)

**야생 마법: 개 형상**

- 깜빡이는 불안정한 마법이 당신을 개로 변이시켰다.

[변이](technical/polymorphed-status-group.md)

## 기술 정보

[중첩 ID](../core-rules/conditions.md): `WILDMAGIC_CAT`

[상태 그룹](../core-rules/status-groups.md): [SG_Polymorph](https://bg3.wiki/wiki/SG_Polymorph), [SG_RemoveOnRespec](technical/sg-removeonrespec.md), [SG_Polymorph_BeastShape](https://bg3.wiki/wiki/SG_Polymorph_BeastShape), [SG_DropForNonMutingDialog](technical/sg-dropfornonmutingdialog.md)

## 크리처: 개

| [근력](../core-rules/abilities/strength.md) **13** (+1) | [민첩](../core-rules/abilities/dexterity.md) **14** (+2) | [건강](../core-rules/abilities/constitution.md) **12** (+1) |
|---|---|---|
| 생명력 | 생명력 | 5 |
| 방어력 | 방어력 | 14 |

- **[물기](../features/actions/bite-dog.md) (행동)**: 대상을 문다.

## 중첩 ID가 같은 상태

[중첩 ID](../core-rules/conditions.md)가 `WILDMAGIC_CAT`인 상태는 이 중 하나만 동시에 적용될 수 있다:

| 상태 | 효과 |
|---|---|
| [야생 마법: 고양이 형상](wild-magic-cat-form.md) | • 깜빡이는 불안정한 마법이 당신을 고양이로 변이시켰다. |
| 야생 마법: 개 형상 | • 깜빡이는 불안정한 마법이 당신을 개로 변이시켰다. |

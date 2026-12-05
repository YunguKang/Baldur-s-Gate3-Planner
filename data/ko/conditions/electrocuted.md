---
id: electrocuted
title_en: Electrocuted
title_ko: 감전
translation: {status: draft, translator: fable, glossary: 0.5-draft}
section: conditions
source_url: https://bg3.wiki/wiki/Electrocuted
source_revision: 442754
source_lastmod: '2026-11-28T13:54:08Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Has stack ID
- No stack type (temp)
- No stack priority (temp)
- Has status groups
- Has tick type
- Has status properties
- Conditions with shared stack IDs
- Conditions
uids:
- SHOCKED_SURFACE
- SHOCKED
---

# 감전 (Electrocuted)

**감전**

- 매 턴 시작 시 1d4 [번개](../core-rules/damage-types/lightning.md) 피해를 받는다.

## 기술 정보

UID

`SHOCKED_SURFACE`

[중첩 ID](../core-rules/conditions.md): `SHOCKED`

[상태 그룹](../core-rules/status-groups.md): [SG_Surface](technical/sg-surface.md)

[지속 시간 감소](../core-rules/conditions.md): 턴 시작 시

[추가 속성](../core-rules/conditions.md): [InitiateCombat](technical/status-properties-initiatecombat.md)

## 감전의 출처

- [감전된 증기](../core-rules/surfaces/electrified-steam.md)
- [전기가 흐르는 물](../core-rules/surfaces/electrified-water.md)

## 중첩 ID가 같은 상태

다음은 [중첩 ID가](../core-rules/conditions.md) `SHOCKED`인 상태로, 이 중 하나만 동시에 적용될 수 있다:

| 상태 | 효과 |
|---|---|
| 감전 | • 매 턴 시작 시 1d4 [번개](../core-rules/damage-types/lightning.md) 피해를 받는다. |
| [전격](shocked.md) | • [반응](../core-rules/resources.md)을 할 수 없고, [민첩](../core-rules/abilities/dexterity.md)을 사용하는 [능력 판정](../core-rules/abilities.md)과 [내성 굴림](../core-rules/saving-throws.md)에 [불리점](../core-rules/advantage.md)을 받는다. |

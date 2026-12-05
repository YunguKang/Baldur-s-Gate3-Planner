---
id: muddy
title_en: Muddy
title_ko: 진흙투성이
translation: {status: draft, translator: fable, glossary: 0.5-draft}
section: conditions
source_url: https://bg3.wiki/wiki/Muddy
source_revision: 447085
source_lastmod: '2026-11-28T13:54:37Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Has stack ID
- No tick type (temp)
- No stack type (temp)
- No stack priority (temp)
- Has status groups
- Has status properties
- Conditions
uids:
- MEPHIT_MUD_RESTRAINED
- MEPHIT_MUD_RESTRAINED
---

# 진흙투성이 (Muddy)

> [진흙에 흠뻑 젖음 (상태)](https://bg3.wiki/wiki/Mud-Drenched_(condition))와 혼동하지 말 것

**진흙투성이**

- 영향받은 개체는 굳은 진흙에 뒤덮여 [이동 속도](../core-rules/resources.md)가 절반이 된다.
- 이 개체를 대상으로 한 [명중 굴림](../core-rules/attacks.md)은 [이점](../core-rules/advantage.md)을 얻고, 이 개체의 명중 굴림과 [민첩](../core-rules/abilities/dexterity.md) [내성 굴림](../core-rules/saving-throws.md)은 [불리점](../core-rules/advantage.md)을 받는다.
- [연소](burning.md)와 [야생 마법: 연소](wild-magic-burning-condition.md)에 [면역](../core-rules/resistances.md)이다.
- [화염](../core-rules/damage-types/fire.md) 피해에 [저항](../core-rules/resistances.md)이 있다.

## 기술 정보

UID

`MEPHIT_MUD_RESTRAINED`

[중첩 ID](../core-rules/conditions.md): `MEPHIT_MUD_RESTRAINED`

[상태 그룹](../core-rules/status-groups.md): [SG_Restrained](technical/restrained-status-group.md), [SG_Condition](technical/sg-condition.md)

[추가 속성](../core-rules/conditions.md): [InitiateCombat](technical/status-properties-initiatecombat.md)

## 비고

- 진흙투성이 상태인 크리처는 게임이 빨간 화살표로 경고하더라도 기회 공격을 할 수 없다.
- [젖음](wet.md)은 진흙투성이를 제거하거나 막지 않는다.

## 진흙투성이의 출처

- [죽음의 폭발 (진흙)](../features/actions/death-burst-mud.md)
- [진흙 숨결](../features/actions/mud-breath.md)
- [후려치기 (진흙 원소)](../features/actions/slam-mud-elemental.md)

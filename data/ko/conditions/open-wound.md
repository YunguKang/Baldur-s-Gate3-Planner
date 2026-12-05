---
id: open-wound
title_en: Open Wound
title_ko: 벌어진 상처
translation: {status: draft, translator: fable, glossary: 0.5-draft}
section: conditions
source_url: https://bg3.wiki/wiki/Open_Wound
source_revision: 447541
source_lastmod: '2026-11-28T13:54:21Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Has stack ID
- No status groups (temp)
- No tick type (temp)
- No stack type (temp)
- No stack priority (temp)
- Has status properties
- Conditions
- Constitution saving throws
uids:
- HAG_SMALLCUT
- HAG_SMALLCUT
---

# 벌어진 상처 (Open Wound)

> [벌어진 상처](../features/actions/open-wounds.md) 및 [벌어진 상처 (상태)](https://bg3.wiki/wiki/Gaping_Wounds_(condition))와 혼동하지 말 것

**벌어진 상처**

- 크리처가 최근에 스스로 베였다.
- [난이도](../core-rules/dice-rolls.md) 15 [건강](../core-rules/abilities/constitution.md) [내성 굴림](../core-rules/saving-throws.md)에 실패하면 [부패](rotting.md) 상태로 이어진다.
- 치유를 받으면 제거된다.

## 기술 정보

UID

`HAG_SMALLCUT`

[중첩 ID](../core-rules/conditions.md): `HAG_SMALLCUT`

[추가 속성](../core-rules/conditions.md): [IgnoreResting](technical/status-properties-ignoreresting.md)

## 상태: 부패

**[부패](rotting.md)**

지속 시간: 25턴

[건강](../core-rules/abilities/constitution.md) [내성 굴림](../core-rules/saving-throws.md) ([난이도](../core-rules/dice-rolls.md) 15)

- 벌어진 상처가 썩기 시작한다.
- 매력을 사용하는 [능력 판정](../core-rules/abilities.md)과 [내성 굴림](../core-rules/saving-throws.md)에 [불리점](../core-rules/advantage.md)을 받는다.
- 지속 시간이 다해 상태가 끝날 때 [난이도](../core-rules/dice-rolls.md) 15 [건강](../core-rules/abilities/constitution.md) [내성 굴림](../core-rules/saving-throws.md)으로 상태를 제거한다. 실패하면 [살점 부패](flesh-rot.md)를 얻는다.

## 벌어진 상처의 출처

- 가시 부들 – 이 식물과 상호작용할 때 난이도 10 [손재주](../core-rules/skills/sleight-of-hand.md) [판정](../core-rules/abilities.md)에 실패하면 이 상태에 걸린다
- 가시 함정 – 함정을 작동시키면 [내성 굴림](../core-rules/saving-throws.md) 없이 이 상태와 [출혈](bleeding.md)에 걸린다.

## 비고

- 게임 내 툴팁에는 언급이 없지만, 이 상태는 걸린 대상을 치유하면 제거할 수 있다.

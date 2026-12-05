---
id: life-drain-condition
title_en: Life Drain (condition)
title_ko: 생명력 흡수 (상태)
translation: {status: draft, translator: fable, glossary: 0.5-draft}
section: conditions
source_url: https://bg3.wiki/wiki/Life_Drain_(condition)
source_revision: 436048
source_lastmod: '2026-11-28T13:55:31Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- No stack ID
- Has status groups
- No tick type
- No stack type
- No stack priority
- No status properties
- Bugs
- Conditions
uids:
- LIFE_DRAIN
---

# 생명력 흡수 (상태) (Life Drain (condition))

**생명력 흡수**

- 최대 생명력이 2d8 감소한다. 최대 생명력이 0이 되면 크리처는 죽는다.

[저주](technical/cursed-status-group.md)

## 기술 정보

UID

`LIFE_DRAIN`

[상태 그룹](../core-rules/status-groups.md): [SG_Cursed](https://bg3.wiki/wiki/SG_Cursed)

[지속 시간 감소](../core-rules/conditions.md): 턴 시작 시

## 버그

- 생명력 흡수에 걸린 캐릭터가 든 무기에 [주술 무기 결속](../features/actions/bind-hexed-weapon.md), [계약 무기 결속](../features/actions/bind-pact-weapon.md), [실레일리](../spells/level-0/shillelagh.md)를 시전하면 2d8 주사위 값을 다시 굴리게 되고, 새 주사위 값과 이전 값의 차이에 따라 영향받은 캐릭터가 치유된다. 영향받은 캐릭터의 최대 HP가 -2에 그칠 때까지 이를 반복할 수 있다.

## 생명력 흡수의 출처

- [생명력 흡수](../features/actions/life-drain.md)
- [생명력 흡수](../spells/level-4/life-drain-dark-justiciar.md)

---
id: demonspirit-madness
title_en: Demonspirit Madness
title_ko: 악마 영혼의 광기
translation: {status: draft, translator: fable, glossary: 0.5-draft}
section: conditions
source_url: https://bg3.wiki/wiki/Demonspirit_Madness
source_revision: 442605
source_lastmod: '2026-11-28T13:55:31Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Conditions without UIDs
- Has stack ID
- No stack type (temp)
- No stack priority (temp)
- Has status groups
- Has tick type
- Has status properties
- Conditions
uids:
- MAG_ZHENTARIM_DEMONSPIRIT_MADNESS
---

# 악마 영혼의 광기 (Demonspirit Madness)

**악마 영혼의 광기**

- 영향받은 개체는 마법적 광기로 광분 상태에 빠졌다. 자기 턴에 가장 가까운 크리처를 공격한다.
- 매 턴 종료 시 영향받은 개체는 [지혜](../core-rules/abilities/wisdom.md) [내성 굴림](../core-rules/saving-throws.md)을 한다. 내성 굴림에 성공하면 상태가 제거된다.

[매혹](technical/charmed-status-group.md)

## 기술 정보

[중첩 ID](../core-rules/conditions.md): `MAG_ZHENTARIM_DEMONSPIRIT_MADNESS`

[상태 그룹](../core-rules/status-groups.md): [SG_Charmed](https://bg3.wiki/wiki/SG_Charmed), [SG_Condition](technical/sg-condition.md), [SG_Mad](technical/sg-mad.md)

[지속 시간 감소](../core-rules/conditions.md): 턴 종료 시

[추가 속성](../core-rules/conditions.md): [BringIntoCombat](technical/status-properties-bringintocombat.md), [InitiateCombat](technical/status-properties-initiatecombat.md), [LoseControl](technical/status-properties-losecontrol.md), [OverheadOnTurn](technical/status-properties-overheadonturn.md)

## 비고

- 영향받은 파티원은 게임 AI가 완전히 조종하며, 예상치 못한 행동을 할 수 있다.
- 내성 굴림의 난이도는 이 상태를 적용한 캐릭터의 주문 내성 난이도이다.

## 악마 영혼의 광기의 출처

- [악마 영혼](demonspirit.md)

---
id: disintegrating-corpse
title_en: Disintegrating Corpse
title_ko: 분해되는 시체
translation: {status: draft, translator: fable, glossary: 0.5-draft}
section: conditions
source_url: https://bg3.wiki/wiki/Disintegrating_Corpse
source_revision: 442675
source_lastmod: '2026-11-28T13:56:05Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Conditions without UIDs
- Has stack ID
- No status groups (temp)
- No tick type (temp)
- No stack type (temp)
- No stack priority (temp)
- Conditions without sources
- Has status properties
- Conditions
uids:
- CORPSE_SWITCH
---

# 분해되는 시체 (Disintegrating Corpse)

**분해되는 시체**

이 시체는 이 세상에 오래 남지 않는다.

- 영향받은 개체의 시체는 죽을 때 분해되어 잿더미가 된다.

## 기술 정보

[중첩 ID](../core-rules/conditions.md): `CORPSE_SWITCH`

[추가 속성](../core-rules/conditions.md): [ApplyToDead](technical/status-properties-applytodead.md), [IgnoreResting](technical/status-properties-ignoreresting.md)

## 비고

- 일부 적에게 적용되며, 대개 이계의 존재이거나 주 물질계 바깥에서 온 적이다. 다음을 포함한다:
  - [메레곤 군단병](../creatures/merregon-legionnaire.md)
  - [지옥멧돼지 (크리처)](../creatures/hellsboar-creature.md)
  - [레이스](../races/wraith.md). [미라](../races/mummy.md)와 [아빠](../creatures/daddy.md)를 포함한다.
  - [폴터가이스트](../creatures/poltergeist.md)
  - [미르미돈](../creatures/myrmidon.md)
- 영향받은 개체의 시체를 [망자 조종](../spells/level-3/animate-dead.md) 같은 주문에 쓸 수 없게 한다. 떨어뜨리는 전리품에는 영향을 주지 않는다.
- 2턴부터 시작하는 카운트다운이 있지만, 턴제 모드가 켜져 있어도 카운트다운은 실시간으로 진행된다.

---
id: wrathful-spirits
title_en: Wrathful Spirits
title_ko: 분노한 영혼
translation: {status: draft, translator: fable, glossary: 0.5-draft}
section: conditions
source_url: https://bg3.wiki/wiki/Wrathful_Spirits
source_revision: 445711
source_lastmod: '2026-11-28T13:55:55Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Conditions without UIDs
- Has stack ID
- No status groups (temp)
- No tick type (temp)
- No stack type (temp)
- No stack priority (temp)
- No status properties (temp)
- Honour mode
- Bugs
- Conditions
uids:
- LOW_FATHERCARRION_SPIRITPARADE_DEBUFF
---

# 분노한 영혼 (Wrathful Spirits)

이 문서는 [명예 모드](../core-rules/difficulty.md) 전용 콘텐츠를 다룬다.

**분노한 영혼**

- 영적 에너지가 이 크리처를 [공포](frightened.md) 상태로 만들었고, 모든 피해에 [취약](../core-rules/resistances.md)하게 만들고 있다.

## 기술 정보

[중첩 ID](../core-rules/conditions.md): `LOW_FATHERCARRION_SPIRITPARADE_DEBUFF`

## 상태: 공포

**[공포](frightened.md)**

지속 시간: 1턴

- 이동할 수 없다. 공포 상태인 개체는 [능력 판정](../core-rules/abilities.md)과 [명중 굴림](../core-rules/attacks.md)에도 [불리점](../core-rules/advantage.md)을 받는다.

## 비고

- [핫픽스 16](https://store.steampowered.com/news/app/1086940/view/3878226811977091033) 이전에는 툴팁에 이 상태가 모든 피해에 [면역](../core-rules/resistances.md)을 부여한다고 잘못 표시되었다.

## 버그

- 코딩 오류 때문에 이 상태는 [역장](../core-rules/damage-types/force.md) 피해에 대한 취약을 부여하지 않는다.

## 분노한 영혼의 출처

- [쏟아지는 언데드의 힘](../features/actions/torrential-undeath.md)

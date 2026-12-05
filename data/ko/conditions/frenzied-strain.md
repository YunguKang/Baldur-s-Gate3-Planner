---
id: frenzied-strain
title_en: Frenzied Strain
title_ko: 광분의 부담
translation: {status: draft, translator: fable, glossary: 0.5-draft}
section: conditions
source_url: https://bg3.wiki/wiki/Frenzied_Strain
source_revision: 446757
source_lastmod: '2026-11-28T13:54:27Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Has stack ID
- No status groups (temp)
- No tick type (temp)
- No stack priority (temp)
- Has stack type
- Has status properties
- Conditions
uids:
- RAGE_FRENZY_BURNOUT
- RAGE_FRENZY_BURNOUT
---

# 광분의 부담 (Frenzied Strain)

**광분의 부담**

- [광란의 일격](../features/actions/frenzied-strike.md)을 사용하면 광분의 부담 중첩이 하나 쌓인다. 바바리안은 중첩 하나마다 [명중 굴림](../core-rules/attacks.md)에 **-1** 페널티를 받는다.
- [광분](../features/actions/frenzy.md)이 끝나면 모든 중첩이 제거된다.

## 기술 정보

UID

`RAGE_FRENZY_BURNOUT`

[중첩 ID](../core-rules/conditions.md): `RAGE_FRENZY_BURNOUT`

[이미 적용된 경우](../core-rules/conditions.md): 지속 시간에 더함

[추가 속성](../core-rules/conditions.md): [FreezeDuration](technical/status-properties-freezeduration.md), [MultiplyEffectsByDuration](technical/status-properties-multiplyeffectsbyduration.md)

## 비고

- 명중 굴림은 광분의 부담 중첩이 공격자에게 적용되기 전에 이루어진다.
- 이 문서의 설명은 이해하기 쉽도록 고쳐 쓴 것이다. 게임 내 설명은 다음과 같다: *광란의 일격을 사용할 때마다 명중 굴림에 페널티가 더해지고, 이 페널티가 중첩되어 공격이 더 자주 빗나간다. 페널티는 광분이 끝날 때까지 누적된다.*

## 광분의 부담의 출처

- [광란의 일격](../features/actions/frenzied-strike.md)

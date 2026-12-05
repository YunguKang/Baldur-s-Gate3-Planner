---
id: stricken-with-slimy-doom
title_en: Stricken With Slimy Doom
title_ko: 끈적이는 파멸에 걸림
translation: {status: draft, translator: fable, glossary: 0.5-draft}
section: conditions
source_url: https://bg3.wiki/wiki/Stricken_With_Slimy_Doom
source_revision: 447947
source_lastmod: '2026-11-28T13:54:32Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Has stack ID
- No stack type (temp)
- No stack priority (temp)
- No status properties (temp)
- Has status groups
- Has tick type
- Bugs
- Conditions
uids:
- CONTAGION_SLIMY_DOOM
- CONTAGION_SLIMY_DOOM
---

# 끈적이는 파멸에 걸림 (Stricken With Slimy Doom)

**끈적이는 파멸에 걸림**

- 영향을 받은 개체는 밀랍 같은 덩어리진 피를 흘린다. [건강](../core-rules/abilities/constitution.md) [판정](../core-rules/abilities.md)과 [내성 굴림](../core-rules/saving-throws.md)에 [불리점](../core-rules/advantage.md)을 받는다.
- 또한 피해를 받을 때마다 자신의 다음 턴이 끝날 때까지 [기절](stunned.md) 상태가 된다.

[질병](technical/diseased-status-group.md)

## 기술 정보

UID

`CONTAGION_SLIMY_DOOM`

[중첩 ID](../core-rules/conditions.md): `CONTAGION_SLIMY_DOOM`

[상태 그룹](../core-rules/status-groups.md): [SG_Disease](https://bg3.wiki/wiki/SG_Disease)

[지속 시간 감소](../core-rules/conditions.md): 턴 시작 시

## 지속 효과: 끈적이는 파멸: 기절

[끈적이는 파멸: 기절](../features/passive/slimy-doom-stunned.md)

영향을 받은 개체가 공격에 맞으면 1턴 동안 [기절](stunned.md) 상태가 된다.

## 버그

- 피해를 받을 때 발동하는 다른 지속 효과 특성(더 정확히는 `OnDamaged` `StatsFunctorContext`를 가진 지속 효과)이 있는 크리처는 기절하지 않는다. [검은 손 불러내기](../features/actions/invoke-the-black-hand.md)를 가진 [고타쉬](../creatures/enver-gortash.md)가 그 예다.

## 끈적이는 파멸에 걸림의 출처

- [전염 중독: 3단계](contagion-poisoned-stage-3-slimy-doom.md)

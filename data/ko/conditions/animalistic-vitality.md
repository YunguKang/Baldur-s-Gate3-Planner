---
id: animalistic-vitality
title_en: Animalistic Vitality
title_ko: 야수의 활력
translation: {status: draft, translator: fable, glossary: 0.5-draft}
section: conditions
source_url: https://bg3.wiki/wiki/Animalistic_Vitality
source_revision: 445763
source_lastmod: '2026-11-28T13:54:49Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Has stack ID
- No status groups (temp)
- No stack type (temp)
- Has tick type
- Has stack priority
- Has status properties
- Bugs
- Conditions
uids:
- REGENERATION_SABERTOOTH
- REGENERATION_SABERTOOTH
---

# 야수의 활력 (Animalistic Vitality)

**야수의 활력**

- 영향받은 개체는 HP가 60 미만일 때 라운드마다 [생명력](../core-rules/hit-points.md)을 2d8 회복한다. 또한 이동 속도가 3.5 m (12 ft) 증가한다. *[참고: 버그]*

## 기술 정보

UID

`REGENERATION_SABERTOOTH`

[중첩 ID](../core-rules/conditions.md): `REGENERATION_SABERTOOTH`

[지속 시간 감소](../core-rules/conditions.md): 턴 시작 시

[중첩 우선순위](../core-rules/conditions.md): 0

[추가 속성](../core-rules/conditions.md): [DisableCombatlog](technical/status-properties-disablecombatlog.md), [ForceOverhead](technical/status-properties-forceoverhead.md), [TickingWithSource](technical/status-properties-tickingwithsource.md)

## 비고

- 이 치유는 HP가 60 미만이 아니면 발동하지 않는다. 드루이드 레벨 10에서는(검치호 형상의 HP가 62에서 74로 오를 때) 이 지속 효과로 더는 완전히 회복되지 않는다.

## 버그

- 이 능력의 게임 내 설명은 부정확하다. 실제 치유량은 라운드마다 [생명력](../core-rules/hit-points.md) 1d8이다.
  - 이 치유는 전투 밖에서도, 턴제 모드가 아닐 때에도 적용된다. 실시간에서는 6초마다 치유가 적용된다.

## 야수의 활력의 출처

- [야생 변신: 검치호](wild-shape-sabre-toothed-tiger-condition.md)

## 야수의 활력을 가진 크리처

- [검치호](../creatures/sabre-tooth-tiger.md)

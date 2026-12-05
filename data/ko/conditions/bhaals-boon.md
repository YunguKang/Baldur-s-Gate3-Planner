---
id: bhaals-boon
title_en: Bhaal's Boon
title_ko: 바알의 은혜
translation: {status: draft, translator: fable, glossary: 0.5-draft}
section: conditions
source_url: https://bg3.wiki/wiki/Bhaal's_Boon
source_revision: 448652
source_lastmod: '2026-11-28T13:57:03Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Has stack ID
- No status groups (temp)
- No tick type (temp)
- No stack priority (temp)
- Has stack type
- Has status properties
- Bugs
- Conditions
uids:
- BHAALS_BOON_SLAYER
- BHAALS_BOON_SLAYER
---

# 바알의 은혜 (Bhaal's Boon)

**바알의 은혜**

- 바알이 영향받은 개체의 살인 재능을 기뻐하여, 표식을 남긴 처치 하나당 [방어력](../core-rules/armour-class.md)에 +1 보너스를 부여한다.
- 학살자가 공격을 피할 때마다 이 보너스 방어력이 1씩 사라진다.*[참고: 버그]*

## 기술 정보

UID

`BHAALS_BOON_SLAYER`

[중첩 ID](../core-rules/conditions.md): `BHAALS_BOON_SLAYER`

[이미 적용된 경우](../core-rules/conditions.md): 지속 시간에 더함

[추가 속성](../core-rules/conditions.md): [FreezeDuration](technical/status-properties-freezeduration.md), [MultiplyEffectsByDuration](technical/status-properties-multiplyeffectsbyduration.md)

## 버그

- 이 상태의 중첩은 의도된 것보다 훨씬 많은 상황에서 제거되어, 중첩을 쌓는 것이 거의 불가능하다.
  - 학살자에게서 어떤 종류든 상태가 제거될 때마다 중첩 수가 감소한다. 많은 특성은 자주 적용되고 제거되는 숨겨진 기술적 상태를 수반한다. 특히 [추가 공격](../features/passive/extra-attack.md)으로 하는 모든 공격은 추가 공격을 추적하는 숨겨진 기술적 상태를 적용하고 제거한다. 그 결과 공격하기만 해도 중첩이 감소하며, 첫 중첩을 얻은 직후에 감소하는 경우도 많다.

## 바알의 은혜의 출처

- [학살을 시작하라](../features/actions/let-the-slaughter-begin.md)

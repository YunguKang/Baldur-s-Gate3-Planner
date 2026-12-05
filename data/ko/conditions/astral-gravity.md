---
id: astral-gravity
title_en: Astral Gravity
title_ko: 아스트랄 중력
translation: {status: draft, translator: fable, glossary: 0.5-draft}
section: conditions
source_url: https://bg3.wiki/wiki/Astral_Gravity
source_revision: 446212
source_lastmod: '2026-11-28T13:56:21Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Has stack ID
- No status groups (temp)
- No tick type (temp)
- No stack type (temp)
- Has stack priority
- Has status properties
- Conditions with shared stack IDs
- Conditions
uids:
- CRE_ASTRALPRISON_GRAVITY
- LONG_JUMP
---

# 아스트랄 중력 (Astral Gravity)

**아스트랄 중력**

- 아스트랄계의 중력은 페이룬의 중력과 다르다.
- 영향받은 개체는 [낙하 피해](../core-rules/falling-damage.md)에 [면역](../core-rules/resistances.md)이며 [도약](../features/actions/jump.md) 거리가 3배가 된다.
- [운반 한도](../core-rules/carrying-capacity.md)가 3배가 된다.

## 기술 정보

UID

`CRE_ASTRALPRISON_GRAVITY`

[중첩 ID](../core-rules/conditions.md): `LONG_JUMP`

[중첩 우선순위](../core-rules/conditions.md): 3

[추가 속성](../core-rules/conditions.md): [ApplyToDead](technical/status-properties-applytodead.md), [DisableCombatlog](technical/status-properties-disablecombatlog.md), [IgnoreResting](technical/status-properties-ignoreresting.md)

## 아스트랄 중력 상태를 가진 크리처

- [기므레](../creatures/gimre.md)
- [지디](../creatures/jydi.md)
- [킬라르](../creatures/kilar.md)
- [리릭](../creatures/liric.md)
- [미하이크](../creatures/mihayk.md)
- [미릭](../creatures/miric.md)
- [샤리](../creatures/shari.md)
- [베릭](../creatures/verik.md)

## 중첩 ID가 같은 상태

다음은 [중첩 ID가](../core-rules/conditions.md) `LONG_JUMP`인 상태로, 이 중 하나만 동시에 적용될 수 있다:

| 상태 | 효과 |
|---|---|
| 아스트랄 중력 | • 아스트랄계의 중력은 페이룬의 중력과 다르다.<br>• 영향받은 개체는 [낙하 피해](../core-rules/falling-damage.md)에 [면역](../core-rules/resistances.md)이며 [도약](../features/actions/jump.md) 거리가 3배가 된다.<br>• [운반 한도](../core-rules/carrying-capacity.md)가 3배가 된다. |
| [도약](jump-condition.md) | • [도약](../features/actions/jump.md) 거리가 3배가 된다. |
| [영광스러운 도약의 물약](potion-of-glorious-vaulting-condition.md) | • [도약](../features/actions/jump.md) 거리가 3배가 된다 |

## 간단 미리보기

[낙하 피해](../core-rules/falling-damage.md)에 면역이며 [도약](../features/actions/jump.md) 거리가 3배가 된다.

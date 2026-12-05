---
id: sinister-lord
title_en: Sinister Lord
title_ko: 사악한 군주
translation: {status: draft, translator: fable, glossary: 0.5-draft}
section: conditions
source_url: https://bg3.wiki/wiki/Sinister_Lord
source_revision: 445357
source_lastmod: '2026-11-28T13:56:25Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Has stack ID
- Conditions without sources
- No status groups
- Has tick type
- Has stack type
- Has stack priority
- No status properties
- Conditions with shared stack IDs
- Conditions
uids:
- LOW_CAZADORSPALACE_ASCENSION_BUFF
- LOW_CAZADORSPALACE_SPAWNBUFFS
---

# 사악한 군주 (Sinister Lord)

**사악한 군주**

- 의식이 완성되어 카사도르가 승천했다. 그의 [이동 속도](../core-rules/resources.md)가 영구적으로 7 m (23 ft), [방어력](../core-rules/armour-class.md)이 5 증가하고, 공격과 주문의 피해가 7d10 [사령](../core-rules/damage-types/necrotic.md) 증가하며, 턴마다 [생명력](../core-rules/hit-points.md) 100을 회복한다.

## 기술 정보

UID

`LOW_CAZADORSPALACE_ASCENSION_BUFF`

[중첩 ID](../core-rules/conditions.md): `LOW_CAZADORSPALACE_SPAWNBUFFS`

[지속 시간 감소](../core-rules/conditions.md): 턴 시작 시

[이미 적용된 경우](../core-rules/conditions.md): 현재 효과를 대체

[중첩 우선순위](../core-rules/conditions.md): 8

## 부여:

- **[화염구](../spells/level-3/fireball-cazador.md) (행동 + 3레벨 주문 슬롯)**: 손가락에서 밝은 불꽃을 쏘아 보낸다. 불꽃은 닿는 순간 폭발해 주변의 모든 것을 불태우고 10d6 [화염](../core-rules/damage-types/fire.md) 피해를 준다.

## 비고

- 카사도르의 4번째 턴 시작 시까지 뱀파이어 스폰을 하나도 처리하지 않으면 카사도르가 승천한다.
- 승천하려면 카사도르의 의식에 있는 뱀파이어 스폰이 모두 죽는다. 즉 [아스타리온](../creatures/astarion.md)은 영구적으로 죽으며 되살릴 수 없다.
- 카사도르가 이 형상에 처음 들어서면 주문 슬롯이 모두 보충되고, [전설적 저항](legendary-resistance.md) 충전 횟수가 99로 늘어난다.
- 부여되는 [화염구](../spells/level-3/fireball.md) 주문은 3레벨 주문이지만 5레벨로 시전한 것처럼 10d6 화염 피해를 준다.

## 중첩 ID가 같은 상태

다음 상태는 [중첩 ID](../core-rules/conditions.md) `LOW_CAZADORSPALACE_SPAWNBUFFS`를 공유하며, 이 중 하나만 동시에 적용될 수 있다:

| 상태 | 효과 |
|---|---|
| [의식의 원천](ritual-sources.md) | • 뱀파이어 스폰의 생명력을 흡수한 뒤, 의식의 원천 하나마다 이동이 1 m (3 ft) 증가하고 [임시 생명력](../core-rules/hit-points.md) 10을 받으며 공격과 주문이 1d10 [사령](../core-rules/damage-types/necrotic.md) 피해를 추가로 준다. |
| 사악한 군주 | • 의식이 완성되어 카사도르가 승천했다. 그의 [이동 속도](../core-rules/resources.md)가 영구적으로 7 m (23 ft), [방어력](../core-rules/armour-class.md)이 5 증가하고, 공격과 주문의 피해가 7d10 [사령](../core-rules/damage-types/necrotic.md) 증가하며, 턴마다 [생명력](../core-rules/hit-points.md) 100을 회복한다. |

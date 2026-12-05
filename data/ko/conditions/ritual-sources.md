---
id: ritual-sources
title_en: Ritual Sources
title_ko: 의식의 원천
translation: {status: draft, translator: fable, glossary: 0.5-draft}
section: conditions
source_url: https://bg3.wiki/wiki/Ritual_Sources
source_revision: 445234
source_lastmod: '2026-11-28T13:56:24Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Has stack ID
- No status groups
- Has tick type
- Has stack type
- Has stack priority
- No status properties
- Conditions with shared stack IDs
- Conditions
uids:
- LOW_CAZADORSPALACE_SPAWNBUFF_001
- LOW_CAZADORSPALACE_SPAWNBUFFS
---

# 의식의 원천 (Ritual Sources)

**의식의 원천**

- 의식의 원천 하나마다 이동 거리가 1 m (3 ft) 늘어나고, [임시 생명력](../core-rules/hit-points.md) 10을 얻으며, 공격과 주문이 뱀파이어 스폰의 생명력을 흡수한 뒤 1d10 [사령](../core-rules/damage-types/necrotic.md) 피해를 추가로 준다.

## 기술 정보

UID

`LOW_CAZADORSPALACE_SPAWNBUFF_001`

[중첩 ID](../core-rules/conditions.md): `LOW_CAZADORSPALACE_SPAWNBUFFS`

[지속 시간 감소](../core-rules/conditions.md): 턴 시작 시

[이미 적용된 경우](../core-rules/conditions.md): 현재 효과를 대체

[중첩 우선순위](../core-rules/conditions.md): 1

## 의식의 원천의 출처

- 파티원이나 아군 소환수[*확인 필요*]는 각자 의식의 원 하나를 차지해 이 상태의 중첩을 하나 얻을 수 있다.
- 카사도르는 파티가 막지 않은 모든 활성 의식의 원의 효과를 얻으며, 최대 [이동 속도](../core-rules/resources.md) 7 m (23 ft), [임시 생명력](../core-rules/hit-points.md) 70, [사령](../core-rules/damage-types/necrotic.md) 피해 7d10까지 강화된다.

## 비고

- 스폰을 죽이면 그 스폰의 의식의 원이 영구적으로 비활성화된다.
  - [돕기](../features/actions/help.md) 행동으로 아스타리온을 풀어 주면, 카사도르가 다시 붙잡지 않는 한 그의 의식의 원이 비활성화된다.
- 임시 생명력은 원에서 내려왔다가 다시 올라서면 갱신할 수 있다.
- 스폰 중 셋의 앞에 있는 의식의 원은 추가 강화 효과를 준다:
  - [아스타리온](../creatures/astarion.md) – [의식 흡수: 아스타리온](ritual-drain-astarion.md)
  - [바이올렛](../creatures/violet.md) – [의식 흡수: 바이올렛](ritual-drain-violet.md)
  - [유센](../creatures/yousen.md) – [의식 흡수: 유센](ritual-drain-yousen.md)
- 상태 속성에 나와 있듯이 이 상태는 중첩되지 않는다. 대신 가능한 원천의 수마다 고유한 상태가 하나씩 있다:
  - `LOW_CAZADORSPALACE_SPAWNBUFF_001`
  - `LOW_CAZADORSPALACE_SPAWNBUFF_002`
  - `LOW_CAZADORSPALACE_SPAWNBUFF_003`
  - `LOW_CAZADORSPALACE_SPAWNBUFF_004`
  - `LOW_CAZADORSPALACE_SPAWNBUFF_005`
  - `LOW_CAZADORSPALACE_SPAWNBUFF_006`
  - `LOW_CAZADORSPALACE_SPAWNBUFF_007`

## 의식의 원천 상태인 크리처

- [카사도르 자르](../creatures/cazador-szarr.md)

## 중첩 ID가 같은 상태

[중첩 ID](../core-rules/conditions.md)가 `LOW_CAZADORSPALACE_SPAWNBUFFS`인 상태는 이 중 하나만 동시에 적용될 수 있다:

| 상태 | 효과 |
|---|---|
| 의식의 원천 | • 의식의 원천 하나마다 이동 거리가 1 m (3 ft) 늘어나고, [임시 생명력](../core-rules/hit-points.md) 10을 얻으며, 공격과 주문이 뱀파이어 스폰의 생명력을 흡수한 뒤 1d10 [사령](../core-rules/damage-types/necrotic.md) 피해를 추가로 준다. |
| [사악한 군주](sinister-lord.md) | • 의식이 완성되어 카사도르가 승천했다. 그의 [이동 속도](../core-rules/resources.md)가 영구적으로 7 m (23 ft), [방어력](../core-rules/armour-class.md)이 5 증가하고, 공격과 주문의 피해가 7d10 [사령](../core-rules/damage-types/necrotic.md)만큼 늘어나며, 턴마다 [생명력](../core-rules/hit-points.md) 100을 회복한다. |

## 간단 미리보기

의식의 원천 하나마다 [이동](https://bg3.wiki/wiki/Movement) +1 m (3 ft), 임시 [생명력](https://bg3.wiki/wiki/HP) +10을 얻고, 공격과 주문에 +1d10 [사령](../core-rules/damage-types/necrotic.md) 피해를 얻는다.

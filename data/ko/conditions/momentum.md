---
id: momentum
title_en: Momentum
title_ko: 탄력
translation: {status: draft, translator: fable, glossary: 0.5-draft}
section: conditions
source_url: https://bg3.wiki/wiki/Momentum
source_revision: 447078
source_lastmod: '2026-11-28T13:54:33Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Has stack ID
- No status groups (temp)
- No stack priority (temp)
- Has tick type
- Has stack type
- Has status properties
- Bugs
- Conditions
uids:
- MAG_MOMENTUM
- MAG_MOMENTUM
---

# 탄력 (Momentum)

**탄력**

- 다급함에 이끌려 박차를 가한다. 이 효과의 남은 지속 시간 1턴마다 [이동 속도](../core-rules/resources.md)가 1.5 m (5 ft) 증가한다.
- [포박](restrained.md), [행동 불능](technical/incapacitated-status-group.md), [넘어짐](technical/prone-status-group.md) 상태가 되거나 속도가 느려지면 제거된다.
- **탄력**의 최대 지속 시간: 5턴.

## 기술 정보

UID

`MAG_MOMENTUM`

[중첩 ID](../core-rules/conditions.md): `MAG_MOMENTUM`

[지속 시간 감소](../core-rules/conditions.md): 턴 종료 시

[이미 적용된 경우](../core-rules/conditions.md): 지속 시간에 더함

[추가 속성](../core-rules/conditions.md): [MultiplyEffectsByDuration](technical/status-properties-multiplyeffectsbyduration.md)

## 비고

- [얼리 액세스](../meta/early-access.md) 아이템 [해방의 사슬](../equipment/armour/chain-of-liberation.md)은 탄력과 상호작용했다: 착용자는 턴마다 한 번 탄력의 지속 시간을 1턴 줄여 질주할 수 있었고, [기회 공격](../features/passive/opportunity-attack.md)을 유발하지 않으면서 6 m (20 ft) 직선으로 돌진했다.

## 버그

- `StatusHasStatusGroup()` 검사가 잘못 코딩되어 있어, [감속](slowed.md) 외에는 어떤 상태도 탄력을 조기에 제거하지 않는다.

## 탄력의 출처

- [원소 추진력의 장화](../equipment/footwear/boots-of-elemental-momentum.md)
- [활보의 장화](../equipment/footwear/boots-of-striding.md)
- [경건한 하인의 모자](../equipment/headwear/gibus-of-the-worshipful-servant.md)
- [가속 투구](../equipment/headwear/haste-helm.md)
- [신속한 응수](../equipment/weapons/speedy-reply.md)
- [도약의 장화](../equipment/footwear/springstep-boots.md)
- [박차의 반지](../equipment/rings/spurred-band.md)
- [원소 추진력](../features/passive/elemental-momentum.md)
- [집중된 활보](../features/passive/focused-stride.md)
- [광적인 다급함](../features/passive/frantic-urgency.md)
- [아첨꾼의 경계심](../features/passive/lickspittles-alertness.md)
- [날렵한 공격](../features/passive/nimble-attack.md)
- [순조로운 출발](../features/passive/smooth-start.md)
- [빠른 활보](../features/passive/swift-strides.md)

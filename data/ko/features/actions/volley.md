---
id: volley
title_en: Volley
title_ko: 일제 사격
translation: {status: draft, translator: fable, glossary: 0.5-draft}
section: features/actions
source_url: https://bg3.wiki/wiki/Volley
source_revision: 444718
source_lastmod: '2026-11-28T13:25:05Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Weapon actions
- Ranged weapon attacks
- Actions
uids:
- Target_Volley
properties:
  Cost: Action
  Damage: Normal weapon damage
  Details:
  - Ranged Weapon Attack Roll
  - 'Range: Normal weapon range'
  - 'AoE: 3 m (10 ft) Radius'
  - 'Targets: All non-allied creatures and objects'
---

# 일제 사격 (Volley)

**일제 사격**은 [사냥꾼](../../classes/subclasses/hunter.md) 레인저의 무기 행동이다. 이 능력으로 사냥꾼은 원거리 무기로 단일 대상이 아니라 넓은 범위 안의 모든 적을 공격할 수 있다.

## 설명

마법의 넓은 화살촉 화살과 송곳 화살을 근처의 적들에게 쏟아붓는다.

## 속성

- **비용**: [행동](../../core-rules/resources.md)
- **피해**: 일반 무기 피해
- **세부 정보**
  - 원거리 무기 [명중 굴림](../../core-rules/attacks.md)
  - 사거리: 일반 무기 사거리
  - 효과 범위: 반경 3 m (10 ft)
  - 대상: 아군이 아닌 모든 크리처와 물체

## 기술 정보

UID

`Target_Volley`

주문 플래그

[HasHighGroundRangeExtension](../../spells/technical/hashighgroundrangeextension-spell-flag.md), [IsHarmful](../../spells/technical/isharmful-spell-flag.md)

## 습득 방법

클래스:

- 클래스 레벨 11: [사냥꾼](../../classes/subclasses/hunter.md)

## 비고

- 사실상 일반 원거리 공격 대신 사용하는 행동이다. 파티원은 맞히지 않지만 다른 우호적 NPC는 맞힐 수 있다. 그 점을 빼면 일반 원거리 공격 대신 사용해도 단점이 없다.
- 아이템의 일부 속성은 명중한 모든 크리처에게 적용되지만 일부는 한 크리처에게만 적용된다.
  - 한 크리처만 영향을 받는 경우 어느 크리처가 영향을 받는지에 대한 *단순한* 규칙은 없어 보인다.
  - 어떤 속성이 모든 크리처에게 적용되고 어떤 속성이 한 크리처에게만 적용되는지는 분명하지 않다.
  - 명중한 모든 적에게 적용되는 유용한 속성 일부:
    - [바알의 목걸이](../../equipment/amulets/amulet-of-bhaal.md): 출혈
    - [밴시의 활](../../equipment/weapons/bow-of-the-banshee.md): 공포
    - [두뇌 흡수 장갑](../../equipment/handwear/braindrain-gloves.md): 정신적 피로
    - 모든 [도포제](../../items/consumables/coatings.md). 단, 다음은 제외: [축소의 기름](../../items/consumables/oil-of-diminution.md) (한 크리처만 축소되며, 무기 강화 -1은 모든 굴림에 그대로 적용된다), [억압의 기름](../../items/consumables/oil-of-bane.md), 모든 독소
    - [서리로 뒤덮임](../../conditions/encrusted-with-frost.md)
    - [거인파쇄기](../../equipment/weapons/giantbreaker.md): 비틀거림
    - [억압 타격의 장갑](../../equipment/handwear/gloves-of-baneful-striking.md): 내성 굴림에 1d4 페널티
    - [힘의 장갑](../../equipment/handwear/gloves-of-power.md): 억압
    - [해럴드](../../equipment/weapons/harold.md): 억압
    - [비전 예리함의 투구](../../equipment/headwear/helmet-of-arcane-acuity.md): 비전 예리함
    - [광휘 구체](../../conditions/radiating-orb.md)
    - [악의적인 천둥의 반지](../../equipment/rings/ring-of-spiteful-thunder.md): 멍함
    - [타이탄 시위 활](../../equipment/weapons/titanstring-bow.md): 추가 피해
  - 한 크리처에게만 적용되는 유용한 속성 일부:
    - 다음 [도포제](../../items/consumables/coatings.md): [축소의 기름](../../items/consumables/oil-of-diminution.md) (한 크리처만 축소되며, 무기 강화 -1은 모든 굴림에 그대로 적용된다), [억압의 기름](../../items/consumables/oil-of-bane.md), 모든 독소
    - [화염 예리함의 모자](../../equipment/headwear/hat-of-fire-acuity.md): 비전 예리함
    - [폭풍 후예의 힘의 모자](../../equipment/headwear/hat-of-storm-scions-power.md): 비전 예리함
    - [반향](../../conditions/reverberation.md)
    - [눈보라 반지](../../equipment/rings/snowburst-ring.md): 얼음 지면 효과
- 베타 기간에는 설명이 "근처의 적들에게 화살을 쏟아붓는다."였다. 출시 후 (패치 #2) 이 행동의 설명은 비어 있었고, 패치 #8에서 마침내 현재의 설명으로 갱신되었다.

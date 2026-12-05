---
id: whirlwind-attack
title_en: Whirlwind Attack
title_ko: 회오리 공격
translation: {status: draft, translator: fable, glossary: 0.5-draft}
section: features/actions
source_url: https://bg3.wiki/wiki/Whirlwind_Attack
source_revision: 424840
source_lastmod: '2026-11-28T13:24:36Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Weapon actions
- Melee weapon attacks
- Actions
uids:
- Shout_Whirlwind
properties:
  Cost: Action
  Damage: Normal weapon damage
  Details:
  - Melee Weapon Attack Roll
  - 'AoE: 2 m (7 ft) Radius'
  - 'Targets: All enemies and objects in the AoE'
---

# 회오리 공격 (Whirlwind Attack)

> 이 문서는 사냥꾼 무기 행동에 관한 것이다. 벨름이나 춤추는 산들바람이 부여하는 버전은 [회오리 공격 (무기 행동)](whirlwind-attack-weapon-action.md)을 참조.

**회오리 공격**은 [사냥꾼](../../classes/subclasses/hunter.md) 레인저의 클래스 행동이다. 이 능력으로 사냥꾼은 대상 하나가 아니라 주변의 모든 적을 근접 공격으로 공격할 수 있다.

## 설명

근처의 모든 적을 공격하며, 대상마다 따로 [명중 굴림](../../core-rules/attacks.md)을 합니다.

## 속성

- **비용**: [행동](../../core-rules/resources.md)
- **피해**: 일반 무기 피해
- **세부 정보**
  - 근접 무기 [명중 굴림](../../core-rules/attacks.md)
  - 효과 범위: 2 m (7 ft) 반경
  - 대상: 효과 범위 안의 모든 적과 물체

## 기술 정보

UID

`Shout_Whirlwind`

주문 플래그

[IsHarmful](../../spells/technical/isharmful-spell-flag.md), [IsMelee](../../spells/technical/ismelee-spell-flag.md)

## 습득 방법

클래스:

- 클래스 레벨 11: [사냥꾼](../../classes/subclasses/hunter.md)

## 비고

- 이 공격은 적만 맞히므로 아군 오사를 걱정하지 않고 일반 근접 공격 대신 안전하게 쓸 수 있다. 이 점은 아군에게도 피해를 줄 수 있는 원거리 버전인 [일제 사격](volley.md)과 다르다.
- 반경은 2 m (7 ft)이고, 이에 대응하는 원거리 공격인 일제 사격의 반경은 3 m (10 ft)이다.
- [추가 긴 간격](../../equipment/weapon-properties/extra-reach.md)은 회오리 공격의 반경을 늘리지 않는다.
- 아이템의 일부 속성은 명중한 모든 크리처에게 적용되지만, 일부는 크리처 하나에게만 적용된다.
  - 크리처 하나에게만 적용될 때 어느 크리처가 대상이 되는지에 대한 *단순한* 규칙은 없는 것으로 보인다.
  - 어떤 속성이 모든 크리처에게 적용되고 어떤 속성이 하나에게만 적용되는지는 분명하지 않다.
  - 명중한 모든 적에게 적용되는 유용한 속성의 일부 목록:
    - [바알의 목걸이](../../equipment/amulets/amulet-of-bhaal.md): 출혈
    - [피의 갈증](../../equipment/weapons/bloodthirst.md): 관통 취약
    - [두뇌 흡수 장갑](../../equipment/handwear/braindrain-gloves.md): 정신적 피로
    - [도포제](../../items/consumables/coatings.md). 단 모든 독소, 축소의 기름(축소만 해당하며, 무기 강화 -1은 모든 굴림에 그대로 적용된다), 억압의 기름은 제외
    - [서리로 뒤덮임](../../conditions/encrusted-with-frost.md)
    - [억압 타격의 장갑](../../equipment/handwear/gloves-of-baneful-striking.md): 내성 굴림에 1d4 페널티
    - [힘의 장갑](../../equipment/handwear/gloves-of-power.md): 억압
    - [지옥수염 미늘창](../../equipment/weapons/hellbeard-halberd.md): 중독
    - [비전 예리함의 투구](../../equipment/headwear/helmet-of-arcane-acuity.md): 비전 예리함
    - [톱니 창](../../equipment/weapons/jagged-spear.md): 건강 내성 굴림에 불리점
    - [로비아타의 채찍](../../equipment/weapons/loviatars-scourge.md): 효과 범위 사령 피해
    - [주먹에 취한 녀석](../../equipment/weapons/punch-drunk-bastard.md): 효과 범위 천둥 피해
    - [광휘 구체](../../conditions/radiating-orb.md)
    - [악의적인 천둥의 반지](../../equipment/rings/ring-of-spiteful-thunder.md): 멍함
    - [파쇄된 도리깨](../../equipment/weapons/shattered-flail.md): 치유
    - [서서](../../disambiguation/sussur.md) 무기: 침묵
    - [혼돈의 검](../../equipment/weapons/sword-of-chaos.md): 치유
    - [피부 파열기](../../equipment/weapons/the-skinburster.md): 역장 전도체
    - [절대자의 환영](../../equipment/weapons/vision-of-the-absolute.md): 실명
    - [파도의 삼지창](../../equipment/weapons/trident-of-the-waves.md): 젖음
  - 크리처 하나에게만 적용되는 유용한 속성의 일부 목록:
    - 다음 [도포제](../../items/consumables/coatings.md): 모든 독소, 축소의 기름(축소만 해당하며, 무기 강화 -1은 모든 굴림에 그대로 적용된다), 억압의 기름
    - [화염 예리함의 모자](../../equipment/headwear/hat-of-fire-acuity.md): 비전 예리함
    - [폭풍 후예의 힘의 모자](../../equipment/headwear/hat-of-storm-scions-power.md): 비전 예리함
    - [자연의 올가미](../../equipment/weapons/natures-snare.md): 옭아맴
    - [반향](../../conditions/reverberation.md)
    - [의식 도끼](../../equipment/weapons/ritual-axe.md): 억압
    - [눈보라 반지](../../equipment/rings/snowburst-ring.md): 얼음 지면 효과
    - [들이받기의 지팡이](../../equipment/weapons/staff-of-the-ram.md): 기절

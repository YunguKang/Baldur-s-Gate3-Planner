---
id: the-shadow-itself
title_en: The Shadow Itself
title_ko: 그림자 그 자체
translation: {status: draft, translator: fable, glossary: 0.5-draft}
section: features/passive
source_url: https://bg3.wiki/wiki/The_Shadow_Itself
source_revision: 433950
source_lastmod: '2026-11-28T23:33:08Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Passive item features
- Bugs
- Passive features
uids:
- UNI_DarkUrge_Stealth_Expertise_Passive
properties:
  _: 'Recharge: Per turn'
---

# 그림자 그 자체 (The Shadow Itself)

**그림자 그 자체**는 착용자가 적을 죽일 때마다 착용자를 투명하게 감싸는 지속 효과 특성이다.

## 설명

턴당 1회, 적을 죽이면 태고의 어둠으로 자신을 감싸 2턴 동안 [투명](../../conditions/invisible.md) 상태가 된다.

## 속성

- **세부 정보**

- 재충전: 턴마다

## 기술 정보

UID

`UNI_DarkUrge_Stealth_Expertise_Passive`

속성 플래그: OncePerTurn

스탯 펑터 컨텍스트: `OnDamage`

## 상태: 투명

**[투명](../../conditions/invisible.md)**

지속 시간: 2턴

- [명중 굴림](../../core-rules/attacks.md)에 [이점](../../core-rules/advantage.md)을 받고, 적의 명중 굴림에 [불리점](../../core-rules/advantage.md)을 준다.

투명 상태인 개체가 공격하거나, 다른 주문을 시전하거나, 물체와 상호작용하거나, 행동 또는 추가 행동을 하거나, 피해를 받으면 투명이 일찍 끝난다.

## 습득 방법

부여하는 장비:

- [죽음추적자의 망토](../../equipment/cloaks/the-deathstalker-mantle.md)

## 비고

- **그림자 그 자체**는 턴당 한 번만 발동하며, 캐릭터가 전투 모드에서 적을 직접 죽였을 때만 발동한다. 이 효과를 발동시키지 않는 처치의 예는 다음과 같으며, 이에 한정되지 않는다.
  - 간접 처치. 예를 들어 소이 통을 공격해 그 불로 주변의 적이 타 죽는 경우.[*확인 필요*]
  - 전투 밖에서 활로 저격해 상대를 죽이는 경우.
  - 착용자가 시전한 [단검 구름](../../spells/level-2/cloud-of-daggers.md)으로 죽은 크리처
- [돌아오는 파이크](../../equipment/weapons/returning-pike.md) 같은 '귀환' 무기가 적에게 결정타를 날리면, 무기가 돌아오는 애니메이션 때문에 투명이 일찍 끝난다.
- 어둠의 충동을 오리진으로 플레이하는데 긴 휴식을 마치기 전에 야영지에서 [알피라](../../creatures/alfira.md)나 [퀼](../../creatures/quil-grootslang.md)이 다른 이(예: [아스타리온](../../creatures/astarion.md))에게 죽으면, 다음 날 아침 야영지의 대화 선택지는 플레이어 캐릭터가 죽인 것처럼 진행되고, 셀러리타스도 다음 긴 휴식 때 여전히 찾아오지만 망토를 보상으로 주지는 않는다.

## 버그

- 이 아이템과 [일리시드 능력](../illithid-powers/illithid-powers.md) [약자 도태](../illithid-powers/cull-the-weak.md)가 관련된 버그가 있다. 장착한 캐릭터가 **그림자 그 자체**가 활성화된 상태에서 대상을 죽이면 효과가 발동하지 않는다(또는 즉시 취소된다).
- [명예 모드](../../core-rules/difficulty.md)에서는 [반응](../../core-rules/reactions.md)으로 사용한 [암습](../../disambiguation/sneak-attack-disambiguation.md)의 피해로 크리처를 죽여도(확인 창을 띄우든 자동이든 관계없이) 이 아이템의 투명 효과가 발동하지 않는다. ([명예 모드](../../core-rules/difficulty.md)가 아니거나 단축바에서 [암습](../../disambiguation/sneak-attack-disambiguation.md) 클래스 행동을 사용하면 효과가 올바르게 발동한다.)

---
id: arcane-ward
title_en: Arcane Ward
title_ko: 비전 보호막
translation: {status: draft, translator: fable, glossary: 0.5-draft}
section: features/passive
source_url: https://bg3.wiki/wiki/Arcane_Ward
source_revision: 446530
source_lastmod: '2026-11-29T20:01:12Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Bugs
- Class features
- Passive features
- Sources of damage reduction
uids:
- ArcaneWard
---

# 비전 보호막 (Arcane Ward)

**비전 보호막**은 [방호술 학파](../../classes/subclasses/abjuration-school.md) 위저드의 지속 효과 특성이다. 방호술 주문을 시전하면*[참고: 버그]* 비전 보호막의 충전을 얻어 들어오는 피해를 막는다. 피해를 받을 때마다 피해가 충전 수만큼 줄어들고 충전 수는 1 줄어든다.

## 설명

주문의 잔류 마법이 주위에 보호막을 이루어 위해로부터 지켜 준다.

방호술 주문을 시전할 때마다 보호막의 강도가 그 주문의 레벨만큼 증가하며, 최대치는 위저드 레벨의 2x이다.<br>피해를 받을 때마다 보호막이 자신의 강도만큼 피해를 막고, 강도는 1 감소한다.<br>[긴 휴식](../../core-rules/resting.md)을 할 때마다 보호막의 강도가 초기화되어 위저드 레벨과 같아진다.

## 기술 정보

UID

`ArcaneWard`

속성 플래그: Highlighted

스탯 펑터 컨텍스트: `OnCreate`, `OnLongRest`

## 상태: 비전 보호막

**[비전 보호막](../../conditions/arcane-ward-condition.md)**

- 비전 보호막이 충전 수만큼 피해를 막은 뒤 충전 1을 잃는다. [방호술 주문](../../lists/abjuration.md)을 시전하면 주문의 레벨만큼 충전이 추가된다.

## 습득 방법

클래스:

- 클래스 레벨 2: [방호술 학파](../../classes/subclasses/abjuration-school.md)

## 비고

- 방호술 주문을 시전하면 주문이 실패하더라도 비전 보호막 충전이 회복된다. [주문 반격](../../spells/level-3/counterspell.md)이나 [추방](../../spells/level-4/banishment.md) 같은 주문에서 그런 경우가 생길 수 있다.
- 방호술 주문을 상위 시전하면 비전 보호막 충전이 더 많이 추가된다. 단, [주문 반격](../../spells/level-3/counterspell.md)은 예외다.*[참고: 버그]*
- 비전 보호막은 두루마리와 아이템으로 시전한 주문을 포함해 *모든* 방호술 주문([방패](../../spells/level-1/shield-spell.md) 제외)에서*[참고: 버그]* 충전을 얻는다. 다음이 여기에 포함된다:
  - 위저드의 것이 아닌 방호술 주문(예: [성역](../../spells/level-1/sanctuary.md), [아가시스의 갑옷](../../spells/level-1/armour-of-agathys.md)).
  - 아이템으로 시전하는 주문. 예를 들어 [진정한 사랑의 포옹](../../equipment/rings/true-loves-embrace.md)은 짝이 되는 [진정한 사랑의 손길](../../equipment/rings/true-loves-caress.md) 반지를 아군이 착용하고 있을 때 착용자가 [수호의 유대](../../spells/level-2/warding-bond.md)를 시전할 수 있게 한다.
  - [투사체로부터의 보호](../../spells/level-2/protection-from-missiles.md). [압델의 믿음직한 방패](../../equipment/shields/abdels-trusted-shield.md)나 [불씨 튀는 장갑](../../equipment/handwear/cindersnap-gloves.md)을 장착해야만 쓸 수 있는 2레벨 방호술 주문이다.
  - [워락의](../../classes/warlock.md) [그림자 갑옷](armour-of-shadows.md) 섬뜩한 영창으로 시전한 [마법사의 갑옷](../../spells/level-1/mage-armour.md). 비전 보호막 1을 충전한다. 이를 반복하면 주문 슬롯을 소모하지 않고도 보호막을 최대 레벨까지 충전할 수 있다. 다만 시전할 때마다 갑옷을 장착했다가 해제해야 하므로 시간이 오래 걸린다.

## 버그

- 비전 보호막의 최대 피해 감소량은 항상 20이며, 비전 보호막 충전이 21-24인 11레벨 또는 12레벨 방호술 위저드도 마찬가지다.
- [방패](../../spells/level-1/shield-spell.md)는 방호술 주문이고 주문 슬롯을 소모하는데도 비전 보호막 충전을 주지 않는다.
- [주문 반격](../../spells/level-3/counterspell.md)은 상위 시전하더라도 항상 충전 3을 회복한다.
- 비전 보호막은 지속 시간이 있는 상태로 구현되어 있어서, 이를 충전하려고 시전한 주문이 부여하는 상태로 취급된다. 따라서 방호술 주문을 시전할 때 주문이 부여하는 모든 상태의 지속 시간을 두 배로 늘리는 [변형 마법: 연장 주문](metamagic-extended-spell.md)을 사용하면 비전 보호막의 충전 수*도* 두 배가 된다. 이 두 배 증가는 위저드 클래스 레벨의 두 배라는 상한이 적용된 *뒤에* 일어나므로, 이를 악용하면 클래스 레벨의 *네* 배까지 충전을 얻을 수 있다.
  - 예를 들어 비전 보호막 충전이 7인 소서러 2/위저드 5가 [추방](../../spells/level-4/banishment.md)을 시전하면 충전이 10으로 제한되어야 하지만, 연장 주문을 사용하면 충전이 20이 된다.
  - 다만 비전 보호막이 이렇게 초과 충전된 상태에서, 평소 보호막을 충전하는 방호술 주문을 연장 주문 *없이* 시전하면 다시 위저드 클래스 레벨의 두 배로 제한된다.
  - 이 방법은 [추방](../../spells/level-4/banishment.md), [성역](../../spells/level-1/sanctuary.md), [비전 자물쇠](../../spells/level-2/arcane-lock.md) 등 지속 시간이 제한된 방호술 주문 대부분에 쓸 수 있다. 그러나 [수호의 문양: 수면](../../spells/level-3/glyph-of-warding-sleep.md)은 이 용도로 쓸 수 없다. 수호 함정에는 지속 시간 제한이 없기 때문이다(툴팁에는 지속 시간이 4턴이라고 설명되어 있지만).
- [변형 마법: 연장 주문](metamagic-extended-spell.md)과 관련된 두 번째 버그가 있으며, [이 Reddit 게시글](https://old.reddit.com/r/BG3Builds/comments/1oofgsh/arcane_ward_explot)에 설명된 대로 비전 보호막 충전을 무한히 얻는 데 쓸 수 있다. 이렇게 하려면 위저드에게 비전 보호막 충전이 3 이상 있어야 한다. 그 상태에서 소서러가 피해를 주는 지면 효과나 구름을 만드는 주문(예: [색채 보주: 화염](../../spells/level-1/chromatic-orb-fire.md), [가시 성장](../../spells/level-2/spike-growth.md), [죽음의 구름](../../spells/level-5/cloudkill.md))을 시전한 뒤 연장 주문을 켜 두면, 위저드가 그 주문으로 피해를 받을 때마다 충전 수가 평소처럼 1 줄어든 다음 두 배가 된다. 피해를 받을 때마다 비전 보호막 상태가 충전이 하나 줄어든 채로 다시 부여되고, 그 상태의 원천이 받은 피해의 원천으로 간주되기 때문이다. 즉, 비전 보호막은 현재 연장 주문을 사용 중인 소서러가 시전한 주문이 부여한, 지속 시간이 있는 상태가 되고(충전이 "남은 턴"으로 표현되므로), 그 결과 지속 시간이 두 배가 된다.
  - 이 버그는 주문을 위저드 자신이 시전하든, 소서러로 멀티클래스를 한 위저드가 시전하든, 소서러 파티원이 시전하든 작동한다.
  - 가시 성장처럼 즉시 피해를 주는 지면 효과는 [화염](../../core-rules/surfaces/fire-surface.md) 지면 효과처럼 각 턴이 끝날 때 피해를 주는 지면 효과보다 비전 보호막을 훨씬 빨리 충전한다.
  - 이 두 배 증가 효과로 위저드는 비전 보호막 충전을 [32비트 부호 있는 정수](https://en.wikipedia.org/wiki/32-bit_integer)의 최댓값인 2,147,483,647까지 쌓을 수 있다. 이 시점에서 비전 보호막 충전이 2,147,483,647을 넘으면 [정수 오버플로](https://en.wikipedia.org/wiki/integer_overflow)가 일어나 충전 수가 음수가 되는 경우가 있다.
    - 비전 보호막 충전이 음수가 되면 피해를 받아도 충전 수가 더는 바뀌지 않으며, 보호막은 충전이 1인 것처럼 작동해 피해를 1만 무효화한다.
  - 방호술 주문을 시전하면 보호막이 원래 한도로 초기화된다.
  - 이 버그에 지면 효과나 구름이 반드시 필요한 것은 아니다. 소서러가 연장 주문을 켠 상태에서 방호술 위저드에게 (연장 주문의 영향을 받을 수 있는) 피해 주문을 사용하면 버그가 발동한다. 다만 지면 효과나 구름 주문이 아닌 것은 [마술 점수](../../core-rules/sorcery-point.md)를 빠르게 소모하므로 매우 비효율적이다.
- 위저드의 비전 보호막 충전이 0일 때, 여러 행동이 캐릭터의 위저드 레벨만큼 충전을 회복시킨다. 이 [Reddit 게시글](https://www.reddit.com/r/BG3Builds/comments/1mc8d4l/comment/n5sea6e)에서 확인할 수 있다. 몇 가지 예는 다음과 같다:
  - 특정 주문 시전. 예: [굉음의 칼날](../../spells/level-0/booming-blade.md), [정밀 타격](../../spells/level-0/true-strike.md), [화염 방패](../../spells/level-4/fire-shield.md), [주술](../../spells/level-1/hex.md).
  - 상태를 부여하는 특정 아이템 장착. 예: [샤의 저녁의 창](../../equipment/weapons/shars-spear-of-evening.md), [니룰나](../../equipment/weapons/nyrulna.md). 이 무기들을 던진 뒤 자동으로 다시 장착되는 경우도 포함된다.
  - 특정 상태를 받음. 예: [번개 충전](../../conditions/lightning-charges.md), [역장 전도체](../../conditions/force-conduit.md), [열기](../../conditions/heat.md), [비전 예리함](../../conditions/arcane-acuity.md).
  - 특정 [클래스 행동](../../core-rules/actions.md). 예: 바바리안의 [격노](../actions/rage.md), 비술 기사의 [전쟁 마법](war-magic.md), 전쟁 클레릭의 [전쟁 사제](war-priest.md).
- 비전 보호막을 사용 중인 위저드가 대상을 공격하고, 그 대상이 반응으로 위저드 버전의 [방패](../../spells/level-1/shield-spell.md) 주문을 시전하면, 공격자는 즉시 비전 보호막 충전을 모두 잃는다.

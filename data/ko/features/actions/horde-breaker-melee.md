---
id: horde-breaker-melee
title_en: Horde Breaker (Melee)
title_ko: 무리 파괴자 (근접)
translation: {status: draft, translator: fable, glossary: 0.5-draft}
section: features/actions
source_url: https://bg3.wiki/wiki/Horde_Breaker_(Melee)
source_revision: 448948
source_lastmod: '2026-11-28T13:21:47Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Class actions
- Melee weapon attacks
- Actions
- Bugs
uids:
- Target_HordeBreaker
properties:
  Cost: Action
  Damage: Normal weapon damage
  Details:
  - Melee Weapon Attack Roll
  - 'Range: Normal weapon range'
  - 'AoE: 2 m (7 ft) Radius'
  - 'Recharge: Per turn'
---

# 무리 파괴자 (근접) (Horde Breaker (Melee))

> 참고: [무리 파괴자 (원거리)](horde-breaker-ranged.md)

**무리 파괴자 (근접)**은 [사냥꾼](../../classes/subclasses/hunter.md) 레인저의 클래스 행동이다. 근처의 대상 하나에게 추가로 피해를 줄 수 있게 한다.

## 설명

서로 가까이 서 있는 두 크리처를 대상으로 지정한다. 첫 번째 크리처를 공격하고 두 번째 크리처에게 자유 공격을 한다.

## 속성

- **비용**: [행동](../../core-rules/resources.md)
- **피해**: 일반 무기 피해
- **세부 정보**
  - 근접 무기 [명중 굴림](../../core-rules/attacks.md)
  - 사거리: 일반 무기 사거리
  - 효과 범위: 2 m (7 ft) 반경
  - 재충전: 턴마다

## 기술 정보

UID

`Target_HordeBreaker`

주문 플래그

[IsHarmful](../../spells/technical/isharmful-spell-flag.md), [IsMelee](../../spells/technical/ismelee-spell-flag.md)

## 부여:

- [무리 파괴자 후속 공격 (근접)](horde-breaker-follow-up-melee.md)
- [무리 파괴자 후속 공격 (원거리)](horde-breaker-follow-up-ranged.md)

## 상태: 무리 파괴자 (원천, 상태)

**[무리 파괴자](../../conditions/horde-breaker-source-condition.md)**

지속 시간: 1턴

- 첫 번째 대상 가까이에 있는 두 번째 크리처를 공격할 수 있다.

## 상태: 무리 파괴자 (대상, 상태)

**[무리 파괴자](../../conditions/horde-breaker-target-condition.md)**

지속 시간: 1턴

- 크리처가 후속 공격에 노출된다.

## 습득 방법

클래스:

- 클래스 레벨 3: [사냥꾼](../../classes/subclasses/hunter.md)

## 비고

- 이 행동은 [추가 공격](../passive/extra-attack.md) 및 그와 비슷한 특성을 발동시킨다.
- 공격이 빗나가더라도 대상에게서 2 m (7 ft) 이내에 있는 모든 크리처에게 [무리 파괴자](../../conditions/horde-breaker-target-condition.md) 상태 표식이 붙는다. 사냥꾼은 처음 공격이 근접이었는지 원거리였는지와 관계없이, 표식이 붙은 크리처를 자유 행동으로 공격할 수 있는 무리 파괴자 후속 공격([근접](horde-breaker-follow-up-melee.md) 또는 [원거리](horde-breaker-follow-up-ranged.md))을 한 번 사용할 수 있게 된다.
- 무리 파괴자를 더 자주 활용하려면, [행동](../../core-rules/resources.md) 하나를 통째로 쓰지 않고도 적들을 서로 가까이 옮기는 특성을 사용하면 된다:
  - [밀치기](shove.md)
  - [슬픔의 채찍](../../spells/level-0/sorrowful-lash.md), [밀치기 공격 (타이탄 시위 활)](pushing-attack-titanstring-bow.md), [절대적인 힘](absolute-power.md) 같은 무기 행동과 주문
  - [밀치기 공격 (근접)](pushing-attack-melee.md), [기동 검무 (근접)](mobile-flourish-melee.md), [연타: 밀어내기](flurry-of-blows-push.md), [거인의 장화](boot-of-the-giants.md) 같은 클래스 특성

## 버그

- 원래라면 무리 파괴자의 처음 대상에게 영향을 주어야 할 일부 특성과 장비가, 무리 파괴자의 효과 범위 안에 있는 무작위 크리처에게 발동할 수 있다. 게임은 무리 파괴자의 효과 범위 안에 있는 대상들을 일종의 알파벳순으로 정렬해 누가 영향을 받을지 정하는 것으로 보인다. [암습 (근접)](sneak-attack-melee.md), [암습 (원거리)](sneak-attack-ranged.md), [능력치 흡수](../illithid-powers/ability-drain.md), [신성한 일격: 무기](divine-strike-weapon.md), [머나먼 영역의 행운](../illithid-powers/luck-of-the-far-realms.md)에서 이 현상이 확인되었다.
- 무리 파괴자는 대상에게 [무리 파괴자](../../conditions/horde-breaker-target-condition.md) 상태를 부여하므로, 상태 부여를 조건으로 하는 장비는 항상 발동한다. [비전 시너지의 머리띠](../../equipment/headwear/diadem-of-arcane-synergy.md)와 [냉기 챙 모자](../../equipment/headwear/coldbrim-hat.md)가 여기에 해당한다. [폭풍의 소란 장화](../../equipment/footwear/boots-of-stormy-clamour.md)는 *두 번* 발동하며, 공격이 [필멸의 경고](../passive/mortal-reminder.md)나 [광휘 충격파](radiant-shockwave.md) 같은 특정 특성을 발동시키면 더 여러 번 발동할 수 있다. 위에서 설명한 대로, 폭풍의 소란 장화와 냉기 챙 모자는 무리 파괴자의 효과 범위 안에 있는 예상하지 못한 대상에게 상태를 부여할 수 있다.
- 무리 파괴자는 단일 대상 공격처럼 보이지만, 실제로는 효과 범위 안의 모든 적에게 "보이지 않는 공격"(전투 기록에 표시되지 않는 공격)을 굴리고, 게임은 그 결과(명중, 빗나감, 치명타)를 판정한다. 게임의 능력 대부분은 피해를 주어야 부가 효과가 발동하므로, 이 명중 굴림은 대개 아무 일도 일으키지 않는다. 그러나 피해 없이도 발동하는 특성과 장비가 일부 있으며, 무리 파괴자는 효과 범위 안의 모든 대상에게 이런 효과를 발동시킨다.
  - 무리 파괴자의 보이지 않는 공격에 명중했을 때, 적에게 상태를 피하기 위한 내성 굴림을 강제하는 무기:
    - – [절대자의 환영](../../equipment/weapons/vision-of-the-absolute.md) ([실명](../../conditions/blinded.md))
    - – [밴시의 활](../../equipment/weapons/bow-of-the-banshee.md) ([공포](../../conditions/frightened.md))
    - – [서서 대검](../../equipment/weapons/sussur-greatsword.md) ([침묵](../../conditions/silenced.md))
    - – [들이받기의 지팡이](../../equipment/weapons/staff-of-the-ram.md) ([기절](../../conditions/stunned.md), 턴당 적 1명으로 제한)
    - – [뒤틀린 참나무 지팡이](../../equipment/weapons/twisted-oak-crook.md) ([얽힘](../../conditions/entangled.md))
    - – [해로운 자](../../equipment/weapons/the-baneful.md) ([억압](../../conditions/bane-condition.md), 결속된 경우)
    - 위 무기들과 달리, [감시자의 인도](../../equipment/weapons/the-watchers-guide.md)를 사용한 무리 파괴자 공격은 보이지 않는 공격이 *빗나간* 모든 적에게 [정밀 타격](../../conditions/true-strike-condition.md)을 부여한다.
    - 이 동작은 바람직하지 않을 수 있다. 예를 들어 [보이지 않는 위협](../../equipment/weapons/unseen-menace.md)은 보이지 않는 공격이 빗나가면 [투명 무기](../../conditions/invisible-weapon-condition.md)를 잃고, 그에 따라 명중 굴림의 이점도 잃는다. 명중 굴림을 더 많이 하므로, 이 상태를 잃을 확률은 무리 파괴자를 쓰지 않을 때보다 높다.
  - 일부 무기는 무리 파괴자를 사용할 때 보이지 않는 공격으로 여러 캐릭터에게 실제 피해를 줄 수 있으며, 피해를 받은 캐릭터는 [도포제](../../items/consumables/coatings.md) 같은 라이더 효과의 영향도 받는다:
    - [쥐 방망이](../../equipment/weapons/rat-bat.md), [첫 피의 소검](../../equipment/weapons/shortsword-of-first-blood.md), [준비](prepare.md) 행동을 사용하는 무기는 효과 범위 안의 모든 대상에게 영향을 준다(뒤의 두 가지는 [명예 모드](../../core-rules/difficulty.md)에서 작동하지 않는다).
    - [결투가의 특권](../../equipment/weapons/duellists-prerogative.md)은 [시드는 베기](../passive/withering-cut.md) 반응으로 추가 대상을 최대 둘까지 명중시킨다.
    - [끈기](../passive/tenacity.md) 반응을 사용하는 무기는 빗나갔을 때 추가 대상 하나에게 영향을 줄 수 있다.
    - [용맹한 피해](valiant-damage.md)는 추가 대상 하나에게 피해를 줄 수 있고, [신성한 강타](divine-smite.md)는 한 번의 공격으로 여러 대상에게 피해를 줄 수 있다(주문 슬롯을 여러 개 소모). 이 특성들은 어떤 무기와도 함께 쓸 수 있으며, 위의 무기들과 조합할 수도 있다.
  - 보이지 않는 명중 굴림의 결과에 따라, 무리 파괴자의 효과 범위 안에 있는 대상마다 한 번씩 발동할 수 있는 비피해 특성도 있다:
    - 결과와 무관하게: [검의 노래 치유 충전](../../conditions/bladesong-healing-charge.md), [야수의 형상: 울버린](../passive/aspect-of-the-beast-wolverine.md), [기동성: 기회 공격 회피](../passive/mobile-evade-opportunity-attack.md), [화려한 발놀림](../passive/fancy-footwork.md)
    - 명중 시: [위험한 내기](../illithid-powers/perilous-stakes.md), [심문관의 힘](inquisitors-might.md) ([멍함](../../conditions/dazed.md)만 해당), [주술 무기](../../conditions/hexed-weapon.md) ([헥스블레이드의 저주](../../conditions/hexblades-curse-condition.md)의 효과도 포함)
    - 치명타 시: [필멸의 경고](../passive/mortal-reminder.md), [대형 무기의 달인: 추가 공격](../passive/great-weapon-master-bonus-attack.md)
- 상태 확인 버그 때문에, 무리 파괴자는 사용한 다음 턴에 비활성화될 수 있다. 캐릭터가 조금이라도 이동하거나 무리 파괴자 아이콘의 위치를 바꾸면(키보드와 마우스는 단축바에서, 컨트롤러는 원형 메뉴에서) 게임이 무리 파괴자를 사용할 수 있는지 다시 확인하여 다시 활성화한다.

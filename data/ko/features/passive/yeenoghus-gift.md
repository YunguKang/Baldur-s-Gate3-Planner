---
id: yeenoghus-gift
title_en: Yeenoghu's Gift
title_ko: 예노그후의 선물
translation: {status: draft, translator: fable, glossary: 0.5-draft}
section: features/passive
source_url: https://bg3.wiki/wiki/Yeenoghu's_Gift
source_revision: 438853
source_lastmod: '2026-11-28T13:23:51Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Passive item features
- Bugs
- Passive features
uids:
- PLA_ConflictedFlind_Flail_Broken_Passive
---

# 예노그후의 선물 (Yeenoghu's Gift)

**[예노그후](https://forgottenrealms.fandom.com/wiki/Yeenoghu)의 선물**은 착용자가 계속 공격하지 않으면 광기에 빠지게 하는 지속 효과 특성이다.

## 설명

이 무기로 적을 명중시키면 착용자가 1d6 [생명력](../../core-rules/hit-points.md)을 회복합니다. 하지만 매 턴 적을 계속 명중시키지 않으면 [광기](../../conditions/madness.md)에 빠질 수 있습니다.

이 아이템을 통한 치유는 치유에 반응하는 다른 지속 효과를 발동시키지 않습니다.

## 기술 정보

UID

`PLA_ConflictedFlind_Flail_Broken_Passive`

스탯 펑터 컨텍스트: `OnDamage`

## 상태: 예노그후의 축복

**[예노그후의 축복](../../conditions/yeenoghus-blessing.md)**

지속 시간: 1턴

- 폭력을 향한 욕망을 채웠다.
- [예노그후의 선물](https://bg3.wiki/wiki/Yeenoghu's_Gift_(Passive_Feature))이 영향받는 크리처를 [광기](../../conditions/madness.md)에 빠뜨리지 않는다.

## 상태: 예노그후의 선물

**[예노그후의 선물](../../conditions/yeenoghus-gift-condition.md)**

지속 시간: 6턴

- 살육에 굶주려 있다.
- 영향받는 개체는 자기 턴이 끝날 때까지 적에게 피해를 주지 못하면 2턴 동안 [광기](../../conditions/madness.md)에 빠질 수 있다.

## 습득 방법

다음 무기가 부여한다:

- [파쇄된 도리깨](../../equipment/weapons/shattered-flail.md)

## 비고

- [파쇄된 도리깨](../../equipment/weapons/shattered-flail.md)로 크리처를 명중시키면 착용자는 6턴 동안 **예노그후의 선물**을 얻는다. 지속 시간 동안, 파쇄된 도리깨를 사용한 근접 무기 공격으로 적을 명중시키지 못한 턴이 끝날 때마다 [난이도](../../core-rules/dice-rolls.md) 10 [지혜](../../core-rules/abilities/wisdom.md) [내성 굴림](../../core-rules/saving-throws.md)에 성공해야 하며, 실패하면 1턴 동안 **광기**에 빠진다.
  - 이 무기의 착용자가 하는 [내성 굴림](../../core-rules/saving-throws.md)은 전투 기록에 나타나지 않지만, 착용자가 *파쇄된 도리깨를 사용한 근접 무기 공격으로 적에게 피해를 주지 못한* 턴이 끝날 때마다 실제로 굴려진다.
  - **예노그후의 선물**의 지속 시간은 적을 다시 명중시켜도 갱신되지 않는다. 기본 6턴 동안만 지속되며 그 뒤에 다시 적용될 수 있다.
- **광기** 상태인 동안 착용자는 통제할 수 없게 되어 아군을 포함한 주변 모든 크리처에게 적대적이 되며, 쓸 수 있는 수단을 모두 동원해 해를 입힌다. 소지품의 강력한 [탄약](https://bg3.wiki/wiki/Ammunition)이나 [소모품](../../items/consumables/consumables.md)을 쓰거나, 높은 레벨의 [주문](../../spells/spells.md)을 시전하거나, 아군을 [밀쳐](../actions/shove.md) 죽음에 이르게 할 수도 있다.
- 전투 기록에는 "타브가 자신을 치유..."라고 나오지만, 이 치유는 [원조와 위안의 장화](../../equipment/footwear/boots-of-aid-and-comfort.md), [속삭이는 약속](../../equipment/rings/the-whispering-promise.md), [무리어미의 복수](../../equipment/amulets/broodmothers-revenge.md)처럼 캐릭터의 치유에 발동하는 다른 아이템을 발동시키지 *않는다*.
- 착용자는 *피해가 들어갈 때마다* 치유된다. 따라서 [굉음의 칼날](../../spells/level-0/booming-blade.md)이나 [신성한 강타](../actions/divine-smite.md)(및 다른 [강타](../../spells/other/smite.md) 주문)처럼 여러 피해 유형을 주는 공격이나, [참격 곡예 (근접)](../actions/slashing-flourish-melee.md)처럼 여러 대상에게 피해를 주는 공격의 경우 착용자는 여러 번 치유된다.
- 파쇄된 도리깨를 던지면 치유가 발동하지 않으며, 예노그후의 선물도 예노그후의 축복도 얻지 못한다.

## 버그

- 예노그후의 선물을 얻으려면 [파쇄된 도리깨](../../equipment/weapons/shattered-flail.md)를 사용한 근접 무기 공격으로 적에게 피해를 주어야 한다. 그런데도 파쇄된 도리깨와 예노그후의 선물의 설명에는 각각 적을 명중시키거나 적에게 피해를 주기만 하면 된다고 적혀 있다.

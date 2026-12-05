---
id: bulwark-rebuke
title_en: Bulwark Rebuke
title_ko: 방벽의 질책
translation: {status: draft, translator: fable, glossary: 0.5-draft}
section: features/actions
source_url: https://bg3.wiki/wiki/Bulwark_Rebuke
source_revision: 388810
source_lastmod: '2026-11-28T13:27:50Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Class actions
- Strength saving throws
- Reactions
- Sources of Force damage
uids:
- Target_Legendary_ShieldBlow_Riposte
properties:
  Cost: Reaction
  'Damage: 2~8': 2d4 Force
  Details:
  - 'STR Save (Spell save DC) (On Save: Target still takes 1d4 Force damage but is not knocked Prone.)'
  - 'Melee: 1.5 m (5 ft)'
---

# 방벽의 질책 (Bulwark Rebuke)

**방벽의 질책**은 [강자의 질책](../passive/rebuke-of-the-mighty.md) 지속 효과 특성으로 얻는 반응으로, 자신을 명중시킨 적에게 반격해 피해를 주고 [넘어짐](../../conditions/prone.md) 상태로 만든다.

## 설명

적이 근접 공격으로 당신을 명중시키면, 그 적에게 2d4 [역장](../../core-rules/damage-types/force.md) 피해를 주고 [넘어짐](../../conditions/prone.md) 상태로 만들 수 있습니다.

크리처가 [내성 굴림](../../core-rules/saving-throws.md)에 성공하면 절반의 피해를 받습니다.

## 속성

- **비용**: [반응](../../core-rules/resources.md)
- **피해: 2~8**: 2d4 [역장](../../core-rules/damage-types/force.md)
- **세부 정보**
  - [근력](../../core-rules/abilities/strength.md) [내성 굴림](../../core-rules/saving-throws.md) ([주문 내성 난이도](../../core-rules/dice-rolls.md)) (내성 성공 시: 대상은 여전히 1d4 [역장](../../core-rules/damage-types/force.md) 피해를 받지만 [넘어짐](../../conditions/prone.md) 상태가 되지 않는다.)
  - 근접: 1.5 m (5 ft)

## 기술 정보

UID

`Target_Legendary_ShieldBlow_Riposte`

주문 플래그

IsDefaultWeaponAction, [IsHarmful](../../spells/technical/isharmful-spell-flag.md), [IsMelee](../../spells/technical/ismelee-spell-flag.md)

## 상태: 넘어짐

**[넘어짐](../../conditions/prone.md)**

지속 시간: 1턴

- 이동할 수 없고 [행동](../../core-rules/resources.md), [추가 행동](../../core-rules/resources.md), [반응](../../core-rules/resources.md)을 할 수 없으며, [근력](../../core-rules/abilities/strength.md) 및 [민첩](../../core-rules/abilities/dexterity.md) [내성 굴림](../../core-rules/saving-throws.md)에 [불리점](../../core-rules/advantage.md)을 받는다.
- 넘어짐 상태인 크리처에 대한 공격은 그 크리처로부터 3 m (10 ft) 이내에서 하면 [이점](../../core-rules/advantage.md)을 받는다.
- 넘어짐 상태인 크리처가 일어나려면 [이동 속도](../../core-rules/resources.md)의 절반을 써야 한다.
- 넘어짐 상태가 되면 [집중](../../core-rules/concentration.md)이 즉시 끝난다.
- 크리처가 자기 턴에 넘어짐 상태가 되면 그 턴은 즉시 끝난다.

## 습득 방법

아이템으로 부여:

- [비코니아의 걸어다니는 요새](../../equipment/shields/viconias-walking-fortress.md)

## 비고

- 넘어짐 상태를 적용하는 내성 굴림은 착용자의 주문 내성 난이도를 기준으로 하므로, 방벽의 질책은 무기 전투 위주의 캐릭터보다 시전자에게 더 효과적이다.

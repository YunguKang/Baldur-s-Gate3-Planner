---
id: battlemages-power
title_en: Battlemage's Power
title_ko: 전투마법사의 힘
translation: {status: draft, translator: fable, glossary: 0.5-draft}
section: features/passive
source_url: https://bg3.wiki/wiki/Battlemage's_Power
source_revision: 432109
source_lastmod: '2026-11-28T13:25:52Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Passive item features
- Bugs
- Passive features
uids:
- MAG_Gish_ArcaneAcuity_Gloves_Passive
properties:
  _: 'Recharge: Per attack'
---

# 전투마법사의 힘 (Battlemage's Power)

**전투마법사의 힘**은 지속 효과 특성으로, 사용자가 무기 공격 주문으로 적에게 피해를 줄 때마다 사용자의 주문 시전을 강화한다.

## 설명

무기를 사용하는 주문이나 소마법으로 대상을 명중시키면 [비전 예리함](../../conditions/arcane-acuity.md)을 얻습니다.

## 속성

- **세부 정보**

- 재충전: 공격마다

## 기술 정보

UID

`MAG_Gish_ArcaneAcuity_Gloves_Passive`

속성 플래그: OncePerAttack

스탯 펑터 컨텍스트: `OnStatusApply`

## 상태: 비전 예리함

**[비전 예리함](../../conditions/arcane-acuity.md)**

지속 시간: 2턴

- 영향을 받는 개체는 남은 턴 하나당 주문 [명중 굴림](../../core-rules/attacks.md)과 주문 [난이도](../../core-rules/dice-rolls.md)에 +1 보너스를 받는다.
- 개체가 피해를 받을 때마다 지속 시간이 2 줄어든다.

## 습득 방법

다음 장비가 부여한다:

- [전투마법사의 힘 장갑](../../equipment/handwear/gloves-of-battlemages-power.md)

## 비고

- 이 효과를 발동시킬 수 있는 주문은 다음과 같다:
  - 모든 [강타](../../spells/other/smite.md) 주문(그리고 [신성한 강타](../actions/divine-smite.md)도 포함). 강타 주문을 시전한 뒤 반응으로 신성한 강타를 쓰면 전투마법사의 힘이 두 번 발동한다.
  - [굉음의 칼날](../../spells/level-0/booming-blade.md)
  - [올가미 타격 (근접)](../../spells/level-1/ensnaring-strike-melee.md)과 [올가미 타격 (원거리)](../../spells/level-1/ensnaring-strike-ranged.md)
  - [가시 우박](../../spells/level-1/hail-of-thorns.md)
  - 영구적이지 않은 일반 [화염 검](../../spells/level-2/flame-blade.md)을 주 무기 손에 들고 있는 동안 준 모든 피해. 피해의 출처는 무기 공격, 주문 피해([마법 화살](../../spells/level-1/magic-missile.md)의 화살 하나하나 포함), 심지어 [연소](../../conditions/burning.md) 같은 상태 효과의 피해 등 무엇이든 된다. 소환한 무기가 보조 손에 있으면 그 무기로 공격하더라도 전투마법사의 힘은 발동하지 않는다.
  - [그림자 검 (무기)](../../equipment/weapons/shadow-blade-weapon.md)을 사용한 무기 공격

## 버그

- 전투마법사의 힘은 게임에서 가장 복잡하고 직관에 어긋나는 동작을 보이는 특성 가운데 하나로 보이며, 그래서 무엇이 실제로 버그인지 가려내기 어렵다는 점을 알아 두자.
  - 영구적이지 않은 일반 화염 검을 주 무기 손에 들고 있는 동안 준 모든 피해가 전투마법사의 힘을 발동시킨다. 피해의 출처는 무기 공격, 주문 피해([마법 화살](../../spells/level-1/magic-missile.md)의 화살 하나하나와 [섬뜩한 파동](../../spells/level-0/eldritch-blast.md)의 파동 하나하나 포함), 심지어 [연소](../../conditions/burning.md) 같은 상태 효과의 피해 등 무엇이든 된다. 소환한 무기가 보조 손에 있으면 그 무기로 공격하더라도 전투마법사의 힘은 발동하지 않는다. 이는 해당 주문으로 소환한 일반적인 임시 화염 검에서만 작동하고, [용병 악용](../../spells/level-2/flame-blade.md)으로 얻은 영구 화염 검에서는 작동하지 않는다. 예전에는 그림자 검을 주 무기 손에 들고 있을 때도 이 효과가 작동했지만, 패치 8 이후의 핫픽스에서 제거되었다.
  - 전투마법사의 힘은 [메피스토펠레스 티플링](../../races/tiefling.md) 버전의 화염 검과는 작동하지 않는다. 이 버전에는 `ArcaneAcuityGlovesCondition().khn` 스크립트에 나열되지 않은 다른 상태가 적용되기 때문이다.
  - [치유 물약](../../items/consumables/potions.md)과 [수류탄](../../items/consumables/grenades.md)을 [던지면](../actions/throw.md) 어떤 대상도 맞히지 않아도 전투마법사의 힘이 발동한다.
  - 반응 강타는 그것을 유발한 공격이 예리함을 주었을 때에만 예리함을 준다. 원래 공격이 전투마법사의 힘을 발동시켰다면 반응 강타가 한 번 더 발동시켜 총 +4 예리함이 된다.
  - 다음은 모두 예리함을 준다:
    - [죽음의 구름](../../spells/level-5/cloudkill.md)과 [화염 벽](../../spells/level-4/wall-of-fire.md) 같은 지속형 효과 범위 주문 효과
    - 착용자가 준 것으로 처리되는 피해를 입히는 게임 내 모든 상태가 전투마법사의 힘을 발동시킨다. 예를 들어 [연소](../../conditions/burning.md)와 [감전](../../conditions/electrocuted.md)이 있다.
    - 착용자가 일으킨 낙하 피해
    - [성스러운 창의 투구](../../equipment/headwear/holy-lance-helm.md) 같은 일부 기타 효과
  - 반격 효과는 전투마법사의 힘을 발동시키지 않는다.
    - 여기에는 [아가시스의 갑옷](../../spells/level-1/armour-of-agathys.md)과 [화염 방패](../../spells/level-4/fire-shield.md) 같은 `onHit` 효과, [살점 용해 망토](../../equipment/cloaks/fleshmelter-cloak.md) 같은 `onDamage` 효과, [타오르는 응징의 방패](../../equipment/shields/shield-of-scorching-reprisal.md) 같은 `onMiss` 효과가 포함된다.
  - 전투마법사의 힘에는 `OncePerAttack` 제한이 있도록 의도되어 있다. 즉 피해를 주는 사건 하나당 한 번만 예리함을 주어야 한다. 그러나 OncePerAttack 제한은 플레이어 캐릭터가 게임 내 개체를 대상으로 하는 효과를 수행할 때마다 초기화되며, 그 개체가 적이든 아군이든 착용자 자신이든 상관없다.
    - 여기에는 일반 공격뿐 아니라 [질주](../actions/dash.md)와 [격노](../actions/rage.md) 같은 자신 대상 능력도 포함된다.
    - 또한 (내부 코드 때문에) 게임이 "공격"으로 간주하는 효과도 포함된다. 예: 공연 행동 사용(전투 중 포함), [지각 있는 부적](../../disambiguation/sentient-amulet.md)과 대화(전투 중 포함), 능력 판정 버전의 [행운 비틀기](../actions/bend-luck.md)로 누군가를 대상으로 삼기, 기회 공격 유발(단, 착용자가 그 공격으로 피해를 받으면 예리함을 2 잃는다).
  - 폭발도 장갑의 공격당 한 번 제한을 초기화한다. 여기에는 [하마르흐라프트](../../equipment/weapons/hamarhraft.md)와 [빛나는 갑옷](../../equipment/armour/luminous-armour.md)의 효과 범위 "폭발"뿐 아니라 [연금술사의 불](../../items/consumables/alchemists-fire.md)과 [부식성 구근](../../items/consumables/caustic-bulb.md) 같은 수류탄도 포함된다.

## 각주

`Mods/Shared/Scripts/thoth/helpers/CommonConditions.khn`에 있는 `ArcaneAcuityGlovesCondition()`의 정의에서:

코드 보기

```
function ArcaneAcuityGlovesCondition()
	return IsSmiteSpells()
	| SpellId('Target_BoomingBlade_ClassSpell')
	| IsSpellChildOrVariantFromContext('Target_BoomingBlade_ClassSpell')
	| SpellId('Target_BoomingBlade')
	| IsSpellChildOrVariantFromContext('Target_BoomingBlade')
	| SpellId('Target_EnsnaringStrike')
	| SpellId('Projectile_EnsnaringStrike')
	| IsSpellChildOrVariantFromContext('Target_EnsnaringStrike')
	| IsSpellChildOrVariantFromContext('Projectile_EnsnaringStrike')
	| SpellId('Projectile_HailOfThorns')
	| IsSpellChildOrVariantFromContext('Projectile_HailOfThorns')
	| HasStatus('FLAME_BLADE',GetActiveWeapon()) 
	| HasStatus('FLAME_BLADE_4',GetActiveWeapon())
	| HasStatus('FLAME_BLADE_6',GetActiveWeapon())
	| HasStatus('SHADOW_BLADE',GetActiveWeapon())
	| (IsSpell() & IsWeaponAttack())
end

```

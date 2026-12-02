---
id: eldritch-blast
title_en: Eldritch Blast
title_ko: 섬뜩한 파동
translation: {status: draft, translator: fable, glossary: 0.4-draft}
section: spells/level-0
source_url: https://bg3.wiki/wiki/Eldritch_Blast
source_revision: 431000
source_lastmod: '2026-11-28T13:21:47Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Actions with unspecified attack roll type
- Spells
- Cantrips
- Evocation spells
- Spells that gain benefits at higher levels
- Actions
- Sources of Force damage
- Actions that push or pull
uids:
- Projectile_EldritchBlast
properties:
  Cost: Action
  'Damage: 1~10': 1d10 Force
  Details:
  - Attack Roll
  - 'Range: 18 m (60 ft)'
  - 'Pushes: 4.5 m (15 ft) (with Repelling Blast)'
---

# 섬뜩한 파동 (Eldritch Blast)

**섬뜩한 파동**은 [소마법 (방출술)](../spells.md)이다. 주문시전자가 [역장](../../core-rules/damage-types/force.md) 피해를 주는 에너지 광선을 쏠 수 있으며, 워락의 능력으로 강화할 수 있다.

## 설명

파직거리는 에너지 광선을 만들어 낸다. 대상에게 1d10 [역장](../../core-rules/damage-types/force.md) 피해를 준다.

## 속성

- **비용**: [행동](../../core-rules/resources.md)
- **피해: 1~10**: 1d10 [역장](../../core-rules/damage-types/force.md)
- **세부 정보**
  - [명중 굴림](../../core-rules/attacks.md)
  - 사거리: 18 m (60 ft)
  - 밀어냄: 4.5 m (15 ft) ([격퇴의 파동](../../features/passive/repelling-blast.md) 보유 시)

## 상위 레벨에서

특정 캐릭터 레벨에서 피해가 증가하는 다른 소마법과 달리, 섬뜩한 파동은 상위 레벨에서 광선을 여러 발 만든다.

광선마다 1d10 (1~10) [역장](../../core-rules/damage-types/force.md)

- [캐릭터 레벨](../../core-rules/character-level.md) 5에 광선 **2**발
- 캐릭터 레벨 10에 광선 **3**발

광선으로 크리처 하나를 대상으로 삼을 수도 있고 여럿을 대상으로 삼을 수도 있다. 광선마다 [명중 굴림](../../core-rules/attacks.md)을 따로 굴리며, 선택한 [섬뜩한 영창](../../features/other/eldritch-invocation.md)의 영향을 받는다(자세한 내용은 비고 참조).

## 기술 정보

UID

`Projectile_EldritchBlast`

주문 플래그

[AddFallDamageOnLand](https://bg3.wiki/wiki/AddFallDamageOnLand_(spell_flag)), DisplayDamageModifiers, [HasHighGroundRangeExtension](https://bg3.wiki/wiki/HasHighGroundRangeExtension_(spell_flag)), [HasSomaticComponent](https://bg3.wiki/wiki/HasSomaticComponent_(spell_flag)), [HasVerbalComponent](https://bg3.wiki/wiki/HasVerbalComponent_(spell_flag)), [IsHarmful](https://bg3.wiki/wiki/IsHarmful_(spell_flag)), [IsSpell](https://bg3.wiki/wiki/IsSpell_(spell_flag)), [RangeIgnoreVerticalThreshold](https://bg3.wiki/wiki/RangeIgnoreVerticalThreshold_(spell_flag))

## 습득 방법

클래스:

- 클래스 레벨 1: [워락](../../classes/warlock.md)
- 클래스 레벨 6: [전승 학파](../../classes/subclasses/college-of-lore.md) ([마법의 비밀](../../features/other/magical-secrets.md)을 통해)
- 클래스 레벨 10: [바드](../../classes/bard.md) ([마법의 비밀](../../features/other/magical-secrets.md)을 통해)

재주로 부여: [마법 입문자: 워락](../../features/passive/magic-initiate-warlock.md), [주문 저격수](../../features/passive/spell-sniper.md)

사용하는 크리처: [절대자 심문관](https://bg3.wiki/wiki/Absolute_Questioner), [볼트](https://bg3.wiki/wiki/Bolt), [델버덴](../../creatures/delverdenn.md), [고블린 워락](https://bg3.wiki/wiki/Goblin_Warlock), [그리즈](../../creatures/greez.md), [거크](https://bg3.wiki/wiki/Gurk), [헬식](../../creatures/helsik.md), [자신](https://bg3.wiki/wiki/Jasin), [지빈 미즈림](https://bg3.wiki/wiki/Jivin_Mizzrym), [계약 분열자](https://bg3.wiki/wiki/Pactsplitter), [수메라](https://bg3.wiki/wiki/Sumera), [츠카안](../../creatures/tskaan.md), [터드](https://bg3.wiki/wiki/Tud), [즈렐](../../creatures/zrell.md)

그 밖의 습득 방법:

- [위저드](../../classes/wizard.md)가 주문책에 [필사](../../core-rules/transcribing-scrolls.md)할 수 있는 두루마리는 없다.

## 비고

- [강력한 로브](../../equipment/armour/potent-robe.md)의 이점과 [번개 충전](../../conditions/lightning-charges.md), [섬뜩한 영창](../../features/other/eldritch-invocation.md)([고통의 파동](../../features/passive/agonising-blast.md)이나 [격퇴의 파동](../../features/passive/repelling-blast.md) 등) 같은 여러 효과는 광선마다 적용된다.
  - [격퇴의 파동](../../features/passive/repelling-blast.md)은 광선마다 적용되지만, 한 번의 시전으로 크리처를 밀쳐 낼 수 있는 것은 한 번뿐이다.
- [주술](../level-1/hex.md)에 걸린 대상은 광선 *하나하나*에서 추가로 1d6 [사령](../../core-rules/damage-types/necrotic.md) 피해를 받는다.
- [주문 반격](../level-3/counterspell.md)의 대상이 될 수 있다.
- [죽음 방비](../level-4/death-ward.md) 같은 효과가 걸린 같은 크리처에게 광선 공격을 여러 번 가할 때, 1번째 공격이 죽음 방비가 활성화된 크리처를 [쓰러짐](../../conditions/downed.md) 상태로 만들기에 충분하다면, 2번째 공격은 죽음 방비가 발동하기 전에 적용되는 것으로 보인다. 즉 광선 공격 2번 뒤에 크리처는 죽음 방비를 잃지만 생명력 1HP로 남는다.
  - 처음 공격이 광선 3발이면 크리처는 2번째 공격에 쓰러지고 3번째 공격에 다시 맞아 실제로 죽는다.
  - 죽음 방비가 걸린 파티원의 경우 실제로 죽으려면 (광선) 공격을 6번 받아야 한다. 방비를 깨는 데 2번, 쓰러지는 데 1번, [죽음 내성 굴림](../../core-rules/death-saving-throw.md) 3번을 실패하는 데 3번이다. 이 효과는 [마법 화살](../level-1/magic-missile.md)과 [작열 광선](../level-2/scorching-ray.md)처럼 여러 번 적용되는 공격 전부에 해당하는 것으로 보인다([4.1.1.3669438](../../meta/patch-notes.md) 기준).
- 섬뜩한 파동의 영창은 **Dolor**로, 라틴어로 *"고통/비통"*이라는 뜻이다.

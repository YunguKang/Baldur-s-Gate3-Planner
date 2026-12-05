---
id: prone
title_en: Prone
title_ko: 넘어짐
translation: {status: draft, translator: fable, glossary: 0.5-draft}
section: conditions
source_url: https://bg3.wiki/wiki/Prone
source_revision: 445005
source_lastmod: '2026-11-28T13:54:33Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Suppressed condition sources
- Legacy condition section
- No stack ID
- Has status groups
- Has tick type
- No stack type
- No stack priority
- Has status properties
- Conditions
uids:
- PRONE
---

# 넘어짐 (Prone)

> "넘어짐"은 이 문서로 연결된다. 상태 그룹은 [넘어짐 (상태 그룹)](technical/prone-status-group.md) 문서를 참고.

**넘어짐**

- 이동하거나 [행동](../core-rules/resources.md), [추가 행동](../core-rules/resources.md), [반응](../core-rules/resources.md)을 할 수 없으며, [근력](../core-rules/abilities/strength.md) 및 [민첩](../core-rules/abilities/dexterity.md) [내성 굴림](../core-rules/saving-throws.md)에 [불리점](../core-rules/advantage.md)을 받는다.
- 넘어짐 상태인 크리처에 대한 공격은 그 크리처로부터 3 m (10 ft) 내에서 하면 [이점](../core-rules/advantage.md)을 받는다.
- 넘어짐 상태인 크리처는 일어서는 데 [이동 속도](../core-rules/resources.md)의 절반을 써야 한다.
- 넘어짐 상태가 되면 [집중](../core-rules/concentration.md)이 즉시 끝난다.
- 크리처가 자신의 턴에 넘어짐 상태가 되면 그 턴은 즉시 끝난다.

[넘어짐](technical/prone-status-group.md), [의식 불명](technical/unconscious-status-group.md)

## 기술 정보

UID

`PRONE`

[상태 그룹](../core-rules/status-groups.md): [SG_Prone](technical/prone-status-group.md), [SG_Condition](technical/sg-condition.md), [SG_Unconscious](technical/unconscious-status-group.md)

[지속 시간 감소](../core-rules/conditions.md): 턴 시작 시

[추가 속성](../core-rules/conditions.md): [DisableOverhead](technical/status-properties-disableoverhead.md), [IgnoredByImmobilized](technical/status-properties-ignoredbyimmobilized.md), [InitiateCombat](technical/status-properties-initiatecombat.md)

## 넘어짐의 출처

### 무기한 지속

다음 출처는 넘어짐 상태를 무기한으로 부여한다. 영향을 받은 크리처가 이동 속도를 써서 일어서면 제거할 수 있다. 그러나 크리처가 이동할 수 없으면(예: [올가미에 걸림](ensnared.md), [거미줄에 걸림](enwebbed.md), [공포](frightened.md), [심한 과적](heavily-encumbered.md), [불구](maimed.md), [포박](restrained.md) 때문에) 넘어짐 상태가 무기한 유지된다.

- [물 채찍: 넘어뜨리기](../features/actions/water-whip-knock-prone.md)
- [넘어뜨리기 공격 (원거리)](../features/actions/trip-attack-ranged.md)

### 2턴 지속

넘어짐 효과의 지속 시간은 보통 2턴이다. 넘어짐의 지속 시간은 영향을 받은 크리처의 턴이 시작될 때 줄어들므로, 2턴 지속은 사실상 1라운드이다. 정확한 동작은 다음과 같다:

- 영향을 받은 크리처의 턴이 시작될 때 남은 지속 시간이 1턴으로 줄어든다.
- 영향을 받은 크리처가 이동 속도를 쓸 수 있으면 이동 속도를 써서 일어서고, 남은 넘어짐 1턴은 제거된다.
  - 쓸 수 없으면 넘어짐 상태로 남아 턴을 건너뛴다. 이 경우 다음 턴이 시작될 때 크리처는 (가능하다면) 이동 속도의 절반을 써서 일어서고 넘어짐은 제거된다.
- 넘어짐이 [잔혹한 도약](../features/actions/brutal-leap.md), [원초의 쇄도](../features/actions/primal-stampede.md), [반향](reverberation.md), [던지기](../features/actions/throw.md) 같은 특정 출처로 생긴 경우, 상태가 끝나기 전에는 지속 시간 1을 2로 늘릴 수 없으며, 이는 보통 다음 턴까지 늘릴 수 없다는 뜻이다. [얼음](../core-rules/surfaces/ice.md) 같은 일부 다른 출처는 지속 시간 2의 별도 넘어짐 상태를 적용할 수 있다.

다음 출처는 지속 시간이 2턴이다:

- [접착 채찍](../features/actions/adhesive-whip.md)
- [척추 꺾기](../features/actions/backbreaker.md)
- [물기 (검치호)](../features/actions/bite-sabre-toothed-tiger.md)
- [멧돼지 돌진](../features/actions/boar-charge.md)
- [잔혹한 도약](../features/actions/brutal-leap.md)
- [돌진 (딥 로테)](../features/actions/charge-deep-rothe.md)
- [돌진 (미노타우로스)](../features/actions/charge-minotaur.md)
- [짓누르는 비행](../features/actions/crushing-flight.md)
- [치명적인 도약](../features/actions/deadly-leap.md)
- [급강하 타격](../features/actions/diving-strike.md)
- [접지된 천둥 타격](../features/actions/grounded-thunder-strike.md)
- [충격 폭발](../features/passive/impulse-blast.md)
- [강철 결속 추격](../features/actions/ironbound-pursuit.md)
- [덮쳐 물기](../features/actions/lunging-bite.md)
- [다중 공격 (아울베어)](../features/actions/multiattack-owlbear.md)
- [덮치기 (알리오라무스)](../features/actions/pounce-alioramus.md)
- [덮치기 (딜로포사우루스)](../features/actions/pounce-dilophosaurus.md)
- [덮치기 (후크 호러)](../features/actions/pounce-hook-horror.md)
- [덮치기 (표범)](../features/actions/pounce-panther.md)
- [원초의 쇄도](../features/actions/primal-stampede.md)
- [지진](../features/actions/quake.md)
- [끈질긴 돌진](../features/actions/relentless-lunge.md)
- [반향](reverberation.md)
- [롤란의 천둥파](../spells/level-1/rolans-thunderwave.md)
- [돌진 (멧돼지)](../features/actions/rush-boar.md)
- [시로코의 상흔](../features/passive/scar-of-the-sirocco.md)
- [후려치기 (안수르)](../features/actions/slam-ansur.md)
- [후려치기 (그림)](../features/actions/slam-grym.md)
- [후려치기 (오우거)](../features/actions/slam-ogre.md)
- [흙투성이 후려치기](../features/actions/soil-clogged-slam.md)
- [폭풍심장 신성](../features/actions/stormheart-nova.md)
- [강화된 역장 터널](../features/illithid-powers/strengthened-force-tunnel.md)
- [큰 놈 쓰러뜨리기](../features/actions/topple-the-big-folk.md)
- [천두술](../features/actions/trephination.md)
- [폭음의 나팔](../features/actions/trumpet-of-blasting.md)
- [불안정한 군집](../features/actions/volatile-cluster.md)

### 1턴 지속

다음 출처는 넘어짐 상태를 1턴 동안만 부여한다. 넘어짐의 지속 시간은 영향을 받은 크리처의 턴이 시작될 때 줄어들므로, 크리처에게 일어서는 데 필요한 이동 속도가 어떤 이유로 부족*하더라도* 상태는 끝난다. 크리처는 보통 턴이 시작될 때 이동 속도를 회복하므로, 이는 크리처가 이동을 제한하는 상태에도 걸려 있을 때만 의미가 있다.

- [절대자의 잠식](absolute-consumption-stage-5.md)
- [동틀 녘](../features/actions/break-of-dawn.md)
- [방벽의 질책](../features/actions/bulwark-rebuke.md)
- [땅굴 파기 (오소리)](../features/actions/burrow-badger.md)
- [짓누르는 비행 (아울베어 야생 변신)](../features/actions/crushing-flight-owlbear-wild-shape.md)
- [파괴의 파도](../spells/level-5/destructive-wave.md)
- [파괴의 파도: 사령](../spells/level-5/destructive-wave-necrotic.md)
- [파괴의 파도: 광휘](../spells/level-5/destructive-wave-radiant.md)
- [격분 던지기](../features/actions/enraged-throw.md)
- [화염 파도](../features/actions/fire-wave.md)
- [끊기지 않는 대기의 주먹](../features/actions/fist-of-unbroken-air.md)
- [연타: 넘어뜨리기](../features/actions/flurry-of-blows-topple.md)
- [강력한 던지기](../features/actions/forceful-throw.md)
- [게일 (클래스 행동)](../features/actions/gale-class-action.md)
- [기름칠](../core-rules/surfaces/grease-surface.md)
- [기름 방출](../features/actions/greasy-discharge.md)
- [꿀 묻은 발](../features/actions/honeyed-paws.md)
- [얼음](../core-rules/surfaces/ice.md)
- [임기응변 근접 무기](../features/actions/improvised-melee-weapon.md)
- [임기응변 근접 무기 (추가 행동)](../features/actions/improvised-melee-weapon-bonus-action.md)
- [벌 군단: 강력한 밀쳐내기](../features/actions/legion-of-bees-mighty-knockback.md)
- [주 손 공격 (강철 감시자)](../features/actions/main-hand-attack-steel-watcher.md)
- [무자비한 분쇄](../features/actions/merciless-crush.md)
- [다중 공격 (플레시)](../features/actions/multiattack-flesh.md)
- [다중 공격 (강철 감시자 타이탄)](../features/actions/multiattack-steel-watcher-titan.md)
- [균형 상실](off-balance-gargantuan-cleave.md)
- [격퇴 프로토콜](../features/actions/repelling-protocol.md)
- [질책](../features/actions/reprimand.md)
- [하수](../core-rules/surfaces/sewage.md)
- [그림자턱 물기](../features/actions/shadowjaw-bite.md)
- [방패 타격](../features/actions/shield-blow.md)
- [후려치기 (양조업자 좀비, 전술가)](../features/actions/slam-brewer-zombie-tactician.md)
- [염동력 밀치기](../features/actions/telekinetic-thrust.md)
- [목 치기](../features/actions/throat-punch.md)
- [던지기](../features/actions/throw.md)
- [천둥의 강타](../spells/level-1/thunderous-smite.md)
- [넘어뜨리기](../features/actions/topple.md)
- [넘어뜨리기 공격 (근접)](../features/actions/trip-attack-melee.md)

## 비고

- [운동선수](../feats/feats.md) 재주가 있는 캐릭터는 일어서는 데 [이동 속도](../core-rules/resources.md)를 1.5 m (5 ft)만 쓴다.
- 캐릭터가 넘어짐 상태가 되어 턴이 끝났을 때, [우선권](../core-rules/initiative.md)에서 같은 턴에 행동하는 다른 캐릭터가 [돕기](../features/actions/help.md) 행동으로 넘어짐 상태를 제거하면, 사실상 그 캐릭터의 턴 건너뛰기가 취소되어 정상적으로 행동할 수 있다. 다만 집중은 여전히 깨진다.
- 크리처는 일어서는 데 *사용 가능한* 이동 속도의 50%를 쓴다. 따라서 크리처를 넘어짐 상태로 만들고 이동 속도를 50% 아래로 줄여도, 그 크리처가 일어서지 못하고 다음 턴을 자동으로 건너뛰게 되지는 않는다.

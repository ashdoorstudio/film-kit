# 기본 규칙 묶음 (무료판)

ASHDOOR STUDIO가 실제 생성으로 확인한 규칙이다. 컷 계획과 프롬프트를 쓸 때 전부 적용한다. 영어 문구는 프롬프트에 그대로 넣는다.

## 1. 프롬프트 5블록

모든 영상 프롬프트는 이 순서로 쓴다.
1. **REFERENCES** — 첨부 이미지마다 역할 한 줄, 가져올 것과 버릴 것을 따로.
2. **SUBJECT + LOCATION** — 인물 소개, 장소의 고정 배치, 인물별 화면 자리.
3. **TIMELINE** — 샷마다 초, 동작, 시선, END STATE, HOLDS.
4. **CAMERA + AUDIO** — 무빙·렌즈·빛, 현장음. 음악은 넣지 않는다(편집에서).
5. **STYLE + LOCK** — 스타일 줄, 락 문구.

## 2. 레퍼런스 역할

- 인물 시트: `@image1 defines only her face, head shape and hair. Wardrobe comes from @image2. Do not copy poses from the character sheets.`
- 글과 이미지가 다르면 이미지가 이긴다: `If the text and @image1 disagree about her appearance, @image1 wins.`
- 장소 플레이트는 세트일 뿐, 고정 프레임이 아니다: `@image3 is the set — use it for geometry, materials and light only. It is not a frame to reproduce; the camera and the people move freely inside this space.`

## 3. 물체 목록 (PROP TABLE)

그 영상에 나와도 되는 사람 수와 물체를 전부 적고 닫는다. 목록에 없는 것은 나오지 않는다.
`PROP TABLE — this video only: exactly two people (A, B); one paper coffee cup in A's right hand; a wooden table. Nothing else appears.`
화면에 보이는 것만 적는다. 화면에 안 나올 물체를 적으면 모델이 만들어 넣는다.

## 4. 시선 락 — 렌즈를 보지 않게

AI 영상의 인물은 말하거나 멈출 때 렌즈를 정면으로 보는 버릇이 있다. 매 영상에 넣는다.
- `The camera is invisible to everyone in the scene. Nobody looks into the lens, talks to the audience or breaks the fourth wall — while speaking, listening, reacting, pausing or in the final wide shot.`
- 샷마다 모든 인물의 시선 대상을 적는다: `Gaze: A → B's hands. B → the window.`
- 대사에는 듣는 사람을 붙인다: `A, facing B, says to her: "..."`
- 화면 밖을 볼 때는 렌즈에서 35~45° 비킨 곳을 보게 한다(15°는 렌즈 응시로 읽힌다).

## 5. 축선 락 — 좌우가 뒤집히지 않게

- 장면 첫머리에 인물별 화면 자리를 못박는다: `A stays on the left side of the frame facing right; B stays on the right side facing left, in every shot.`
- 샷마다 그 샷의 좌우를 다시 적는다.
- 이동 방향은 화면 기준으로: `runs from screen left to screen right`, 다음 샷에서도 같은 방향.
- 한 장소면 방의 배치도 방향과 함께 적는다: `Looking from the door, the window is on the left wall. The room is never mirrored.`
- **장소 사진이 있으면 배치를 쓰기 전에 그 사진을 먼저 연다.** 창·문·가구가 화면 어느 쪽인지 사진에서 확인하고 그대로 적는다. 짐작으로 쓰면 방이 거울처럼 뒤집혀 나온다.

## 6. 구도 — 인물을 가운데에 두지 않는다

AI는 인물을 정중앙·눈높이·정면에 둔다. 이것이 "AI 화면"의 가장 큰 원인이다.
- 샷마다 인물의 화면 자리를 쓴다: `on the left third line`, `looking screen-right into open space on the right`.
- 카메라 높이를 고른다: 허리 / 무릎 / 어깨 너머. 정면 대신 3/4·옆.
- 영어 문구: `Off-center composition — the subject sits on a third line, never dead center; open space in the direction of the gaze; camera height and angle are deliberate (waist / knee / over-shoulder), never a neutral eye-level frontal frame; edges of heads and shoulders may be cut by the frame or by soft foreground.`

## 7. 카메라 — 사람이 든 카메라처럼

- 기본 문구(모든 영상): `Documentary-style handheld camera operated by a person — subtle 1–2 cm breathing sway, reframes half a beat late and settles, never gimbal-smooth. Shallow depth of field: focus on the nearest eye, everything else falls soft; focus lags a beat behind movement and racks naturally when attention shifts; out-of-focus foreground elements at the frame edge. Natural motion blur on fast movement.`
- 렌즈: 얼굴·상반신 50~85mm, 와이드·전신 24~35mm. 얼굴 가까이 광각은 머리가 커 보여서 쓰지 않는다.
- 작은 무빙은 고정 샷으로 나온다. 움직일 거면 크게, 숫자로: `dolly in 1.5 m over 3 s`, `90° arc to her profile`.

## 8. 빛과 색 — 실사처럼

- 얼굴이 화면에서 가장 밝고, 어둠은 배경에.
- 따뜻한 색은 피부와 화면 안 실제 광원(창·스탠드·가로등)에만. 배경과 그늘은 중성 회색.
- 화면 안에 실제 광원 하나를 둔다: `a practical lamp in frame`.
- 그늘을 "진짜 검정"으로 만들라고 쓰지 않는다(얼굴까지 어두워진다).
- 스타일 줄: `Photorealistic live-action, natural skin texture with visible pores, restrained film grain, natural and practical light sources only.`
- 간판·포장·화면의 글자는 읽히게 쓰지 않는다. AI가 글자를 틀리게 그려서 바로 티가 난다: `Signs, packaging and screens show only soft, unreadable shapes.` 꼭 필요한 글자는 편집에서 넣는다. 사용자가 글자를 원하면 틀릴 수 있다고 먼저 알려 준다.

## 9. 샷마다 끝 상태와 유지할 것

- `END STATE:` 그 샷이 끝났을 때 화면이 어떤 모습인지. 샷마다 달라야 한다.
- `HOLDS:` 그 샷 동안 바뀌면 안 되는 것 한두 개. 예: `HOLDS: camera height unchanged; she never stands up.`
- 샷 초의 합 = 묶음 길이. 매번 검산: `2+3+4+3+3 = 15s`.

## 10. 시트와 플레이트

- 얼굴 시트(한 장에 얼굴 하나): `Photorealistic close-up portrait of [인물], three-quarter view, both eyes visible, soft even light, neutral mid-grey background, natural unretouched skin with visible pores, documentary portrait realism, not a render.`
- 전신 시트(얼굴 없음): `Full-body wardrobe reference of [의상], front and back views, cropped at the neck — no head or face shown, neutral mid-grey background, even light.`
- 장소 플레이트: `Photorealistic empty [장소], three-quarter angle showing two walls, eye level, [광원] as the only light, no people.`
- 시트에 없는 것(명찰·배지·액세서리)은 영상에도 없다: `Nothing that is not on the character sheet appears on her — no name tag, badge or extra jewelry.`

## 11. 대사

- 30초에 대사 3~4줄까지. 한 줄 = 2초 안팎.
- 한 샷에는 말하는 입 하나. 듣는 사람: `her mouth stays closed throughout`.
- 한국어 대사는 소리 나는 대로 적으면 발음이 좋아진다(자막은 맞춤법대로): `먹었어 → 머거써`.
- 대사 끝의 긴 대시(—) 대신 `...`를 쓴다.

## 12. 감정은 몸으로

감정 이름 대신 보이는 변화를 쓴다.
- 긴장 → 숨이 짧아지고 손가락이 떨린다
- 슬픔을 참음 → 입술을 꽉 다물고, 눈이 먼저 젖고, 입은 나중에 무너진다
- 얼굴 전체가 한 번에 바뀌면 AI처럼 보인다. 눈 → 1초 뒤 고개 → 입 순서로.

## 13. 생성 후 점검표

결과 영상을 받으면 함께 본다.
1. 누가 렌즈를 정면으로 보는 순간이 있나
2. 인물 좌우·이동 방향이 앞 컷과 뒤집혔나(뒤집혔으면 편집에서 좌우 반전으로 살릴 수 있다 — 글자·흉터 같은 비대칭이 없을 때)
   - 방·장소도 장소 사진과 대조한다: 창·문·가구 자리, 창밖 풍경(다리·도로)이 뻗는 방향까지.
3. 인원이 늘거나 줄었나, 목록에 없는 물체가 생겼나
4. 얼굴·의상이 시트와 같은가
5. 주인공이 정중앙에 서 있는 샷이 있나(편집에서 10~15% 확대해 3분할 선으로 옮겨 살릴 수 있다)
6. 그늘이 뿌옇게 떠 있거나 화면 전체가 한 색으로 물들었나
7. 간판·포장에 틀린 글자가 읽히나

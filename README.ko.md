# ASHDOOR 필름 키트

[English](README.md) | 한국어

한 줄 아이디어나 대본을 넣으면 실사 AI 영화를 만들어 주는 무료 Claude 플러그인입니다.
대본 정리부터 인물 시트, 컷 계획, 비용 견적, 영상 생성, 검수, 이어 붙이기까지 단계마다 확인을 받으며 진행합니다.

AI 영화 채널 ASHDOOR STUDIO가 실제 작품을 만들며 확인한 규칙이 들어 있습니다.
- 인물이 카메라 렌즈를 쳐다보지 않게
- 컷이 바뀔 때 좌우가 뒤집히지 않게
- 인물을 화면 한가운데에 세우는 "AI 구도"를 피하게
- 사람이 들고 찍는 듯한 카메라, 화면 안 실제 광원
- 얼굴 사진과 전신 사진을 나눠 참조해서 얼굴이 흔들리지 않게
- 배경음악 없이 현장 소리만 (음악은 편집에서)

## 이렇게 써요

Claude에 `/film-kit`과 한 줄만 쓰면 됩니다.

```
/film-kit 오래된 순대국밥집 골목 5초 영상 만들어줘
```
```
/film-kit 이 캐릭터 사진으로, 출근길에 국밥집 앞에 멈춰 서는 장면 만들어줘
```
```
/film-kit (대본 붙여 넣기) 이 대본으로 1분짜리 영화 만들어줘
```

맨 앞의 `/film-kit`은 "필름 키트로 해 줘"라는 뜻입니다. 다른 영상 도구(vidIQ 등)가 함께 연결돼 있으면 Claude가 그쪽을 먼저 고를 수 있어서, 붙여 두는 게 확실합니다. "필름 키트로 ~ 만들어줘"라고 써도 됩니다.

긴 영어 프롬프트는 키트가 씁니다. 비용이 드는 생성은 언제나 금액을 먼저 보여 주고, "생성"이라고 답해야만 만듭니다.

## 준비물

- Claude 계정: claude.ai·Claude 앱에서 바로 쓰거나, Claude Code(유료 요금제)에 설치
- 영상 사이트 계정 하나: **오픈아트** 또는 **힉스필드** (영상은 여러분 계정의 크레딧으로 만들어집니다)
- 이어 붙이기·검수까지 쓰려면 파이썬과 ffmpeg (키트가 확인하고 설치 방법을 알려 줍니다)

## 설치

Claude Code에서 아래 두 줄을 입력합니다.

```
/plugin marketplace add ashdoorstudio/film-kit
/plugin install ashdoor-film-kit@ashdoor
```

설치한 뒤에는 **새 대화**를 시작하세요. 설치하던 대화에서는 키트가 잡히지 않습니다.

깃허브에 접속할 수 없거나 압축 파일로 받은 경우: 압축을 푼 폴더 경로를 넣으면 됩니다.
```
/plugin marketplace add C:\내려받은곳\ashdoor-film-kit
/plugin install ashdoor-film-kit@ashdoor
```

### claude.ai·Claude 앱에서 쓸 때

1. 설정 → 기능에서 **파일 생성 및 편집**이 켜져 있는지 봅니다.
2. 설정 → 플러그인 → 추가 → **플러그인 업로드**에서 claude.ai용 압축 파일(https://ashdoor-studio.vercel.app/film-kit 에서 받기)을 풀지 않고 그대로 올립니다.
3. 같은 추가 메뉴의 **커스텀 커넥터 추가**에 `https://mcp.openart.ai/mcp`를 넣고 로그인합니다.
4. **새 채팅**에서 "필름 키트 스킬로 …"라고 말합니다. 여기서는 계획·견적·생성까지 됩니다.

## 영상 사이트 연결

- 오픈아트: Claude Code에서 `claude mcp add --transport http openart https://mcp.openart.ai/mcp`
- 힉스필드: Claude Code에서 `claude mcp add --transport http higgsfield https://mcp.higgsfield.ai/mcp` (유료 요금제 필요, **시험판** — 연결·견적은 확인했고 생성은 아직 충분히 시험하지 않았습니다. 오픈아트를 먼저 권합니다)

연결 후 처음 쓸 때 브라우저가 열리면 로그인하면 됩니다. 자세한 방법은 `skills/film-kit/references/connect.md`에 있습니다.

## 영상 사이트 계정이 없다면

- 힉스필드 가입: https://higgsfield.ai?fpr=ashdoorstudio
- 오픈아트 가입: https://tolt.link/ashdoor

**제작자 추천 링크예요.** 이 링크로 가입해 결제하면 제작자가 수수료를 받고, 여러분이 내는 금액은 같아요.
링크는 이 키트를 쓰는 기본 브라우저에서 열고, 같은 브라우저에서 가입해야 연결됩니다.

## 더 좋은 결과를 원한다면

액션 연출, 감정 연기, 장르별 룩, 실측한 실패 원인과 해결법을 담은 유료 규칙 묶음을 준비하고 있습니다.

---
이 키트는 ASHDOOR STUDIO가 만든 독립 도구이며, 오픈아트·힉스필드·픽스버스의 공식 제품이 아닙니다.
만든 곳: ASHDOOR STUDIO · 유튜브·인스타그램 @ashdoorstudio · https://ashdoor-studio.vercel.app/film-kit
이용 조건은 `LICENSE`를 보세요.

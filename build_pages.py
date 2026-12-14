import os
from datetime import datetime

DOMAIN = "https://suwon-massagekok.netlify.app"
BRAND = "수원마사지 콕"
PHONE_DISPLAY = "0507-1280-3199"
PHONE_TEL = "050712803199"
TODAY = datetime.now().strftime("%Y-%m-%dT11:00:00+09:00")

# 수원 주요 지역 리스트 (슬러그, 한글명, 서브지역표기, 영문표기)
AREAS = [
    ("suwon", "수원", "수원 전 지역", "SUWON"),
    ("ingye-dong", "인계동", "수원 팔달구 인계동", "INGYE-DONG"),
    ("yeongtong", "영통", "수원 영통구", "YEONGTONG"),
    ("yeongtong-dong", "영통동", "수원 영통구 영통동", "YEONGTONG-DONG"),
    ("gwanggyo", "광교", "수원 광교신도시", "GWANGGYO"),
    ("maetan-dong", "매탄동", "수원 영통구 매탄동", "MAETAN-DONG"),
    ("woncheon-dong", "원천동", "수원 영통구 원천동", "WONCHEON-DONG"),
    ("mangpo-dong", "망포동", "수원 영통구 망포동", "MANGPO-DONG"),
    ("sin-dong", "신동", "수원 영통구 신동", "SIN-DONG"),
    ("iu-dong", "이의동", "수원 영통구 이의동", "IUI-DONG"),
    ("ha-dong", "하동", "수원 영통구 하동", "HA-DONG"),
    ("suwon-station", "수원역", "수원역 인근", "SUWON-STATION"),
    ("maesan-ro", "매산로", "수원 팔달구 매산로", "MAESAN-RO"),
    ("godeung-dong", "고등동", "수원 팔달구 고등동", "GODEUNG-DONG"),
    ("hwaseo-dong", "화서동", "수원 팔달구 화서동", "HWASEO-DONG"),
    ("gwonsun-dong", "권선동", "수원 권선구 권선동", "GWONSEON-DONG"),
    ("gokbanjeong-dong", "곡반정동", "수원 권선구 곡반정동", "GOKBANJEONG-DONG"),
    ("seodun-dong", "서둔동", "수원 권선구 서둔동", "SEODUN-DONG"),
    ("top-dong", "탑동", "수원 권선구 탑동", "TOP-DONG"),
    ("guun-dong", "구운동", "수원 권선구 구운동", "GUUN-DONG"),
    ("geumgok-dong", "금곡동", "수원 권선구 금곡동", "GEUMGOK-DONG"),
    ("homaesil-dong", "호매실동", "수원 권선구 호매실동", "HOMAESIL-DONG"),
    ("jeongja-dong", "정자동", "수원 장안구 정자동", "JEONGJA-DONG"),
    ("cheoncheon-dong", "천천동", "수원 장안구 천천동", "CHEONCHEON-DONG"),
    ("yuljeon-dong", "율전동", "수원 장안구 율전동", "YULJEON-DONG"),
    ("jowon-dong", "조원동", "수원 장안구 조원동", "JOWON-DONG"),
    ("songjuk-dong", "송죽동", "수원 장안구 송죽동", "SONGJUK-DONG"),
    ("yeonghwa-dong", "영화동", "수원 장안구 영화동", "YEONGHWA-DONG"),
]

# 본문 상단 H1/서브 문구 변주 (중복 문서 방지)
SUB_HOOKS = [
    ("방문 케어 시세부터", "코스 선택 기준까지 한눈에", "타이·아로마 비용 차이와 준비물 안내까지<br>예약 전 꼭 확인할 핵심만 정리했어요"),
    ("60·90·120분 비교와", "목적별 맞춤 코스 가이드", "산후·효도·커플 케어 추천부터 결제 방법까지<br>계신 곳에서 편하게 확인해 보세요"),
    ("선입금 없는 후불 기준", "건전 홈케어 이용 안내", "매트 지참 여부와 호텔 호출 방법까지<br>처음 이용하시는 분도 쉽게 이해할 수 있어요"),
    ("목·어깨 집중 이완부터", "전신 아로마 시세 안내까지", "스포츠 케어와 아로마의 차이를 비교하고<br>내 컨디션에 맞는 시간을 골라보세요"),
]

def build_area_pages():
    sitemap_urls = [f"  <url><loc>{DOMAIN}/</loc><lastmod>{TODAY[:10]}</lastmod><priority>1.0</priority></url>"]

    for idx, (slug, ko_name, sub_region, en_name) in enumerate(AREAS):
        os.makedirs(slug, exist_ok=True)
        
        title_str = f"{ko_name} 출장마사지 가격 평균 및 이용 가이드 | {BRAND}"
        desc_str = f"{ko_name} 출장마사지 시세와 타이·아로마 비용 차이, 60분·90분 코스 안내, 준비물, 선입금 없는 건전 이용법 및 산후·효도·커플 맞춤 추천을 확인하세요."
        h1_top, h1_grad, p_sub = SUB_HOOKS[idx % len(SUB_HOOKS)]

        html = f"""<!DOCTYPE html>
<html lang="ko">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{title_str}</title>
<meta name="description" content="{desc_str}">
<meta name="robots" content="index,follow">
<meta name="theme-color" content="#06060B">
<link rel="canonical" href="{DOMAIN}/{slug}/">
<meta property="og:type" content="website">
<meta property="og:locale" content="ko_KR">
<meta property="og:url" content="{DOMAIN}/{slug}/">
<meta property="og:title" content="{title_str}">
<meta property="og:description" content="{desc_str}">
<meta property="og:image" content="{DOMAIN}/img/main-a.jpg">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="1800">
<meta property="article:modified_time" content="{TODAY}">
<link rel="icon" href="/favicon.ico" sizes="any">
<link rel="stylesheet" href="https://cdn.jsdelivr.net/gh/orioncactus/pretendard@v1.3.9/dist/web/static/pretendard-dynamic-subset.css">
<script type="application/ld+json">
{{
  "@context": "https://schema.org",
  "@graph": [
    {{
      "@type": "LocalBusiness",
      "name": "{BRAND}",
      "url": "{DOMAIN}/{slug}/",
      "image": "{DOMAIN}/img/main-a.jpg",
      "telephone": "{PHONE_DISPLAY}",
      "areaServed": "{sub_region}"
    }},
    {{
      "@type": "FAQPage",
      "mainEntity": [
        {{
          "@type": "Question",
          "name": "{ko_name} 방문 마사지 시세와 타이·아로마 가격 차이는 어떻게 되나요?",
          "acceptedAnswer": {{
            "@type": "Answer",
            "text": "일반적으로 건식 타이 케어가 가장 기본 시세로 책정되며, 수용성 아로마 오일을 사용하는 아로마 케어 및 스페셜 힐링 코스는 오일 재료와 관리 디테일에 따라 약 1만~2만 원 정도 차이가 발생합니다. 60분은 부분 집중, 90분은 전신 표준, 120분은 전신과 림프 순환까지 여유롭게 진행됩니다."
          }}
        }},
        {{
          "@type": "Question",
          "name": "집이나 호텔로 부를 때 매트 등 별도 준비물이 필요한가요?",
          "acceptedAnswer": {{
            "@type": "Answer",
            "text": "별도로 준비하실 물품은 없습니다. 전용 매트, 일회용 시트, 오일, 타월 등 관리에 필요한 비품 일체를 관리사가 직접 지참하여 방문합니다. 자택은 물론 수원 내 호텔이나 레지던스 숙소에서도 호실 확인 후 동일하게 이용 가능합니다."
          }}
        }},
        {{
          "@type": "Question",
          "name": "건전 업체 구별법과 선입금 사기 예방 기준은 무엇인가요?",
          "acceptedAnswer": {{
            "@type": "Answer",
            "text": "정상적인 건전 홈케어 업체는 예약금이나 보증금 명목의 선입금을 절대 요구하지 않으며, 관리사 도착 후 현장에서 직접 결제(현금·계좌이체·카드 가능 여부 사전 확인)를 원칙으로 합니다."
          }}
        }},
        {{
          "@type": "Question",
          "name": "목·어깨 뭉침이나 산후조리, 부모님 효도 코스는 어떻게 고르나요?",
          "acceptedAnswer": {{
            "@type": "Answer",
            "text": "단단하게 뭉친 목과 어깨 근육 이완에는 지압과 스트레칭 중심의 스포츠·타이 케어가 적합하며, 예민한 컨디션이나 전신 순환에는 부드러운 아로마 케어가 좋습니다. 산후 케어는 출산 후 몸 상태가 안정된 시점부터 전문 프로그램으로 진행되며, 커플 및 부모님 효도 케어는 2인 동시 또는 순차 배정으로 맞춤 조율됩니다."
          }}
        }}
      ]
    }}
  ]
}}
</script>
<style>
:root{{
--bg:#06060B; --panel:#0B0B12; --ink:#F2F0F7; --dim:#8E8AA0; --faint:#5E5A6E;
--hair:rgba(255,255,255,.085); --hair2:rgba(255,255,255,.045);
--o:#FF6A1F; --p:#FF4D9D; --v:#8A5BFF;
--safe:env(safe-area-inset-bottom,0px);
--pad:24px;
}}
*{{margin:0;padding:0;box-sizing:border-box;-webkit-tap-highlight-color:transparent}}
html{{-webkit-text-size-adjust:100%}}
body{{background:var(--bg);color:var(--ink);
font-family:Pretendard,"Pretendard Variable",system-ui,-apple-system,sans-serif;
font-size:16px;font-weight:400;line-height:1.8;letter-spacing:-.01em;
word-break:keep-all;overflow-wrap:break-word;overflow-x:hidden;
padding-bottom:calc(86px + var(--safe))}}
a{{color:inherit;text-decoration:none}}
.w{{max-width:500px;margin:0 auto;padding:0 var(--pad)}}

@keyframes up{{from{{opacity:0;transform:translateY(16px)}}to{{opacity:1;transform:none}}}}
.rv{{animation:up .9s cubic-bezier(.22,.7,.28,1) both}}
.d1{{animation-delay:.05s}}.d2{{animation-delay:.12s}}.d3{{animation-delay:.2s}}.d4{{animation-delay:.28s}}
@media (prefers-reduced-motion:reduce){{.rv{{animation:none}}}}

.nav{{position:sticky;top:0;z-index:40;background:rgba(6,6,11,.7);backdrop-filter:blur(18px) saturate(140%);border-bottom:1px solid var(--hair2)}}
.nav .w{{display:flex;align-items:center;justify-content:space-between;height:58px}}
.brand{{font-size:15px;font-weight:700;letter-spacing:-.02em}}
.brand i{{font-style:normal;display:inline-block;width:5px;height:5px;border-radius:50%;margin-left:5px;vertical-align:middle;
background:linear-gradient(135deg,var(--o),var(--p))}}
.nav em{{font-style:normal;font-size:10.5px;font-weight:600;letter-spacing:.3em;color:var(--faint)}}

.stage{{position:relative;padding:60px 0 64px;overflow:hidden}}
.aura{{position:absolute;left:50%;top:170px;width:620px;height:620px;transform:translate(-50%,-50%);pointer-events:none;
background:radial-gradient(circle,rgba(255,106,31,.12),rgba(255,77,157,.06) 36%,transparent 62%)}}
.ring{{position:absolute;left:50%;top:170px;transform:translate(-50%,-50%);border-radius:50%;border:1px solid}}
.r1{{width:300px;height:300px;border-color:rgba(255,255,255,.07)}}
.r2{{width:420px;height:420px;border-color:rgba(255,255,255,.045)}}
.r3{{width:560px;height:560px;border-color:rgba(255,255,255,.028)}}
.orb{{position:relative;width:200px;height:200px;margin:0 auto}}
.orb .core{{position:absolute;inset:0;border-radius:50%;
background:radial-gradient(40% 36% at 32% 26%,rgba(255,255,255,.22),transparent 62%),
radial-gradient(74% 74% at 72% 78%,rgba(138,91,255,.5),transparent 64%),
radial-gradient(64% 64% at 22% 80%,rgba(255,77,157,.38),transparent 64%),
radial-gradient(circle at 50% 50%,#14111F,#08070D 74%);
box-shadow:inset 0 -26px 50px rgba(255,106,31,.16),0 30px 90px rgba(255,77,157,.16)}}
.orb .rim{{position:absolute;inset:-1px;border-radius:50%;
background:conic-gradient(from 195deg,transparent 0deg,rgba(255,106,31,.95) 40deg,rgba(255,77,157,.9) 92deg,rgba(255,255,255,.25) 128deg,transparent 156deg,transparent 298deg,rgba(138,91,255,.75) 342deg,transparent 360deg);
-webkit-mask:radial-gradient(circle,transparent 62.5%,#000 64%);mask:radial-gradient(circle,transparent 62.5%,#000 64%)}}
.orb .word{{position:absolute;inset:0;display:grid;place-items:center;
font-size:36px;font-weight:700;letter-spacing:.06em;color:rgba(255,255,255,.94);text-shadow:0 4px 24px rgba(0,0,0,.6)}}

.intro{{position:relative;margin-top:52px;text-align:center}}
.eyebrow{{font-size:10.5px;font-weight:600;letter-spacing:.34em;color:var(--faint)}}
h1{{margin-top:18px;font-size:clamp(28px,8.2vw,36px);font-weight:700;line-height:1.36;letter-spacing:-.045em}}
h1 b{{font-weight:700;background:linear-gradient(96deg,var(--o),var(--p) 62%,var(--v));
-webkit-background-clip:text;background-clip:text;color:transparent}}
.intro p{{margin-top:18px;color:var(--dim);font-size:15px;font-weight:400;line-height:1.85}}
.tags{{display:flex;gap:6px;justify-content:center;flex-wrap:wrap;margin-top:26px}}
.tags span{{font-size:12px;font-weight:500;color:#C9C5D6;border:1px solid var(--hair);border-radius:2px;padding:6px 11px;letter-spacing:.01em}}

.shot{{margin:0 auto;border-radius:20px;overflow:hidden;border:1px solid var(--hair2);background:#0A0910}}
.shot>img{{display:block;width:100%;height:auto}}

section{{padding:58px 0}}
.head{{display:flex;align-items:baseline;gap:14px}}
.idx{{font-size:11px;font-weight:600;letter-spacing:.22em;color:var(--o);padding-top:2px}}
.rule{{flex:1;height:1px;background:var(--hair2)}}
h2{{margin-top:18px;font-size:clamp(22px,6.2vw,26px);font-weight:700;line-height:1.46;letter-spacing:-.04em}}
.subdesc{{margin-top:12px;color:var(--dim);font-size:14.5px;line-height:1.8}}

.card-list{{margin-top:24px;display:flex;flex-direction:column;gap:12px}}
.card{{padding:22px;border:1px solid var(--hair);border-radius:14px;background:rgba(255,255,255,.02)}}
.card .badge{{display:inline-block;font-size:11px;font-weight:600;letter-spacing:.08em;color:var(--o);margin-bottom:8px}}
.card h3{{font-size:17.5px;font-weight:700;letter-spacing:-.03em;color:#F5F3FA}}
.card p{{margin-top:8px;font-size:14.5px;color:#B4B0C4;line-height:1.8}}

.pledge{{margin-top:16px}}
.pl{{padding:22px 0;border-bottom:1px solid var(--hair2);display:flex;gap:16px}}
.pl:first-child{{border-top:1px solid var(--hair2)}}
.pl i{{font-style:normal;font-size:11px;font-weight:600;letter-spacing:.16em;color:var(--o);min-width:22px;padding-top:4px}}
.pl b{{display:block;font-size:16.5px;font-weight:600;letter-spacing:-.03em;color:#F2F0F7}}
.pl span{{display:block;margin-top:5px;font-size:14.5px;color:#A29EB4;line-height:1.78}}

.flow{{margin-top:26px;position:relative;padding-left:26px}}
.flow::before{{content:"";position:absolute;left:3px;top:6px;bottom:22px;width:1px;
background:linear-gradient(180deg,var(--o),var(--p) 40%,rgba(138,91,255,.35) 80%,transparent)}}
.st{{position:relative;padding:0 0 26px}}
.st::before{{content:"";position:absolute;left:-26px;top:9px;width:7px;height:7px;border-radius:50%;
background:linear-gradient(135deg,var(--o),var(--p));box-shadow:0 0 0 4px rgba(255,106,31,.10)}}
.st b{{display:block;font-size:16.5px;font-weight:600;letter-spacing:-.03em}}
.st span{{display:block;margin-top:5px;font-size:14.5px;color:#A29EB4;line-height:1.8}}

.note{{margin-top:8px;padding:22px;border:1px solid var(--hair2);border-radius:16px;
background:linear-gradient(180deg,rgba(255,255,255,.035),rgba(255,255,255,.012));
color:#ADA9BD;font-size:14.5px;line-height:1.85}}
.more{{display:flex;align-items:center;justify-content:center;gap:8px;margin-top:34px;
border:1px solid var(--hair);border-radius:2px;padding:17px;font-size:14.5px;font-weight:500;letter-spacing:.02em;color:#DCD8E8}}

footer{{padding:56px 0 40px;text-align:center;color:var(--faint);font-size:12px;letter-spacing:.02em}}
footer span{{display:block;line-height:2}}

.dock{{position:fixed;left:0;right:0;bottom:0;z-index:50;
background:rgba(6,6,11,.86);backdrop-filter:blur(18px) saturate(140%);border-top:1px solid var(--hair2);
padding:12px 0 calc(12px + var(--safe))}}
.dock .w{{display:flex}}
.dock .ask{{width:100%;display:grid;place-items:center;border-radius:3px;padding:15px 12px;
font-size:15px;font-weight:700;letter-spacing:-.01em;color:#0A0910;
background:linear-gradient(96deg,var(--o),var(--p));box-shadow:0 12px 30px rgba(255,77,157,.2)}}
</style>
</head>
<body>

<div class="nav">
  <div class="w">
    <a href="{DOMAIN}/" class="brand">{BRAND}<i></i></a>
    <em>{en_name}</em>
  </div>
</div>

<div class="stage">
  <i class="aura"></i><i class="ring r1"></i><i class="ring r2"></i><i class="ring r3"></i>
  <div class="w">
    <div class="orb rv"><i class="core"></i><i class="rim"></i><span class="word">콕</span></div>
    <div class="intro">
      <p class="eyebrow rv d1">{en_name}</p>
      <h1 class="rv d2">{ko_name} {h1_top}<br><b>{h1_grad}</b></h1>
      <p class="rv d3">{p_sub}</p>
      <div class="tags rv d4"><span>시세·코스 비교</span><span>선입금 없는 후불</span><span>24시간 방문 안내</span></div>
    </div>
  </div>
</div>

<div class="w">
  <div class="shot rv">
    <img src="/img/main-b.webp" alt="{ko_name} 프라이빗 홈케어 안내 이미지" width="900" height="1125" loading="lazy">
  </div>
</div>

<!-- 1. 가격 및 비용 비교형 섹션 -->
<section>
  <div class="w rv">
    <div class="head"><span class="idx">01 PRICE &amp; COURSE</span><i class="rule"></i></div>
    <h2>{ko_name} 방문 케어 시세와<br>코스별 비용 차이 한눈에 보기</h2>
    <p class="subdesc">관리 방식과 진행 시간(분량)에 따라 평균 시세와 구성이 달라집니다. 원하시는 목적에 맞춰 비교해 보세요.</p>
    <div class="card-list">
      <div class="card">
        <span class="badge">타이 vs 아로마 시세 차이</span>
        <h3>건식 타이와 아로마 오일 코스 비교</h3>
        <p>지압과 스트레칭 중심의 건식 타이 케어가 가장 합리적인 기본 시세로 형성되어 있습니다. 수용성 아로마 오일을 활용한 전신 수기 케어는 오일 블렌딩과 부드러운 림프 관리가 더해져 기본 코스 대비 약 1만~2만 원가량 높게 책정됩니다.</p>
      </div>
      <div class="card">
        <span class="badge">60분 · 90분 · 120분 분량 선택</span>
        <h3>진행 시간별 추천 기준과 비용 구성</h3>
        <p><strong>60분 코스</strong>는 목·어깨·허리 등 뭉친 부위 위주로 빠르게 풀어낼 때 적합하며, 가장 많이 선택되는 <strong>90분 코스</strong>는 상·하체 전신 밸런스를 맞추기에 알맞습니다. <strong>120분 코스</strong>는 전신 케어와 깊은 이완을 함께 원하는 분들께 권장됩니다.</p>
      </div>
      <div class="card">
        <span class="badge">산후 케어 1회 vs 패키지</span>
        <h3>산후 홈케어 1회 체험과 다회권 안내</h3>
        <p>출산 후 부종과 골반·허리 피로 관리를 위한 산후 케어는 컨디션 확인을 위한 <strong>1회 단건 이용</strong>부터, 주기적인 순환 관리를 위한 <strong>다회 패키지 구성(회당 단가 할인 적용)</strong>까지 상황에 맞게 선택하실 수 있습니다.</p>
      </div>
    </div>
  </div>
</section>

<!-- 2. 준비물 및 이용 방법(How-to) 섹션 -->
<section>
  <div class="w rv">
    <div class="head"><span class="idx">02 HOW-TO &amp; PREP</span><i class="rule"></i></div>
    <h2>집이나 호텔로 부를 때<br>준비물과 이용 절차 안내</h2>
    <p class="subdesc">처음 방문 케어를 이용하시는 분들을 위해 매트 지참 여부부터 숙소 호출 방법까지 정리했습니다.</p>
    <div class="pledge">
      <div class="pl"><i>Ⅰ</i><div><b>매트·오일 준비할 필요 없어요</b><span>전용 라텍스/폴딩 매트, 위생 일회용 시트, 아로마 오일, 타월 등 케어에 필요한 비품 일체를 관리사가 직접 지참하여 방문합니다.</span></div></div>
      <div class="pl"><i>Ⅱ</i><div><b>고객님 준비물은 편한 복장과 공간뿐</b><span>매트 1장이 펼쳐질 정도의 거실이나 방 공간만 확보해 주시면 되며, 관리 후 가볍게 샤워할 수 있는 환경이면 충분합니다.</span></div></div>
      <div class="pl"><i>Ⅲ</i><div><b>호텔·레지던스 숙소 호출 가능 여부</b><span>{ko_name} 내 자택·오피스텔은 물론 호텔, 모텔, 레지던스 숙소에서도 투숙 중인 호실과 프런트 출입 안내만 확인되면 동일하게 이용 가능합니다.</span></div></div>
    </div>
    <div class="flow">
      <div class="st"><b>1단계 · 희망 시각과 위치 전달</b><span>계신 곳({ko_name} 내 동네 또는 숙소명)과 원하시는 도착 시각을 알려주세요.</span></div>
      <div class="st"><b>2단계 · 코스 및 시간 확정</b><span>타이·아로마·스페셜 중 코스와 60·90·120분 중 분량을 선택해 총 비용을 확인합니다.</span></div>
      <div class="st"><b>3단계 · 관리사 배정 및 방문</b><span>약속된 시각에 비품을 지참해 방문하며, 도착 후 세기와 향을 맞춰 바로 시작합니다.</span></div>
    </div>
  </div>
</section>

<!-- 3. 선택 기준 및 주의사항(신뢰성 검증) 섹션 -->
<section>
  <div class="w rv">
    <div class="head"><span class="idx">03 SAFETY &amp; TRUST</span><i class="rule"></i></div>
    <h2>건전 업체 구별법과<br>예약 전 꼭 확인할 주의사항</h2>
    <div class="card-list">
      <div class="card">
        <span class="badge">선입금 사기 예방 수칙</span>
        <h3>예약금·보증금 선입금은 절대 피하세요</h3>
        <p>정상적인 건전 홈케어 업체는 출장비, 안전보증금, 예약금 명목의 <strong>선입금을 일절 요구하지 않습니다.</strong> 관리사가 계신 곳에 도착해 대면한 뒤 결제하는 <strong>100% 후불제</strong>인지 반드시 먼저 확인하세요.</p>
      </div>
      <div class="card">
        <span class="badge">여성 전용 &amp; 관리사 확인</span>
        <h3>건전 관리 기준과 여성 고객 맞춤 배정</h3>
        <p>과도한 노출 사진이나 비정상적으로 낮은 가격으로 유인하는 곳은 피해야 합니다. 여성 전용 홈케어 이용 시에는 여성 관리사 배정 여부와 전문 테라피 이수 경력을 사전에 명확히 안내받으실 수 있습니다.</p>
      </div>
      <div class="card">
        <span class="badge">결제 방식 비교</span>
        <h3>현금 · 계좌이체 · 카드결제 차이 안내</h3>
        <p>현장 도착 후 <strong>현금 및 즉시 계좌이체</strong>가 가장 기본적인 결제 방식이며, 카드 단말기 결제를 원하시는 경우 부가세 및 수수료 기준이 다를 수 있으므로 예약 문의 시 미리 말씀해 주시면 정확히 안내해 드립니다.</p>
      </div>
    </div>
  </div>
</section>

<!-- 4. 목적·대상별 맞춤 추천 섹션 -->
<section>
  <div class="w rv">
    <div class="head"><span class="idx">04 RECOMMEND</span><i class="rule"></i></div>
    <h2>상황과 대상에 따라 고르는<br>목적별 맞춤 추천 가이드</h2>
    <div class="pledge">
      <div class="pl"><i>01</i><div><b>목·어깨 뭉침 : 스포츠·타이 vs 아로마</b><span>장시간 업무나 운전으로 목·어깨·등 근육이 단단하게 뭉쳤다면 깊은 압과 스트레칭 위주의 <strong>스포츠·타이 케어</strong>를, 근육 긴장과 함께 불면·스트레스가 동반된다면 부드러운 오일 수기 중심의 <strong>아로마 케어</strong>를 추천합니다.</span></div></div>
      <div class="pl"><i>02</i><div><b>산후조리 시작 시기 및 관리 포인트</b><span>자연분만은 출산 후 약 2~3주, 제왕절개는 수술 부위가 충분히 아문 4~6주 이후 전문의 상담 후 시작하는 것이 안전합니다. 복부 압박을 피하고 하체 부종과 어깨·손목 순환을 돕는 저자극 아로마 케어가 적합합니다.</span></div></div>
      <div class="pl"><i>03</i><div><b>부모님 효도 방문 케어 추천 코스</b><span>거동이나 외출이 번거로운 부모님께는 댁에서 편히 받으실 수 있는 <strong>90분 아로마·경락 릴렉싱 코스</strong>가 인기가 높습니다. 연세와 골밀도에 맞춰 과한 강압 대신 부드러운 이완 위주로 세심하게 조절해 드립니다.</span></div></div>
      <div class="pl"><i>04</i><div><b>커플·부부 홈케어 동시 진행 안내</b><span>부부나 커플이 함께 이용하실 경우 예약 시 2인 동시 케어를 요청하시면 관리사 2명이 함께 방문하여 거실이나 안방에서 나란히 편안한 휴식을 즐기실 수 있습니다.</span></div></div>
    </div>
    <p class="note">24시간 상담이 열려 있으며, {ko_name} 내 계신 위치와 원하시는 코스·인원을 알려주시면 정확한 비용과 방문 가능 시각을 즉시 안내해 드립니다.</p>
    <a class="more" href="{DOMAIN}/">수원 다른 동네 시세·가이드 보기</a>
  </div>
</section>

<footer>
  <div class="w">
    <span>{BRAND}</span>
    <span>&copy; 2026 {BRAND}</span>
  </div>
</footer>

<div class="dock">
  <div class="w">
    <a class="ask" href="tel:{PHONE_TEL}">시세 및 예약 문의 · {PHONE_DISPLAY}</a>
  </div>
</div>

</body>
</html>"""

        with open(f"{slug}/index.html", "w", encoding="utf-8") as f:
            f.write(html)

        sitemap_urls.append(f"  <url><loc>{DOMAIN}/{slug}/</loc><lastmod>{TODAY[:10]}</lastmod><priority>0.8</priority></url>")

    # sitemap.xml 생성
    sitemap_content = '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
    sitemap_content += "\n".join(sitemap_urls) + "\n</urlset>"
    with open("sitemap.xml", "w", encoding="utf-8") as f:
        f.write(sitemap_content)

    # robots.txt 생성
    with open("robots.txt", "w", encoding="utf-8") as f:
        f.write(f"User-agent: *\nAllow: /\nSitemap: {DOMAIN}/sitemap.xml\n")

    print(f"총 {len(AREAS)}개 수원 지역 페이지 및 sitemap.xml, robots.txt 생성 완료!")

if __name__ == "__main__":
    build_area_pages()
# -*- coding: utf-8 -*-
"""HW008《第八回 河南》图"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from figlib_page import page

A_HTML = r"""
<div style="max-width:820px;margin:0 auto">
<svg viewBox="0 30 760 364" preserveAspectRatio="xMidYMid meet" style="width:760px;max-width:100%;height:364px;display:block">
  <g>
    <rect x="28" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="42" y="84" font-size="10" fill="#8C2E23" stroke="none">一　犁鏵</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M44 272 L238 272" stroke-width="0.12"/>
      <path d="M100 210 Q142 206 184 210 L154 270 Q142 275 130 270 Z" stroke-width="0.34"/>
      <path d="M142 212 L142 268" stroke-width="0.12"/>
      <path d="M120 216 L136 264 M164 216 L148 264" stroke-width="0.05"/>
      <path d="M130 194 L154 194 L154 210 L130 210 Z" stroke-width="0.24"/>
      <path d="M136 194 L136 210 M148 194 L148 210" stroke-width="0.07"/>
      <path d="M100 210 L96 206 M184 210 L188 206" stroke-width="0.06"/>
    </g>
    <text x="141" y="100" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">鐵鏵　上有銎</text>
    <text x="141" y="112" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">鏵入土　則河南可田</text>
    <text x="141" y="292" text-anchor="middle" font-size="9" fill="#1B1A17" stroke="none">一具犁铧</text>
    <text x="141" y="312" text-anchor="middle" font-size="7.5" fill="#6B655C" stroke="none">器不改　而地易主</text>
  </g>

  <g>
    <rect x="266" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="280" y="84" font-size="10" fill="#8C2E23" stroke="none">二　粟囊</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M280 272 L484 272" stroke-width="0.12"/>
      <path d="M338 208 Q330 234 334 262 L426 262 Q430 234 422 208" stroke-width="0.3"/>
      <path d="M338 208 Q348 202 358 208 Q368 214 378 208 Q388 202 398 208 Q408 214 418 208 Q422 204 422 208" stroke-width="0.18"/>
      <path d="M344 226 L416 226 M344 231 L416 231" stroke-width="0.14"/>
      <path d="M352 216 L352 260 M372 214 L372 260 M392 214 L392 260 M412 216 L412 260" stroke-width="0.05"/>
      <path d="M348 236 Q352 250 350 260 M412 238 Q408 250 410 260" stroke-width="0.04"/>
      <path d="M356 228 Q352 236 354 244 M406 228 Q410 236 408 244" stroke-width="0.1"/>
      <path d="M334 262 L326 266 M426 262 L434 266" stroke-width="0.08"/>
      <g stroke-width="0.06">
        <path d="M444 266 L450 262 M456 268 L462 264 M468 265 L474 261"/>
      </g>
    </g>
    <text x="380" y="100" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">一囊之粟　自关东来</text>
    <text x="380" y="112" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">转者费十　食者一</text>
    <text x="380" y="292" text-anchor="middle" font-size="9" fill="#1B1A17" stroke="none">一囊之粟</text>
    <text x="380" y="312" text-anchor="middle" font-size="7.5" fill="#6B655C" stroke="none">粟在其城　则守者不去</text>
  </g>

  <g>
    <rect x="504" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="518" y="84" font-size="10" fill="#8C2E23" stroke="none">三　鹽印</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M512 272 L724 272" stroke-width="0.12"/>
      <path d="M584 236 L650 236 L650 268 L584 268 Z" stroke-width="0.34"/>
      <path d="M590 242 L644 242 M590 248 L644 248" stroke-width="0.05"/>
      <path d="M606 236 Q606 224 617 224 Q628 224 628 236" stroke-width="0.26"/>
      <path d="M584 256 L650 256 M617 236 L617 268" stroke-width="0.1"/>
      <path d="M596 262 L606 252 M638 262 L628 252" stroke-width="0.03"/>
      <g stroke-width="0.14">
        <path d="M666 268 L676 254 L686 268 Z"/>
        <path d="M690 268 L697 258 L704 268 Z"/>
        <path d="M674 252 L680 242 L686 252 Z"/>
      </g>
    </g>
    <text x="618" y="100" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">鼻鈕　鹽官之印</text>
    <text x="618" y="112" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">官自卖　则价不由市</text>
    <text x="618" y="292" text-anchor="middle" font-size="9" fill="#1B1A17" stroke="none">一枚盐印</text>
    <text x="618" y="312" text-anchor="middle" font-size="7.5" fill="#6B655C" stroke="none">盐铁之利　以佐边费</text>
  </g>
</svg>
<div style="text-align:center;font-size:11.5px;color:#6B655C;margin-top:2px;letter-spacing:.5px">
第八回　义理三物：一具犁铧、一囊之粟、一枚盐印
</div>
</div>
"""

B_HTML = r"""
<div style="max-width:820px;margin:0 auto">
<svg viewBox="0 30 760 364" preserveAspectRatio="xMidYMid meet" style="width:760px;max-width:100%;height:364px;display:block">
  <g>
    <rect x="28" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="42" y="84" font-size="10" fill="#8C2E23" stroke="none">一　河塞</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M44 272 L238 272" stroke-width="0.12"/>
      <path d="M62 218 L118 218 L118 234 L62 234 Z" stroke-width="0.28"/>
      <path d="M160 218 L216 218 L216 234 L160 234 Z" stroke-width="0.28"/>
      <path d="M62 218 L62 210 L74 210 L74 218 M86 218 L86 210 L98 210 L98 218 M108 218 L108 210 L118 210 L118 218" stroke-width="0.2"/>
      <path d="M160 218 L160 210 L172 210 L172 218 M184 218 L184 210 L196 210 L196 218 M206 218 L206 210 L216 210 L216 218" stroke-width="0.2"/>
      <path d="M118 226 L160 226" stroke-width="0.1"/>
      <path d="M118 214 Q139 208 160 214" stroke-width="0.2"/>
      <path d="M112 236 Q132 246 146 258 M166 236 Q150 248 138 258" stroke-width="0.1"/>
      <path d="M120 252 Q140 262 158 252" stroke-width="0.08"/>
      <path d="M126 244 Q140 250 154 244" stroke-width="0.06"/>
      <path d="M62 234 L62 266 M216 234 L216 266" stroke-width="0.12"/>
      <path d="M62 266 L54 270 M216 266 L224 270" stroke-width="0.06"/>
    </g>
    <text x="141" y="100" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">兩塞相望　河貫其中</text>
    <text x="141" y="112" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">因河为固　则不筑墙</text>
    <text x="141" y="292" text-anchor="middle" font-size="9" fill="#1B1A17" stroke="none">一河为塞</text>
    <text x="141" y="312" text-anchor="middle" font-size="7.5" fill="#6B655C" stroke="none">省于筑　而费于守</text>
  </g>

  <g>
    <rect x="266" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="280" y="84" font-size="10" fill="#8C2E23" stroke="none">二　倉</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M280 272 L484 272" stroke-width="0.12"/>
      <path d="M324 240 L436 240 L436 264 L324 264 Z" stroke-width="0.3"/>
      <path d="M320 240 L380 210 L440 240" stroke-width="0.3"/>
      <path d="M330 240 L380 216 L430 240" stroke-width="0.1"/>
      <path d="M330 240 L330 264 M430 240 L430 264" stroke-width="0.16"/>
      <path d="M340 264 L340 250 M360 264 L360 250 M380 264 L380 250 M400 264 L400 250 M420 264 L420 250" stroke-width="0.05"/>
      <path d="M366 264 L366 246 L394 246 L394 264" stroke-width="0.24"/>
      <path d="M372 264 L372 252 M388 264 L388 252" stroke-width="0.06"/>
      <path d="M380 210 L380 204" stroke-width="0.1"/>
      <path d="M324 264 L316 268 M436 264 L444 268" stroke-width="0.08"/>
    </g>
    <text x="380" y="100" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">倉在城中　粟在其内</text>
    <text x="380" y="112" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">粟在其城　则民不徙</text>
    <text x="380" y="292" text-anchor="middle" font-size="9" fill="#1B1A17" stroke="none">一仓在城</text>
    <text x="380" y="312" text-anchor="middle" font-size="7.5" fill="#6B655C" stroke="none">守者不去　以其有粟</text>
  </g>

  <g>
    <rect x="504" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="518" y="84" font-size="10" fill="#8C2E23" stroke="none">三　大將軍印</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M512 272 L724 272" stroke-width="0.12"/>
      <path d="M556 262 L680 262 L680 270 L556 270 Z" stroke-width="0.24"/>
      <path d="M566 270 L566 272 M670 270 L670 272" stroke-width="0.1"/>
      <path d="M594 240 L642 240 L642 262 L594 262 Z" stroke-width="0.34"/>
      <path d="M600 246 L636 246 M600 252 L636 252" stroke-width="0.05"/>
      <path d="M618 240 L618 234" stroke-width="0.14"/>
      <path d="M610 234 Q610 220 618 220 Q626 220 626 234" stroke-width="0.26"/>
      <path d="M594 256 L642 256 M618 240 L618 262" stroke-width="0.1"/>
      <path d="M604 259 L614 249 M632 259 L624 249" stroke-width="0.03"/>
      <path d="M690 262 L690 236 L712 236 L712 262" stroke-width="0.16"/>
      <path d="M690 236 L701 228 L712 236" stroke-width="0.14"/>
      <path d="M696 262 L696 242 M706 262 L706 242" stroke-width="0.05"/>
    </g>
    <text x="618" y="100" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">印在案上　拜在軍中</text>
    <text x="618" y="112" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">位在丞相上　而功在其先</text>
    <text x="618" y="292" text-anchor="middle" font-size="9" fill="#1B1A17" stroke="none">一印在军</text>
    <text x="618" y="312" text-anchor="middle" font-size="7.5" fill="#6B655C" stroke="none">诸将皆属　属者其制</text>
  </g>
</svg>
<div style="text-align:center;font-size:11.5px;color:#6B655C;margin-top:2px;letter-spacing:.5px">
第八回　义理三事：一河为塞、一仓在城、一印在军
</div>
</div>
"""


def a():
    return page("鏵粟鹽", "卷一 建元　第八回　犁鏵　粟　鹽印", A_HTML, height=600, tip="三格：犁铧·粟·盐印")


def b():
    return page("河倉印", "卷一 建元　第八回　河塞　倉　大將軍印", B_HTML, height=600, tip="三格：河塞·仓·大将军印")


FIGS = {"lu008-a-sanwu": a, "lu008-b-sanshi": b}

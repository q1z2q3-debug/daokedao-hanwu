# -*- coding: utf-8 -*-
"""HW029《第二十九回 昭》图"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from figlib_page import page

HEAD = '<div style="max-width:820px;margin:0 auto">\n<svg viewBox="0 30 760 364" preserveAspectRatio="xMidYMid meet" style="width:760px;max-width:100%;height:auto;display:block">\n'

A_HTML = HEAD + r"""
  <g>
    <rect x="28" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="42" y="84" font-size="10" fill="#8C2E23" stroke="none">一　幼</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.4">
      <path d="M44 272 L238 272" stroke-width="0.16"/>
      <path d="M74 268 L206 268 M80 262 L200 262 M86 256 L194 256" stroke-width="0.35"/>
      <path d="M74 268 L74 272 M206 268 L206 272 M80 262 L80 268 M200 262 L200 268" stroke-width="0.2"/>
      <path d="M96 256 L96 208 M186 256 L186 208" stroke-width="0.7"/>
      <path d="M90 204 L102 204 M180 204 L192 204" stroke-width="0.5"/>
      <path d="M96 208 L186 208" stroke-width="0.2"/>
      <path d="M120 252 L162 252 L162 240 L120 240 Z" stroke-width="0.6"/>
      <path d="M120 240 L120 224 L162 224 L162 240" stroke-width="0.55"/>
      <path d="M124 252 L124 256 M158 252 L158 256" stroke-width="0.3"/>
      <path d="M112 256 L112 240 M170 256 L170 240" stroke-width="0.3"/>
    </g>
    <text x="141" y="100" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">前殿之座　足不及地</text>
    <text x="141" y="112" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">帝八岁　不能亲朝</text>
    <text x="141" y="292" text-anchor="middle" font-size="9" fill="#1B1A17" stroke="none">一殿之虚</text>
    <text x="141" y="312" text-anchor="middle" font-size="7.5" fill="#6B655C" stroke="none">座虚而事行　行者非其人</text>
  </g>

  <g>
    <rect x="266" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="280" y="84" font-size="10" fill="#8C2E23" stroke="none">二　光</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.4">
      <path d="M282 272 L476 272" stroke-width="0.16"/>
      <path d="M318 272 L318 214 L410 214 L410 272" stroke-width="0.65"/>
      <path d="M312 210 L416 210" stroke-width="0.6"/>
      <path d="M360 214 L360 272" stroke-width="0.2"/>
      <path d="M318 232 L410 232" stroke-width="0.14"/>
      <path d="M330 258 L352 258 L352 268 L330 268 Z" stroke-width="0.45"/>
      <path d="M334 254 L348 254 L348 258 L334 258 Z" stroke-width="0.4"/>
      <path d="M330 268 L352 268" stroke-width="0.3"/>
      <path d="M368 256 L392 256 L392 268 L368 268 Z" stroke-width="0.45"/>
      <path d="M372 250 L388 250 L388 256 L372 256 Z" stroke-width="0.4"/>
      <path d="M376 246 L384 246 L384 250 L376 250 Z" stroke-width="0.35"/>
      <path d="M428 246 L450 238 L454 248 L432 256 Z" stroke-width="0.5"/>
      <path d="M434 248 L448 243" stroke-width="0.16"/>
      <path d="M416 252 L428 248" stroke-width="0.3"/>
    </g>
    <text x="378" y="100" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">尚书之门　日出而启</text>
    <text x="378" y="112" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">天下之牍入焉　日数百</text>
    <text x="378" y="292" text-anchor="middle" font-size="9" fill="#1B1A17" stroke="none">一牍之出</text>
    <text x="378" y="312" text-anchor="middle" font-size="7.5" fill="#6B655C" stroke="none">决已乃闻　闻者受成而已</text>
  </g>

  <g>
    <rect x="504" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="518" y="84" font-size="10" fill="#8C2E23" stroke="none">三　燕</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.4">
      <path d="M520 272 L714 272" stroke-width="0.16"/>
      <path d="M540 272 L540 206 L606 206 L606 272" stroke-width="0.65"/>
      <path d="M534 200 L612 200" stroke-width="0.6"/>
      <path d="M552 206 L552 272 M594 206 L594 272" stroke-width="0.2"/>
      <path d="M552 220 L594 220 M552 236 L594 236" stroke-width="0.14"/>
      <path d="M524 206 L524 272 M622 206 L622 272" stroke-width="0.3"/>
      <path d="M624 248 L688 248 L688 264 L624 264 Z" stroke-width="0.6"/>
      <path d="M630 248 L656 226 L682 248" stroke-width="0.45"/>
      <circle cx="638" cy="266" r="7" stroke-width="0.45"/>
      <circle cx="674" cy="266" r="7" stroke-width="0.45"/>
      <path d="M624 256 L604 264" stroke-width="0.4"/>
    </g>
    <text x="618" y="100" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">燕王旦　国在蓟</text>
    <text x="618" y="112" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">最长而不得立　使至长安</text>
    <text x="618" y="292" text-anchor="middle" font-size="9" fill="#1B1A17" stroke="none">一邸之车</text>
    <text x="618" y="312" text-anchor="middle" font-size="7.5" fill="#6B655C" stroke="none">以人之怨　为己之资</text>
  </g>
</svg>
</div>
"""

B_HTML = HEAD + r"""
  <g>
    <rect x="28" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="42" y="84" font-size="10" fill="#8C2E23" stroke="none">一　盐</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.4">
      <path d="M44 272 L238 272" stroke-width="0.16"/>
      <path d="M76 242 L164 242 L152 268 L88 268 Z" stroke-width="0.75"/>
      <path d="M72 238 L168 238 L164 244 L76 244 Z" stroke-width="0.55"/>
      <path d="M76 250 Q66 255 76 260" stroke-width="0.35"/>
      <path d="M164 250 Q174 255 164 260" stroke-width="0.35"/>
      <path d="M74 240 L74 236 M166 240 L166 236" stroke-width="0.3"/>
      <path d="M96 268 L96 272 M144 268 L144 272 M120 268 L120 272" stroke-width="0.45"/>
      <path d="M170 268 L206 268 L202 252 L174 252 Z" stroke-width="0.55"/>
      <path d="M172 252 L204 252" stroke-width="0.35"/>
      <path d="M186 250 L186 240" stroke-width="0.3"/>
      <path d="M182 244 L190 244" stroke-width="0.3"/>
      <path d="M60 268 L74 268" stroke-width="0.4"/>
      <path d="M56 264 L74 264 L70 268 L60 268 Z" stroke-width="0.35"/>
    </g>
    <text x="139" y="100" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">铁官之釜　榷酤之量</text>
    <text x="139" y="112" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">始元六年　罢其半</text>
    <text x="139" y="292" text-anchor="middle" font-size="9" fill="#1B1A17" stroke="none">一釜之盐</text>
    <text x="139" y="312" text-anchor="middle" font-size="7.5" fill="#6B655C" stroke="none">道得则利为用　道失则利为害</text>
  </g>

  <g>
    <rect x="266" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="280" y="84" font-size="10" fill="#8C2E23" stroke="none">二　武</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.4">
      <path d="M282 272 L476 272" stroke-width="0.16"/>
      <path d="M370 272 L370 200" stroke-width="0.8"/>
      <path d="M370 200 L370 194" stroke-width="0.5"/>
      <path d="M366 194 L374 194 L374 190 L366 190 Z" stroke-width="0.4"/>
      <path d="M370 200 Q358 212 350 238" stroke-width="0.4"/>
      <path d="M370 200 Q364 214 360 242" stroke-width="0.4"/>
      <path d="M370 200 L370 246" stroke-width="0.35"/>
      <path d="M370 200 Q376 214 380 242" stroke-width="0.4"/>
      <path d="M370 200 Q382 212 390 238" stroke-width="0.4"/>
      <path d="M348 238 L344 244 M352 240 L350 246 M358 242 L356 248 M366 246 L364 252 M374 246 L376 252 M382 242 L384 248 M390 240 L392 246 M392 238 L396 244" stroke-width="0.28"/>
      <path d="M406 250 L452 250 L452 268 L406 268 Z" stroke-width="0.5"/>
      <path d="M410 256 L448 256 M410 262 L448 262" stroke-width="0.14"/>
      <path d="M404 256 L406 256 M452 256 L454 256" stroke-width="0.25"/>
    </g>
    <text x="378" y="100" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">十九年　节旄尽落</text>
    <text x="378" y="112" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">须发尽白　从者九人至者一人</text>
    <text x="378" y="292" text-anchor="middle" font-size="9" fill="#1B1A17" stroke="none">一节之旄</text>
    <text x="378" y="312" text-anchor="middle" font-size="7.5" fill="#6B655C" stroke="none">旄落而竿存　存者其人</text>
  </g>

  <g>
    <rect x="504" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="518" y="84" font-size="10" fill="#8C2E23" stroke="none">三　变</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.4">
      <path d="M520 272 L714 272" stroke-width="0.16"/>
      <path d="M556 272 L556 226 L650 226 L650 272" stroke-width="0.7"/>
      <path d="M550 222 L656 222" stroke-width="0.65"/>
      <path d="M570 226 L570 272 M636 226 L636 272" stroke-width="0.2"/>
      <path d="M574 236 L632 236" stroke-width="0.25"/>
      <path d="M578 242 L600 242 L600 248 L578 248 Z" stroke-width="0.4"/>
      <path d="M606 242 L628 242 L628 248 L606 248 Z" stroke-width="0.4"/>
      <path d="M598 244 L606 244" stroke-width="0.2"/>
      <path d="M584 262 L584 272 M620 262 L620 272" stroke-width="0.3"/>
      <path d="M574 258 L630 258" stroke-width="0.14"/>
    </g>
    <text x="603" y="100" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">元凤元年九月　事觉</text>
    <text x="603" y="112" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">廷尉之狱　书其名不书其状</text>
    <text x="603" y="292" text-anchor="middle" font-size="9" fill="#1B1A17" stroke="none">一狱之门</text>
    <text x="603" y="312" text-anchor="middle" font-size="7.5" fill="#6B655C" stroke="none">一朝之争　定于一夕</text>
  </g>
</svg>
</div>
"""

def a():
    return page("一殿之虚", "幼·光·燕", A_HTML, height=600, tip="第二十九回 图一：殿座虚设，尚书门牍，燕邸之车")

def b():
    return page("一釜之盐", "盐·武·变", B_HTML, height=600, tip="第二十九回 图二：铁釜榷酤，节旄尽落，廷尉之门")

FIGS = {"lu029-a-sanwu": a, "lu029-b-sanshi": b}

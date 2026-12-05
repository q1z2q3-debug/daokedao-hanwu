# -*- coding: utf-8 -*-
"""HW026《第二十六回 顧命》图"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from figlib_page import page

HEAD = '<div style="max-width:820px;margin:0 auto">\n<svg viewBox="0 30 760 364" preserveAspectRatio="xMidYMid meet" style="width:760px;max-width:100%;height:auto;display:block">\n'

A_HTML = HEAD + r"""
  <g>
    <rect x="28" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="42" y="84" font-size="10" fill="#8C2E23" stroke="none">一　光</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.4">
      <path d="M44 272 L238 272" stroke-width="0.16"/>
      <path d="M118 228 L122 204 L160 204 L164 228 Z" stroke-width="0.7"/>
      <path d="M108 228 L174 228" stroke-width="0.65"/>
      <path d="M122 210 L160 210 M124 216 L158 216 M126 222 L156 222" stroke-width="0.2"/>
      <path d="M126 228 L126 232 M156 228 L156 232" stroke-width="0.3"/>
    </g>
    <text x="141" y="100" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">奉车都尉　光禄大夫</text>
    <text x="141" y="112" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">出则奉车　入侍左右</text>
    <text x="141" y="292" text-anchor="middle" font-size="9" fill="#1B1A17" stroke="none">一冠之近</text>
    <text x="141" y="312" text-anchor="middle" font-size="7.5" fill="#6B655C" stroke="none">二十年不失尺寸　此其可托</text>
  </g>

  <g>
    <rect x="266" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="280" y="84" font-size="10" fill="#8C2E23" stroke="none">二　桀</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.4">
      <path d="M280 272 L484 272" stroke-width="0.16"/>
      <path d="M316 218 Q380 186 444 218" stroke-width="0.8"/>
      <path d="M316 218 L444 218" stroke-width="0.25"/>
      <path d="M380 218 L380 272" stroke-width="0.7"/>
      <path d="M366 272 L394 272" stroke-width="0.5"/>
      <path d="M330 214 L322 226 M352 204 L348 218 M380 198 L380 212 M408 204 L412 218 M430 214 L438 226" stroke-width="0.3"/>
    </g>
    <text x="380" y="100" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">从甘泉　天大风雨</text>
    <text x="380" y="112" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">解盖持之　自当风雨</text>
    <text x="380" y="292" text-anchor="middle" font-size="9" fill="#1B1A17" stroke="none">一盖之忠</text>
    <text x="380" y="312" text-anchor="middle" font-size="7.5" fill="#6B655C" stroke="none">一言中意　位随之</text>
  </g>

  <g>
    <rect x="504" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="518" y="84" font-size="10" fill="#8C2E23" stroke="none">三　殺</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.4">
      <path d="M516 272 L712 272" stroke-width="0.16"/>
      <path d="M566 272 L566 210 L688 210 L688 272" stroke-width="0.7"/>
      <path d="M560 210 L694 210 L694 202 L560 202 Z" stroke-width="0.75"/>
      <path d="M626 272 L626 236 L644 236 L644 272" stroke-width="0.55"/>
      <path d="M635 236 L635 272" stroke-width="0.25"/>
      <path d="M540 272 L540 190" stroke-width="0.6"/>
      <path d="M534 190 L546 190" stroke-width="0.5"/>
      <path d="M538 196 L538 246 L548 242 L548 254 L538 258" stroke-width="0.4"/>
    </g>
    <text x="618" y="100" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">钩弋夫人死云阳宫</text>
    <text x="618" y="112" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">暴风扬尘　使者夜殡之</text>
    <text x="618" y="292" text-anchor="middle" font-size="9" fill="#1B1A17" stroke="none">一门之素</text>
    <text x="618" y="312" text-anchor="middle" font-size="7.5" fill="#6B655C" stroke="none">主少母壮　为其子之地</text>
  </g>
</svg>
</div>
"""

B_HTML = HEAD + r"""
  <g>
    <rect x="28" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="42" y="84" font-size="10" fill="#8C2E23" stroke="none">一　圖</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.4">
      <path d="M44 272 L238 272" stroke-width="0.16"/>
      <path d="M104 236 L104 256 A10 10 0 0 0 122 256 L122 236" stroke-width="0.6"/>
      <path d="M104 246 A9 10 0 0 0 122 246" stroke-width="0.35"/>
      <path d="M122 238 L122 234 L120 236" stroke-width="0"/>
      <path d="M164 236 L164 256 A10 10 0 0 1 182 256 L182 236" stroke-width="0.6"/>
      <path d="M164 246 A9 10 0 0 1 182 246" stroke-width="0.35"/>
      <path d="M122 238 L164 238" stroke-width="0.5"/>
      <path d="M122 254 L164 254" stroke-width="0.5"/>
      <path d="M128 228 L156 228 M128 264 L156 264" stroke-width="0.14"/>
      <path d="M132 244 L152 244" stroke-width="0.2"/>
    </g>
    <text x="141" y="100" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">黄门画周公负成王图</text>
    <text x="141" y="112" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">图成而赐光　光受不言</text>
    <text x="141" y="292" text-anchor="middle" font-size="9" fill="#1B1A17" stroke="none">一图之托</text>
    <text x="141" y="312" text-anchor="middle" font-size="7.5" fill="#6B655C" stroke="none">诏言其名　图言其事</text>
  </g>

  <g>
    <rect x="266" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="280" y="84" font-size="10" fill="#8C2E23" stroke="none">二　璽</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.4">
      <path d="M280 272 L484 272" stroke-width="0.16"/>
      <path d="M360 212 L400 212 L400 260 L360 260 Z" stroke-width="0.8"/>
      <path d="M368 212 L368 186 Q380 174 392 186 L392 212" stroke-width="0.6"/>
      <path d="M362 194 L398 194" stroke-width="0.2"/>
      <path d="M366 220 L394 220 M366 230 L394 230 M366 240 L394 240 M366 250 L394 250" stroke-width="0.14"/>
      <path d="M380 220 L380 260" stroke-width="0.16"/>
      <path d="M368 186 L348 202 L348 246" stroke-width="0.3"/>
      <path d="M392 186 L412 202 L412 246" stroke-width="0.3"/>
    </g>
    <text x="380" y="100" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">立少子弗陵为皇太子</text>
    <text x="380" y="112" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">时年八岁　遗诏藏于禁中</text>
    <text x="380" y="292" text-anchor="middle" font-size="9" fill="#1B1A17" stroke="none">一玺之少</text>
    <text x="380" y="312" text-anchor="middle" font-size="7.5" fill="#6B655C" stroke="none">嗣定于八岁　政出于一人</text>
  </g>

  <g>
    <rect x="504" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="518" y="84" font-size="10" fill="#8C2E23" stroke="none">三　託</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.4">
      <path d="M516 272 L712 272" stroke-width="0.16"/>
      <path d="M528 236 L664 236 L664 244 L528 244 Z" stroke-width="0.7"/>
      <path d="M546 244 L538 272" stroke-width="0.6"/>
      <path d="M648 244 L656 272" stroke-width="0.6"/>
      <path d="M534 264 L546 264 M650 264 L662 264" stroke-width="0.3"/>
      <path d="M688 272 L688 200" stroke-width="0.55"/>
      <path d="M688 200 A7 7 0 1 1 688 200.1" stroke-width="0.5"/>
      <path d="M684 272 L692 272" stroke-width="0.3"/>
    </g>
    <text x="618" y="100" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">光、日磾、桀、弘羊　同受遗诏</text>
    <text x="618" y="112" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">四臣并命　而无一人为长</text>
    <text x="618" y="292" text-anchor="middle" font-size="9" fill="#1B1A17" stroke="none">一几之托</text>
    <text x="618" y="312" text-anchor="middle" font-size="7.5" fill="#6B655C" stroke="none">多托以防专　专卒出于一</text>
  </g>
</svg>
</div>
"""

def a():
    return page("一冠之近", "光·桀·殺", A_HTML, height=600, tip="第二十六回 图一：近臣之冠，解盖之忠，云阳之门")

def b():
    return page("一图之托", "圖·璽·託", B_HTML, height=600, tip="第二十六回 图二：负成王图，少子之玺，四臣受诏")

FIGS = {"lu026-a-sanwu": a, "lu026-b-sanshi": b}

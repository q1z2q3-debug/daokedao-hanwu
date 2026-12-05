# -*- coding: utf-8 -*-
"""HW027《第二十七回 遺詔》图"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from figlib_page import page

HEAD = '<div style="max-width:820px;margin:0 auto">\n<svg viewBox="0 30 760 364" preserveAspectRatio="xMidYMid meet" style="width:760px;max-width:100%;height:auto;display:block">\n'

A_HTML = HEAD + r"""
  <g>
    <rect x="28" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="42" y="84" font-size="10" fill="#8C2E23" stroke="none">一　封</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.4">
      <path d="M44 272 L238 272" stroke-width="0.16"/>
      <path d="M96 250 L186 250 L186 268 L96 268 Z" stroke-width="0.7"/>
      <path d="M102 244 L180 244 L180 250 L102 250 Z" stroke-width="0.6"/>
      <path d="M102 244 L102 232 L180 232 L180 244" stroke-width="0.55"/>
      <path d="M110 232 L110 272 M172 232 L172 272" stroke-width="0.35"/>
      <path d="M110 240 L172 240 M110 252 L172 252 M110 264 L172 264" stroke-width="0.3"/>
      <path d="M131 226 L149 226 L149 242 L131 242 Z" stroke-width="0.6"/>
      <path d="M134 230 L146 230 L146 238 L134 238 Z" stroke-width="0.35"/>
      <path d="M141 218 L141 226" stroke-width="0.3"/>
    </g>
    <text x="141" y="100" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">函以木　上有检</text>
    <text x="141" y="112" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">绳五周　泥封加玺</text>
    <text x="141" y="292" text-anchor="middle" font-size="9" fill="#1B1A17" stroke="none">一检之信</text>
    <text x="141" y="312" text-anchor="middle" font-size="7.5" fill="#6B655C" stroke="none">泥与玺合　则一诏行于天下</text>
  </g>

  <g>
    <rect x="266" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="280" y="84" font-size="10" fill="#8C2E23" stroke="none">二　喪</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.4">
      <path d="M280 272 L484 272" stroke-width="0.16"/>
      <path d="M330 272 L330 220 M430 272 L430 220" stroke-width="0.65"/>
      <path d="M320 220 L380 196 L440 220" stroke-width="0.65"/>
      <path d="M330 220 L330 232 M380 206 L380 224 M430 220 L430 232" stroke-width="0.3"/>
      <path d="M330 232 L380 212 L430 232" stroke-width="0.2"/>
      <path d="M348 250 L412 250 L412 268 L348 268 Z" stroke-width="0.45"/>
      <path d="M354 256 L406 256 M354 262 L406 262" stroke-width="0.14"/>
      <path d="M446 214 L446 268 L462 268 L462 214" stroke-width="0.5"/>
      <path d="M446 220 L462 220" stroke-width="0.2"/>
      <path d="M446 268 L450 262 L454 268 L458 262 L462 268" stroke-width="0.3"/>
      <path d="M450 226 L450 258 M458 226 L458 258" stroke-width="0.14"/>
    </g>
    <text x="380" y="100" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">斩衰三年　百官素服</text>
    <text x="380" y="112" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">哭临于宫　三日而敛</text>
    <text x="380" y="292" text-anchor="middle" font-size="9" fill="#1B1A17" stroke="none">一幄之素</text>
    <text x="380" y="312" text-anchor="middle" font-size="7.5" fill="#6B655C" stroke="none">仪定则人不敢乱</text>
  </g>

  <g>
    <rect x="504" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="518" y="84" font-size="10" fill="#8C2E23" stroke="none">三　罷</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.4">
      <path d="M516 272 L712 272" stroke-width="0.16"/>
      <path d="M566 272 L566 214 L686 214 L686 272" stroke-width="0.7"/>
      <path d="M560 214 L692 214 L692 206 L560 206 Z" stroke-width="0.7"/>
      <path d="M618 272 L618 240 L634 240 L634 272" stroke-width="0.5"/>
      <path d="M626 240 L626 272" stroke-width="0.25"/>
      <path d="M566 228 L686 236" stroke-width="0.45"/>
      <path d="M566 240 L686 248" stroke-width="0.45"/>
      <path d="M622 231 L636 232 L636 244 L622 243 Z" stroke-width="0.5"/>
      <path d="M626 235 L632 235" stroke-width="0.2"/>
    </g>
    <text x="618" y="100" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">罢宫馆希御幸者</text>
    <text x="618" y="112" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">罢方士入海求仙者　省徭减赋</text>
    <text x="618" y="292" text-anchor="middle" font-size="9" fill="#1B1A17" stroke="none">一封之罢</text>
    <text x="618" y="312" text-anchor="middle" font-size="7.5" fill="#6B655C" stroke="none">罢之晚　犹愈于不罢</text>
  </g>
</svg>
</div>
"""

B_HTML = HEAD + r"""
  <g>
    <rect x="28" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="42" y="84" font-size="10" fill="#8C2E23" stroke="none">一　璽</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.4">
      <path d="M44 272 L238 272" stroke-width="0.16"/>
      <path d="M100 216 L128 216 L128 242 L100 242 Z" stroke-width="0.55"/>
      <path d="M136 216 L164 216 L164 242 L136 242 Z" stroke-width="0.55"/>
      <path d="M172 216 L200 216 L200 242 L172 242 Z" stroke-width="0.55"/>
      <path d="M100 250 L128 250 L128 268 L100 268 Z" stroke-width="0.55"/>
      <path d="M136 250 L164 250 L164 268 L136 268 Z" stroke-width="0.55"/>
      <path d="M172 250 L200 250 L200 268 L172 268 Z" stroke-width="0.55"/>
      <path d="M106 222 L122 222 M142 222 L158 222 M178 222 L194 222" stroke-width="0.14"/>
      <path d="M106 256 L122 256 M142 256 L158 256 M178 256 L194 256" stroke-width="0.14"/>
      <path d="M141 216 L141 206 Q150 198 158 206 L158 216" stroke-width="0.5"/>
    </g>
    <text x="141" y="100" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">汉天子之玺凡六</text>
    <text x="141" y="112" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">行玺以封　信玺以发兵</text>
    <text x="141" y="292" text-anchor="middle" font-size="9" fill="#1B1A17" stroke="none">一玺之六</text>
    <text x="141" y="312" text-anchor="middle" font-size="7.5" fill="#6B655C" stroke="none">名异用异　而权分</text>
  </g>

  <g>
    <rect x="266" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="280" y="84" font-size="10" fill="#8C2E23" stroke="none">二　陵</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.4">
      <path d="M280 272 L484 272" stroke-width="0.16"/>
      <path d="M316 268 L316 224 L444 224 L444 268" stroke-width="0.35"/>
      <path d="M332 224 L428 224 L410 196 L350 196 Z" stroke-width="0.75"/>
      <path d="M350 196 L410 196" stroke-width="0.3"/>
      <path d="M344 210 L416 210" stroke-width="0.14"/>
      <path d="M362 196 L362 224 M398 196 L398 224" stroke-width="0.2"/>
      <path d="M366 224 L366 240 L394 240 L394 224" stroke-width="0.5"/>
      <path d="M316 240 L332 240 M444 240 L428 240" stroke-width="0.3"/>
    </g>
    <text x="380" y="100" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">茂陵在槐里之茂乡</text>
    <text x="380" y="112" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">陵高二十丈　方百四十丈</text>
    <text x="380" y="292" text-anchor="middle" font-size="9" fill="#1B1A17" stroke="none">一陵之高</text>
    <text x="380" y="312" text-anchor="middle" font-size="7.5" fill="#6B655C" stroke="none">数十年之赋　一人之藏</text>
  </g>

  <g>
    <rect x="504" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="518" y="84" font-size="10" fill="#8C2E23" stroke="none">三　賜</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.4">
      <path d="M516 272 L712 272" stroke-width="0.16"/>
      <path d="M552 244 A13 5 0 1 0 552 244.1" stroke-width="0"/>
      <path d="M548 246 L548 250 A14 5 0 0 0 576 250 L576 246" stroke-width="0.55"/>
      <path d="M548 244 A14 5 0 0 1 576 244" stroke-width="0.55"/>
      <path d="M590 254 L590 258 A14 5 0 0 0 618 258 L618 254" stroke-width="0.55"/>
      <path d="M590 252 A14 5 0 0 1 618 252" stroke-width="0.55"/>
      <path d="M562 234 L562 238 A14 5 0 0 0 590 238 L590 234" stroke-width="0.55"/>
      <path d="M562 232 A14 5 0 0 1 590 232" stroke-width="0.55"/>
      <path d="M638 266 L638 220 A6 4 0 0 1 650 220 L650 266" stroke-width="0.5"/>
      <path d="M650 266 L650 220 A6 4 0 0 1 662 220 L662 266" stroke-width="0.5"/>
      <path d="M662 266 L662 220 A6 4 0 0 1 674 220 L674 266" stroke-width="0.5"/>
      <path d="M634 240 L678 240 M634 250 L678 250" stroke-width="0.3"/>
      <path d="M644 246 L648 246 M656 246 L660 246 M668 246 L672 246" stroke-width="0.2"/>
    </g>
    <text x="618" y="100" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">赐诸侯王列侯二千石金</text>
    <text x="618" y="112" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">民爵一级　女子百户牛酒</text>
    <text x="618" y="292" text-anchor="middle" font-size="9" fill="#1B1A17" stroke="none">一赐之差</text>
    <text x="618" y="312" text-anchor="middle" font-size="7.5" fill="#6B655C" stroke="none">惠出于上　赋出于下</text>
  </g>
</svg>
</div>
"""

def a():
    return page("一检之信", "封·喪·罷", A_HTML, height=600, tip="第二十七回 图一：封检加玺，素幄哭临，封条待罢")

def b():
    return page("一玺之六", "璽·陵·賜", B_HTML, height=600, tip="第二十七回 图二：六玺分行，茂陵覆斗，赐金有差")

FIGS = {"lu027-a-sanwu": a, "lu027-b-sanshi": b}

# -*- coding: utf-8 -*-
"""HW025《第二十五回 轮台》图"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from figlib_page import page

HEAD = '<div style="max-width:820px;margin:0 auto">\n<svg viewBox="0 30 760 364" preserveAspectRatio="xMidYMid meet" style="width:760px;max-width:100%;height:auto;display:block">\n'

A_HTML = HEAD + r"""
  <g>
    <rect x="28" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="42" y="84" font-size="10" fill="#8C2E23" stroke="none">一　渠</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.4">
      <path d="M44 272 L238 272" stroke-width="0.16"/>
      <path d="M92 230 L196 230" stroke-width="0.75"/>
      <path d="M92 256 L196 256" stroke-width="0.75"/>
      <path d="M92 236 L196 236" stroke-width="0.25"/>
      <path d="M92 250 L196 250" stroke-width="0.25"/>
      <path d="M196 230 L196 256" stroke-width="0.5"/>
      <path d="M110 238 L110 248 M126 238 L126 248 M142 238 L142 248 M158 238 L158 248 M174 238 L174 248" stroke-width="0.14"/>
      <path d="M88 230 L88 222 L112 222 L112 230" stroke-width="0.5"/>
      <path d="M96 222 L96 216 M104 222 L104 216" stroke-width="0.3"/>
      <path d="M200 244 L214 250 L200 254" stroke-width="0.4"/>
      <path d="M200 252 L212 260" stroke-width="0.18"/>
    </g>
    <text x="141" y="100" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">故渠可溉田五千顷</text>
    <text x="141" y="112" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">渠废则沙入　水不为田用</text>
    <text x="141" y="292" text-anchor="middle" font-size="9" fill="#1B1A17" stroke="none">一渠之复</text>
    <text x="141" y="312" text-anchor="middle" font-size="7.5" fill="#6B655C" stroke="none">复渠者三年　而利在三年后</text>
  </g>

  <g>
    <rect x="266" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="280" y="84" font-size="10" fill="#8C2E23" stroke="none">二　亭</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.4">
      <path d="M280 272 L484 272" stroke-width="0.16"/>
      <path d="M336 272 L336 252 L436 252 L436 272" stroke-width="0.65"/>
      <path d="M348 252 L348 218 L424 218 L424 252" stroke-width="0.6"/>
      <path d="M342 218 L430 218 L430 210 L342 210 Z" stroke-width="0.7"/>
      <path d="M348 210 L362 196 L412 196 L424 210" stroke-width="0.6"/>
      <path d="M362 196 L412 196" stroke-width="0.3"/>
      <path d="M372 252 L372 234 L396 234 L396 252" stroke-width="0.5"/>
      <path d="M384 234 L384 252" stroke-width="0.25"/>
      <path d="M352 228 L366 228 M404 228 L418 228" stroke-width="0.14"/>
      <path d="M446 272 L446 190" stroke-width="0.6"/>
      <path d="M441 190 L451 190 L451 180 L441 180 Z" stroke-width="0.5"/>
      <path d="M440 272 L452 272" stroke-width="0.4"/>
      <path d="M456 272 L456 256 L468 256 L468 272" stroke-width="0.45"/>
      <path d="M456 264 L468 264" stroke-width="0.14"/>
    </g>
    <text x="380" y="100" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">稍筑列亭　连城而西</text>
    <text x="380" y="112" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">三十里一亭　烽燧相望</text>
    <text x="380" y="292" text-anchor="middle" font-size="9" fill="#1B1A17" stroke="none">一亭之守</text>
    <text x="380" y="312" text-anchor="middle" font-size="7.5" fill="#6B655C" stroke="none">亭不孤则道通　道通则田可守</text>
  </g>

  <g>
    <rect x="504" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="518" y="84" font-size="10" fill="#8C2E23" stroke="none">三　赋</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.4">
      <path d="M516 272 L712 272" stroke-width="0.16"/>
      <path d="M554 216 L562 218 L568 224 L570 232 L568 240 L562 246 L554 248 L546 246 L540 240 L538 232 L540 224 L546 218 Z" stroke-width="0.55"/>
      <path d="M550 228 L558 228 L558 236 L550 236 Z" stroke-width="0.35"/>
      <path d="M588 232 L596 234 L602 240 L604 248 L602 256 L596 262 L588 264 L580 262 L574 256 L572 248 L574 240 L580 234 Z" stroke-width="0.55"/>
      <path d="M584 244 L592 244 L592 252 L584 252 Z" stroke-width="0.35"/>
      <path d="M632 262 L632 224 M641 262 L641 224 M650 262 L650 224 M659 262 L659 224 M668 262 L668 224 M677 262 L677 224" stroke-width="0.5"/>
      <path d="M626 232 L683 232 M626 252 L683 252" stroke-width="0.4"/>
    </g>
    <text x="618" y="100" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">止擅赋　减已加者</text>
    <text x="618" y="112" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">算赋口钱　皆有常数</text>
    <text x="618" y="292" text-anchor="middle" font-size="9" fill="#1B1A17" stroke="none">一算之止</text>
    <text x="618" y="312" text-anchor="middle" font-size="7.5" fill="#6B655C" stroke="none">不擅取　则取者少而民力余</text>
  </g>
</svg>
</div>
"""

B_HTML = HEAD + r"""
  <g>
    <rect x="28" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="42" y="84" font-size="10" fill="#8C2E23" stroke="none">一　奏</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.4">
      <path d="M44 272 L238 272" stroke-width="0.16"/>
      <path d="M112 268 L112 196 L152 196 L152 268 Z" stroke-width="0.7"/>
      <path d="M108 214 L156 214" stroke-width="0.45"/>
      <path d="M108 250 L156 250" stroke-width="0.45"/>
      <path d="M158 224 L172 224 L172 238 L158 238 Z" stroke-width="0.5"/>
      <path d="M162 228 L168 228 L168 234 L162 234 Z" stroke-width="0.25"/>
      <path d="M118 204 L146 204 M118 212 L146 212 M118 222 L146 222 M118 230 L146 230 M118 238 L146 238 M118 246 L146 246 M118 254 L146 254" stroke-width="0.14"/>
      <path d="M118 232 L128 232 M136 240 L146 240" stroke-width="0.35"/>
    </g>
    <text x="141" y="100" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">丞相千秋　御史大夫弘羊奏</text>
    <text x="141" y="112" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">牍长一尺　编以绳　署其官</text>
    <text x="141" y="292" text-anchor="middle" font-size="9" fill="#1B1A17" stroke="none">一牍之请</text>
    <text x="141" y="312" text-anchor="middle" font-size="7.5" fill="#6B655C" stroke="none">奏言利不言害　上留而不下</text>
  </g>

  <g>
    <rect x="266" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="280" y="84" font-size="10" fill="#8C2E23" stroke="none">二　诏</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.4">
      <path d="M280 272 L484 272" stroke-width="0.16"/>
      <path d="M350 268 L350 206 L410 206 L410 268 Z" stroke-width="0.75"/>
      <path d="M356 268 L356 212 L404 212 L404 268 Z" stroke-width="0.3"/>
      <path d="M356 226 L404 226 M356 238 L404 238 M356 250 L404 250 M356 260 L404 260" stroke-width="0.14"/>
      <path d="M372 192 L388 192 L388 206 L372 206 Z" stroke-width="0.6"/>
      <path d="M375 196 L385 196 L385 202 L375 202 Z" stroke-width="0.4"/>
      <path d="M366 206 L366 268 M394 206 L394 268" stroke-width="0.25"/>
    </g>
    <text x="380" y="100" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">诏下　不许屯田之请</text>
    <text x="380" y="112" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">深陈既往之悔　封以玺书</text>
    <text x="380" y="292" text-anchor="middle" font-size="9" fill="#1B1A17" stroke="none">一诏之止</text>
    <text x="380" y="312" text-anchor="middle" font-size="7.5" fill="#6B655C" stroke="none">不许则天下之议自止</text>
  </g>

  <g>
    <rect x="504" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="518" y="84" font-size="10" fill="#8C2E23" stroke="none">三　农</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.4">
      <path d="M516 272 L712 272" stroke-width="0.16"/>
      <path d="M556 268 L556 222 L600 222 L600 268" stroke-width="0.7"/>
      <path d="M556 222 A22 9 0 0 1 600 222" stroke-width="0.55"/>
      <path d="M562 222 L594 222" stroke-width="0.12"/>
      <path d="M552 222 L578 194 L604 222" stroke-width="0.7"/>
      <path d="M546 222 L610 222" stroke-width="0.25"/>
      <path d="M570 268 L570 248 L586 248 L586 268" stroke-width="0.5"/>
      <path d="M578 248 L578 268" stroke-width="0.25"/>
      <path d="M566 232 L590 232" stroke-width="0.14"/>
      <path d="M623 258 L629 234 L653 234 L659 258 L623 258" stroke-width="0.55"/>
      <path d="M617 234 L665 234" stroke-width="0.45"/>
      <path d="M629 240 L653 240" stroke-width="0.14"/>
      <path d="M634 228 L648 228" stroke-width="0.3"/>
    </g>
    <text x="618" y="100" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">力本农　修马复令</text>
    <text x="618" y="112" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">毋乏武备而已</text>
    <text x="618" y="292" text-anchor="middle" font-size="9" fill="#1B1A17" stroke="none">一廪之本</text>
    <text x="618" y="312" text-anchor="middle" font-size="7.5" fill="#6B655C" stroke="none">仓实则力有余　力余则不困</text>
  </g>
</svg>
</div>
"""

def a():
    return page("一渠之复", "渠·亭·赋", A_HTML, height=600, tip="第二十五回 图一：故渠待复，列亭相望，算赋当止")

def b():
    return page("一牍之请", "奏·诏·农", B_HTML, height=600, tip="第二十五回 图二：奏牍请田，诏书不许，仓廪为本")

FIGS = {"lu025-a-sanwu": a, "lu025-b-sanshi": b}

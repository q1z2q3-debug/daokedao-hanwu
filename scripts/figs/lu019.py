# -*- coding: utf-8 -*-
"""HW019《第十九回 均輸》图"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from figlib_page import page

A_HTML = r"""
<div style="max-width:820px;margin:0 auto">
<svg viewBox="0 30 760 364" preserveAspectRatio="xMidYMid meet" style="width:760px;max-width:100%;height:364px;display:block">
  <g>
    <rect x="28" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="42" y="84" font-size="10" fill="#8C2E23" stroke="none">一　幣</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M44 272 L238 272" stroke-width="0.12"/>
      <path d="M76 268 L76 198 L206 198 L206 268 Z" stroke-width="0.3"/>
      <path d="M84 260 L84 206 L198 206 L198 260 Z" stroke-width="0.12"/>
      <g stroke="#8C2E23" stroke-width="0.09">
        <path d="M90 214 L90 252 M100 214 L100 252 M110 214 L110 252 M120 214 L120 252 M130 214 L130 252 M140 214 L140 252 M150 214 L150 252 M160 214 L160 252 M170 214 L170 252 M180 214 L180 252 M190 214 L190 252"/>
      </g>
      <circle cx="141" cy="232" r="22" stroke-width="0.3"/>
      <circle cx="141" cy="232" r="7" stroke-width="0.22"/>
      <g stroke="#8C2E23" stroke-width="0.1">
        <path d="M118 232 L122 232 M160 232 L164 232"/>
      </g>
      <path d="M76 268 L68 271 M206 268 L214 271" stroke-width="0.06"/>
    </g>
    <text x="141" y="100" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">白鹿皮方尺　缘以藻缋</text>
    <text x="141" y="112" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">直四十万　以皮币荐璧</text>
    <text x="141" y="292" text-anchor="middle" font-size="9" fill="#1B1A17" stroke="none">一币之直</text>
    <text x="141" y="312" text-anchor="middle" font-size="7.5" fill="#6B655C" stroke="none">非币之贵　是令之贵</text>
  </g>

  <g>
    <rect x="266" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="280" y="84" font-size="10" fill="#8C2E23" stroke="none">二　鹽</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M280 272 L484 272" stroke-width="0.12"/>
      <path d="M310 240 L310 272 L454 272 L454 240" stroke-width="0.3"/>
      <path d="M310 240 L454 240" stroke-width="0.16"/>
      <g stroke="#8C2E23" stroke-width="0.5">
        <path d="M340 250 L340 262 L346 268 L352 258 L358 262 L358 250"/>
        <path d="M368 248 L368 260 L374 266 L380 256 L386 260 L386 248"/>
        <path d="M398 250 L398 262 L404 268 L410 258 L416 262 L416 250"/>
      </g>
      <path d="M306 208 L334 240 L426 240 L454 208" stroke-width="0.3"/>
      <path d="M300 208 L460 208" stroke-width="0.28"/>
      <path d="M306 214 L314 214 M446 214 L454 214" stroke-width="0.08"/>
      <path d="M334 240 L426 240" stroke-width="0.2"/>
      <path d="M340 226 Q380 218 420 226" stroke-width="0.08"/>
      <path d="M310 272 L302 275 M454 272 L462 275" stroke-width="0.06"/>
    </g>
    <text x="380" y="100" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">官与牢盆　募民煮盐</text>
    <text x="380" y="112" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">敢私煮者　釱左趾</text>
    <text x="380" y="292" text-anchor="middle" font-size="9" fill="#1B1A17" stroke="none">一盆之牢</text>
    <text x="380" y="312" text-anchor="middle" font-size="7.5" fill="#6B655C" stroke="none">器属官　则盐属官</text>
  </g>

  <g>
    <rect x="504" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="518" y="84" font-size="10" fill="#8C2E23" stroke="none">三　緡</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M518 272 L724 272" stroke-width="0.12"/>
      <path d="M532 216 Q618 262 706 214" stroke-width="0.16"/>
      <circle cx="552" cy="238" r="22" stroke-width="0.28"/>
      <path d="M546 232 L558 232 L558 244 L546 244 Z" stroke-width="0.16"/>
      <circle cx="618" cy="250" r="22" stroke-width="0.28"/>
      <path d="M612 244 L624 244 L624 256 L612 256 Z" stroke-width="0.16"/>
      <circle cx="684" cy="236" r="22" stroke-width="0.28"/>
      <path d="M678 230 L690 230 L690 242 L678 242 Z" stroke-width="0.16"/>
      <g stroke="#8C2E23" stroke-width="0.1">
        <path d="M528 214 L538 210 M698 210 L710 214"/>
      </g>
      <path d="M552 260 L552 268 M618 272 L618 266 M684 258 L684 268" stroke-width="0.05"/>
    </g>
    <text x="618" y="100" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">率缗钱二千而一算</text>
    <text x="618" y="112" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">匿不自占　戍边一岁</text>
    <text x="618" y="292" text-anchor="middle" font-size="9" fill="#1B1A17" stroke="none">一贯之算</text>
    <text x="618" y="312" text-anchor="middle" font-size="7.5" fill="#6B655C" stroke="none">告者得其半　则人自告</text>
  </g>
</svg>
</div>
"""

B_HTML = r"""
<div style="max-width:820px;margin:0 auto">
<svg viewBox="0 30 760 364" preserveAspectRatio="xMidYMid meet" style="width:760px;max-width:100%;height:364px;display:block">
  <g>
    <rect x="28" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="42" y="84" font-size="10" fill="#8C2E23" stroke="none">一　漕</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M44 272 L238 272" stroke-width="0.12"/>
      <path d="M62 236 L224 236 L210 262 L76 262 Z" stroke-width="0.3"/>
      <path d="M62 236 L224 236" stroke-width="0.16"/>
      <path d="M96 236 L96 216 L150 216 L150 236" stroke-width="0.22"/>
      <path d="M90 216 L156 216" stroke-width="0.18"/>
      <path d="M170 236 L170 224 L196 224 L196 236" stroke-width="0.16"/>
      <path d="M166 224 L200 224" stroke-width="0.12"/>
      <path d="M120 216 L120 168" stroke-width="0.18"/>
      <path d="M120 170 L162 186 L120 202" stroke-width="0.16"/>
      <path d="M210 262 L216 274" stroke-width="0.2"/>
      <g stroke="#3E5B6E" stroke-width="0.1">
        <path d="M58 266 Q78 270 96 266 Q116 262 136 266 Q158 270 178 266 Q198 262 218 266"/>
        <path d="M56 272 Q80 276 100 272 Q122 268 144 272 Q166 276 186 272 Q206 268 222 272"/>
      </g>
      <path d="M62 236 L54 239 M224 236 L232 239" stroke-width="0.06"/>
    </g>
    <text x="141" y="100" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">山东漕益岁六百万石</text>
    <text x="141" y="112" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">汉初岁不过数十万石</text>
    <text x="141" y="292" text-anchor="middle" font-size="9" fill="#1B1A17" stroke="none">一漕之倍</text>
    <text x="141" y="312" text-anchor="middle" font-size="7.5" fill="#6B655C" stroke="none">十倍之数　非土益垦</text>
  </g>

  <g>
    <rect x="266" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="280" y="84" font-size="10" fill="#8C2E23" stroke="none">二　倉</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M280 272 L484 272" stroke-width="0.12"/>
      <path d="M330 268 L330 214 Q380 196 430 214 L430 268" stroke-width="0.3"/>
      <path d="M322 214 Q380 190 438 214" stroke-width="0.2"/>
      <path d="M330 214 L430 214" stroke-width="0.12"/>
      <path d="M348 214 L348 268 M380 206 L380 268 M412 214 L412 268" stroke-width="0.05"/>
      <path d="M362 268 L362 240 L398 240 L398 268" stroke-width="0.2"/>
      <path d="M356 240 L404 240" stroke-width="0.12"/>
      <g stroke="#8C2E23" stroke-width="0.12">
        <path d="M370 218 L390 218 L390 230 L370 230 Z"/>
      </g>
      <path d="M330 268 L322 271 M430 268 L438 271" stroke-width="0.06"/>
      <path d="M330 240 L322 238 M430 240 L438 238" stroke-width="0.05"/>
    </g>
    <text x="380" y="100" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">太仓之粟　陈陈相因</text>
    <text x="380" y="112" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">充溢露积　至腐败不可食</text>
    <text x="380" y="292" text-anchor="middle" font-size="9" fill="#1B1A17" stroke="none">一仓之陈</text>
    <text x="380" y="312" text-anchor="middle" font-size="7.5" fill="#6B655C" stroke="none">粟陈则腐　钱朽则不可校</text>
  </g>

  <g>
    <rect x="504" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="518" y="84" font-size="10" fill="#8C2E23" stroke="none">三　市</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M518 272 L724 272" stroke-width="0.12"/>
      <path d="M546 272 L546 214 L700 214 L700 272" stroke-width="0.12"/>
      <path d="M536 214 L710 214 L694 194 L552 194 Z" stroke-width="0.28"/>
      <path d="M552 194 L536 214 M694 194 L710 214" stroke-width="0.16"/>
      <path d="M560 272 L560 240 L686 240 L686 272" stroke-width="0.22"/>
      <path d="M560 240 L686 240" stroke-width="0.14"/>
      <path d="M580 272 L580 246 M620 272 L620 246 M660 272 L660 246" stroke-width="0.06"/>
      <g stroke="#8C2E23" stroke-width="0.12">
        <path d="M596 200 L644 200 L644 210 L596 210 Z"/>
      </g>
      <path d="M546 256 L700 256" stroke-width="0.06"/>
      <path d="M546 272 L538 275 M700 272 L708 275" stroke-width="0.06"/>
    </g>
    <text x="618" y="100" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">令吏坐市列肆　贩物求利</text>
    <text x="618" y="112" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">贵即卖之　贱则买之</text>
    <text x="618" y="292" text-anchor="middle" font-size="9" fill="#1B1A17" stroke="none">一肆之列</text>
    <text x="618" y="312" text-anchor="middle" font-size="7.5" fill="#6B655C" stroke="none">官与商争　则商无所牟</text>
  </g>
</svg>
</div>
"""

def a():
    return page("一币之直", "幣·鹽·緡", A_HTML, height=600, tip="第十九回 图一：皮币为令，牢盆为器，缗钱为算")

def b():
    return page("一漕之倍", "漕·倉·市", B_HTML, height=600, tip="第十九回 图二：漕倍则力尽，仓陈则粟腐，市列则官商争")

FIGS = {"lu019-a-sanwu": a, "lu019-b-sanshi": b}

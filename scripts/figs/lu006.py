# -*- coding: utf-8 -*-
"""HW006《第六回 和親》图"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from figlib_page import page

A_HTML = r"""
<div style="max-width:820px;margin:0 auto">
<svg viewBox="0 30 760 364" preserveAspectRatio="xMidYMid meet" style="width:760px;max-width:100%;height:364px;display:block">
  <g>
    <rect x="28" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="42" y="84" font-size="10" fill="#8C2E23" stroke="none">一　絮帛</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M44 272 L238 272" stroke-width="0.12"/>
      <path d="M74 224 L74 264 L188 264 L188 224 Z" stroke-width="0.3"/>
      <ellipse cx="188" cy="244" rx="12" ry="20" stroke-width="0.3"/>
      <ellipse cx="188" cy="244" rx="6" ry="14" stroke-width="0.12"/>
      <path d="M74 224 Q131 214 188 224" stroke-width="0.24"/>
      <path d="M74 264 Q131 274 188 264" stroke-width="0.1"/>
      <path d="M96 226 L96 262 M118 224 L118 263 M140 226 L140 262 M162 226 L162 262" stroke-width="0.07"/>
      <path d="M74 244 L188 244" stroke-width="0.05"/>
      <path d="M64 226 L74 230 M64 260 L74 256" stroke-width="0.1"/>
      <path d="M100 268 L106 274 M160 268 L154 274" stroke-width="0.05"/>
    </g>
    <text x="141" y="100" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">一匹之帛　卷而束之</text>
    <text x="141" y="112" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">岁出塞下　谓之遗</text>
    <text x="141" y="292" text-anchor="middle" font-size="9" fill="#1B1A17" stroke="none">一匹絮帛</text>
    <text x="141" y="312" text-anchor="middle" font-size="7.5" fill="#6B655C" stroke="none">帛可易马　不易其心</text>
  </g>

  <g>
    <rect x="266" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="280" y="84" font-size="10" fill="#8C2E23" stroke="none">二　田器</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M280 272 L484 272" stroke-width="0.12"/>
      <path d="M372 188 L372 250" stroke-width="0.3"/>
      <path d="M376 188 L376 250" stroke-width="0.16"/>
      <path d="M356 206 L392 206" stroke-width="0.28"/>
      <path d="M388 196 L392 206" stroke-width="0.12"/>
      <path d="M352 246 L392 246" stroke-width="0.26"/>
      <path d="M358 250 L386 250 L382 268 L362 268 Z" stroke-width="0.3"/>
      <path d="M362 268 L382 268" stroke-width="0.14"/>
      <path d="M370 250 L370 266 M360 258 L384 258" stroke-width="0.06"/>
      <path d="M382 250 Q390 254 388 262" stroke-width="0.14"/>
      <path d="M340 262 L346 268 M398 262 L392 268" stroke-width="0.05"/>
    </g>
    <text x="380" y="100" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">一具之耒　柄直而刃平</text>
    <text x="380" y="112" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">屯者不战　战者不屯</text>
    <text x="380" y="292" text-anchor="middle" font-size="9" fill="#1B1A17" stroke="none">一具田器</text>
    <text x="380" y="312" text-anchor="middle" font-size="7.5" fill="#6B655C" stroke="none">塞下之田　岁岁荒</text>
  </g>

  <g>
    <rect x="504" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="518" y="84" font-size="10" fill="#8C2E23" stroke="none">三　漢弩</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M512 272 L724 272" stroke-width="0.12"/>
      <path d="M560 244 L690 244 L690 254 L560 254 Z" stroke-width="0.3"/>
      <path d="M556 244 L550 240 M690 244 L696 240" stroke-width="0.12"/>
      <path d="M604 208 Q588 230 604 252" stroke-width="0.3"/>
      <path d="M604 208 L670 246 M604 252 L670 246" stroke-width="0.12"/>
      <path d="M666 240 L682 240 L682 254 L666 254 Z" stroke-width="0.22"/>
      <path d="M672 236 L672 230" stroke-width="0.14"/>
      <path d="M556 249 L688 249" stroke-width="0.1"/>
      <path d="M556 249 L546 249 M546 245 L546 253" stroke-width="0.12"/>
    </g>
    <text x="618" y="100" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">弩者　臂短而机长</text>
    <text x="618" y="112" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">据壁而发　不当骑冲</text>
    <text x="618" y="292" text-anchor="middle" font-size="9" fill="#1B1A17" stroke="none">一具汉弩</text>
    <text x="618" y="312" text-anchor="middle" font-size="7.5" fill="#6B655C" stroke="none">壁中之守　此为长兵</text>
  </g>
</svg>
<div style="text-align:center;font-size:11.5px;color:#6B655C;margin-top:2px;letter-spacing:.5px">
第六回　义理三物：一匹絮帛、一具田器、一具汉弩
</div>
</div>
"""

B_HTML = r"""
<div style="max-width:820px;margin:0 auto">
<svg viewBox="0 30 760 364" preserveAspectRatio="xMidYMid meet" style="width:760px;max-width:100%;height:364px;display:block">
  <g>
    <rect x="28" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="42" y="84" font-size="10" fill="#8C2E23" stroke="none">一　壁</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M44 272 L238 272" stroke-width="0.12"/>
      <path d="M70 226 L212 226 L206 266 L76 266 Z" stroke-width="0.32"/>
      <path d="M74 236 L208 236 M76 246 L207 246 M77 256 L206 256" stroke-width="0.07"/>
      <path d="M70 226 L70 216 L212 216 L212 226" stroke-width="0.12"/>
      <path d="M126 266 L126 244 L156 244 L156 266" stroke-width="0.24"/>
      <path d="M130 266 L130 248 M152 266 L152 248" stroke-width="0.05"/>
      <path d="M70 226 L64 222 M212 226 L218 222" stroke-width="0.08"/>
      <path d="M92 216 L88 208 M104 216 L100 208 M116 216 L112 208 M176 216 L172 208 M188 216 L184 208 M200 216 L196 208" stroke-width="0.05"/>
    </g>
    <text x="141" y="100" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">土垒一夕可成　无垛</text>
    <text x="141" y="112" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">壁不战　而千余人死其外</text>
    <text x="141" y="292" text-anchor="middle" font-size="9" fill="#1B1A17" stroke="none">一壁渔阳</text>
    <text x="141" y="312" text-anchor="middle" font-size="7.5" fill="#6B655C" stroke="none">垒可守　而不可立功</text>
  </g>

  <g>
    <rect x="266" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="280" y="84" font-size="10" fill="#8C2E23" stroke="none">二　讓書</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M280 272 L484 272" stroke-width="0.12"/>
      <path d="M330 176 L374 176 L374 258 L330 258 Z" stroke-width="0.26"/>
      <path d="M382 174 L426 174 L426 258 L382 258 Z" stroke-width="0.26"/>
      <path d="M336 190 L368 190 M336 204 L366 204 M336 218 L368 218 M388 190 L420 190 M388 204 L418 204 M388 218 L420 218" stroke-width="0.1"/>
      <path d="M374 200 L382 200 M374 214 L382 214" stroke-width="0.16"/>
      <path d="M374 207 L382 207" stroke-width="0.06"/>
      <g stroke="#8C2E23" stroke-width="0.13">
        <path d="M376 203 L380 203 L380 211 L376 211 Z"/>
      </g>
      <path d="M330 176 L326 170 M426 174 L430 168" stroke-width="0.07"/>
      <path d="M330 258 L326 262 M426 258 L430 262" stroke-width="0.07"/>
    </g>
    <text x="380" y="100" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">兩牘　一為詔一為讓</text>
    <text x="380" y="112" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">讓在辭　誅在後</text>
    <text x="380" y="292" text-anchor="middle" font-size="9" fill="#1B1A17" stroke="none">一纸让书</text>
    <text x="380" y="312" text-anchor="middle" font-size="7.5" fill="#6B655C" stroke="none">辞先至　法则后至</text>
  </g>

  <g>
    <rect x="504" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="518" y="84" font-size="10" fill="#8C2E23" stroke="none">三　丘</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M512 272 L724 272" stroke-width="0.12"/>
      <path d="M556 272 Q586 236 618 232 Q650 236 680 272" stroke-width="0.32"/>
      <path d="M572 266 Q596 244 618 242 Q640 244 664 266" stroke-width="0.16"/>
      <path d="M556 272 L548 276 M680 272 L688 276" stroke-width="0.1"/>
      <path d="M596 246 Q600 238 606 236 M636 244 Q640 238 646 238" stroke-width="0.05"/>
      <g stroke-width="0.1">
        <path d="M692 272 Q690 256 696 244"/>
        <path d="M700 272 Q702 254 708 246"/>
        <path d="M684 272 Q678 258 680 248"/>
      </g>
      <path d="M694 268 L690 274 M704 268 L708 272" stroke-width="0.05"/>
      <path d="M618 232 L618 224" stroke-width="0.08"/>
    </g>
    <text x="618" y="100" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">一丘　無碑　無石</text>
    <text x="618" y="112" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">无谥者　史不言其谥</text>
    <text x="618" y="292" text-anchor="middle" font-size="9" fill="#1B1A17" stroke="none">一丘无谥</text>
    <text x="618" y="312" text-anchor="middle" font-size="7.5" fill="#6B655C" stroke="none">守边者死　不列侯表</text>
  </g>
</svg>
<div style="text-align:center;font-size:11.5px;color:#6B655C;margin-top:2px;letter-spacing:.5px">
第六回　义理三事：一壁渔阳、一纸让书、一丘无谥
</div>
</div>
"""


def a():
    return page("帛犁弩", "卷一 建元　第六回　絮帛　田器　漢弩", A_HTML, height=600, tip="三格：絮帛·田器·汉弩")


def b():
    return page("壁書丘", "卷一 建元　第六回　壁　讓書　丘", B_HTML, height=600, tip="三格：壁·让书·丘")


FIGS = {"lu006-a-sanwu": a, "lu006-b-sanshi": b}

# -*- coding: utf-8 -*-
"""HW017《第十七回 瓠子》图"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from figlib_page import page

A_HTML = r"""
<div style="max-width:820px;margin:0 auto">
<svg viewBox="0 30 760 364" preserveAspectRatio="xMidYMid meet" style="width:760px;max-width:100%;height:364px;display:block">
  <g>
    <rect x="28" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="42" y="84" font-size="10" fill="#8C2E23" stroke="none">一　隄</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M44 272 L238 272" stroke-width="0.12"/>
      <path d="M66 272 L104 204 L194 204 L232 272 Z" stroke-width="0.32"/>
      <path d="M104 204 L194 204" stroke-width="0.16"/>
      <path d="M88 236 L214 236" stroke-width="0.08"/>
      <path d="M96 220 L206 220" stroke-width="0.06"/>
      <g stroke-width="0.09">
        <path d="M112 200 L112 194 M124 200 L124 194 M136 200 L136 194 M148 200 L148 194 M160 200 L160 194 M172 200 L172 194 M184 200 L184 194"/>
      </g>
      <path d="M66 272 L58 275 M232 272 L240 275" stroke-width="0.06"/>
      <path d="M66 272 L66 268 M86 272 L86 268 M106 272 L106 268 M126 272 L126 268 M146 272 L146 268 M166 272 L166 268 M186 272 L186 268 M206 272 L206 268 M226 272 L226 268" stroke-width="0.05"/>
    </g>
    <text x="141" y="100" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">隄者束水　水在其下</text>
    <text x="141" y="112" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">高不相当　则决</text>
    <text x="141" y="292" text-anchor="middle" font-size="9" fill="#1B1A17" stroke="none">一隄之束</text>
    <text x="141" y="312" text-anchor="middle" font-size="7.5" fill="#6B655C" stroke="none">隄不以拒水　以缓水</text>
  </g>

  <g>
    <rect x="266" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="280" y="84" font-size="10" fill="#8C2E23" stroke="none">二　楗</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M280 272 L484 272" stroke-width="0.12"/>
      <path d="M300 268 L300 198 L364 198 L364 268 Z" stroke-width="0.28"/>
      <path d="M300 198 L300 190 L364 190 L364 198" stroke-width="0.16"/>
      <g stroke-width="0.08">
        <circle cx="308" cy="194" r="4"/><circle cx="320" cy="192" r="4"/>
        <circle cx="332" cy="193" r="4"/><circle cx="344" cy="192" r="4"/>
        <circle cx="356" cy="194" r="4"/>
      </g>
      <path d="M300 216 L364 214" stroke-width="0.2"/>
      <path d="M300 244 L364 242" stroke-width="0.2"/>
      <path d="M302 216 L302 214 M322 215 L322 213 M342 215 L342 213 M362 214 L362 212" stroke-width="0.06"/>
      <path d="M300 198 L300 268 M364 198 L364 268" stroke-width="0.06"/>
      <path d="M382 268 L382 238 L436 238 L436 268 Z" stroke-width="0.26"/>
      <path d="M382 238 L388 232 L442 232 L436 238" stroke-width="0.16"/>
      <path d="M436 238 L442 232 L442 262 L436 268" stroke-width="0.1"/>
      <path d="M398 250 L420 250" stroke-width="0.07"/>
      <path d="M400 258 L418 258" stroke-width="0.05"/>
      <path d="M304 268 L296 271 M358 268 L366 271 M382 268 L374 271 M436 268 L444 271" stroke-width="0.06"/>
    </g>
    <text x="380" y="100" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">淇园之竹　束以为楗</text>
    <text x="380" y="112" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">楗入水则重　重则不移</text>
    <text x="380" y="292" text-anchor="middle" font-size="9" fill="#1B1A17" stroke="none">一楗之重</text>
    <text x="380" y="312" text-anchor="middle" font-size="7.5" fill="#6B655C" stroke="none">伐尽一园之竹　止一岁之事</text>
  </g>

  <g>
    <rect x="504" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="518" y="84" font-size="10" fill="#8C2E23" stroke="none">三　宫</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M518 272 L724 272" stroke-width="0.12"/>
      <path d="M544 272 L544 252 L698 252 L698 272" stroke-width="0.28"/>
      <path d="M552 252 L552 236 L690 236 L690 252" stroke-width="0.24"/>
      <path d="M560 236 L560 208 L682 208 L682 236 Z" stroke-width="0.28"/>
      <path d="M598 172 L642 172" stroke-width="0.2"/>
      <path d="M598 172 L544 210 M642 172 L696 210" stroke-width="0.2"/>
      <path d="M544 210 L536 214 M696 210 L704 214" stroke-width="0.08"/>
      <path d="M556 208 L684 208" stroke-width="0.14"/>
      <path d="M612 236 L612 218 L630 218 L630 236 Z" stroke-width="0.16"/>
      <path d="M596 236 L596 222 M646 236 L646 222" stroke-width="0.06"/>
      <g stroke="#8C2E23" stroke-width="0.12">
        <path d="M604 212 L638 212 L638 222 L604 222 Z"/>
      </g>
      <path d="M560 236 L682 236" stroke-width="0.08"/>
      <path d="M544 272 L536 275 M698 272 L706 275" stroke-width="0.06"/>
    </g>
    <text x="618" y="100" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">筑宫其上　名曰宣房</text>
    <text x="618" y="112" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">宫者记处　非以居人</text>
    <text x="618" y="292" text-anchor="middle" font-size="9" fill="#1B1A17" stroke="none">一宫之印</text>
    <text x="618" y="312" text-anchor="middle" font-size="7.5" fill="#6B655C" stroke="none">宫在隄上　示後人以曾塞</text>
  </g>
</svg>
</div>
"""

B_HTML = r"""
<div style="max-width:820px;margin:0 auto">
<svg viewBox="0 30 760 364" preserveAspectRatio="xMidYMid meet" style="width:760px;max-width:100%;height:364px;display:block">
  <g>
    <rect x="28" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="42" y="84" font-size="10" fill="#8C2E23" stroke="none">一　決</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M44 272 L238 272" stroke-width="0.12"/>
      <path d="M52 272 L52 250 L94 226 L118 226 L118 272" stroke-width="0.28"/>
      <path d="M164 272 L164 226 L188 226 L230 250 L230 272" stroke-width="0.28"/>
      <g stroke-width="0.06">
        <path d="M66 258 L66 272 M82 248 L82 272 M200 248 L200 272 M216 258 L216 272"/>
      </g>
      <g stroke="#3E5B6E" stroke-width="0.13">
        <path d="M122 236 Q130 231 140 236 Q150 241 160 236"/>
        <path d="M104 250 Q126 242 142 250 Q160 258 178 250"/>
        <path d="M86 264 Q120 252 144 264 Q170 276 196 264"/>
      </g>
      <path d="M58 272 L50 275 M224 272 L232 275" stroke-width="0.06"/>
    </g>
    <text x="141" y="100" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">河决于瓠子　东南注钜野</text>
    <text x="141" y="112" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">一决而三郡易其行</text>
    <text x="141" y="292" text-anchor="middle" font-size="9" fill="#1B1A17" stroke="none">一决之口</text>
    <text x="141" y="312" text-anchor="middle" font-size="7.5" fill="#6B655C" stroke="none">上流决一寸　下流没一里</text>
  </g>

  <g>
    <rect x="266" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="280" y="84" font-size="10" fill="#8C2E23" stroke="none">二　璧</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M280 272 L484 272" stroke-width="0.12"/>
      <circle cx="380" cy="186" r="46" stroke-width="0.3"/>
      <circle cx="380" cy="186" r="13" stroke-width="0.22"/>
      <path d="M380 140 L380 126" stroke-width="0.12"/>
      <path d="M366 128 L394 128" stroke-width="0.1"/>
      <g stroke="#8C2E23" stroke-width="0.1">
        <path d="M346 178 L360 178 M400 178 L414 178 M380 158 L380 172"/>
      </g>
      <g stroke="#3E5B6E" stroke-width="0.14">
        <path d="M300 232 Q318 224 336 232 Q354 240 372 232 Q390 224 408 232 Q426 240 444 232"/>
        <path d="M300 250 Q318 242 336 250 Q354 258 372 250 Q390 242 408 250 Q426 258 444 250"/>
        <path d="M300 266 Q318 258 336 266 Q354 274 372 266 Q390 258 408 266 Q426 274 444 266"/>
      </g>
      <path d="M352 200 L352 224 M380 190 L380 224 M408 200 L408 224" stroke-width="0.06"/>
      <path d="M300 272 L292 275 M444 272 L452 275" stroke-width="0.06"/>
    </g>
    <text x="380" y="100" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">沉白马玉璧于河</text>
    <text x="380" y="112" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">以信与水　水不闻</text>
    <text x="380" y="292" text-anchor="middle" font-size="9" fill="#1B1A17" stroke="none">一璧之沉</text>
    <text x="380" y="312" text-anchor="middle" font-size="7.5" fill="#6B655C" stroke="none">沉者不复取　史不书其应</text>
  </g>

  <g>
    <rect x="504" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="518" y="84" font-size="10" fill="#8C2E23" stroke="none">三　歌</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M518 272 L724 272" stroke-width="0.12"/>
      <g stroke-width="0.2">
        <path d="M574 268 L574 176 L588 176 L588 268 Z"/>
        <path d="M594 268 L594 174 L608 174 L608 268 Z"/>
        <path d="M614 268 L614 176 L628 176 L628 268 Z"/>
        <path d="M634 268 L634 174 L648 174 L648 268 Z"/>
        <path d="M654 268 L654 176 L668 176 L668 268 Z"/>
      </g>
      <path d="M570 200 L672 198" stroke-width="0.2"/>
      <path d="M570 238 L672 236" stroke-width="0.2"/>
      <g stroke="#8C2E23" stroke-width="0.09">
        <path d="M579 210 L583 210 M599 208 L603 208 M619 210 L623 210 M639 208 L643 208 M659 210 L663 210"/>
        <path d="M579 220 L583 220 M599 218 L603 218 M619 220 L623 220 M639 218 L643 218 M659 220 L663 220"/>
        <path d="M579 252 L583 252 M599 250 L603 250 M619 252 L623 252 M639 250 L643 250 M659 252 L663 252"/>
      </g>
      <path d="M574 268 L566 271 M668 268 L676 271" stroke-width="0.06"/>
      <path d="M562 194 L570 190 M670 190 L678 194" stroke-width="0.08"/>
    </g>
    <text x="618" y="100" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">乃作歌曰　瓠子决兮</text>
    <text x="618" y="112" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">歌者非咏水　告天下以难</text>
    <text x="618" y="292" text-anchor="middle" font-size="9" fill="#1B1A17" stroke="none">一歌之传</text>
    <text x="618" y="312" text-anchor="middle" font-size="7.5" fill="#6B655C" stroke="none">歌行而天下知水之为事</text>
  </g>
</svg>
</div>
"""

def a():
    return page("一隄之束", "隄·楗·宫", A_HTML, height=600, tip="第十七回 图一：隄者束水，楗者拒水，宫者记塞")

def b():
    return page("一决之口", "決·璧·歌", B_HTML, height=600, tip="第十七回 图二：决者人之决，歌者人之歌")

FIGS = {"lu017-a-sanwu": a, "lu017-b-sanshi": b}

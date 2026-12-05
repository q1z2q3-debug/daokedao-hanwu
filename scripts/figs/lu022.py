# -*- coding: utf-8 -*-
"""HW022《第二十二回 巫蛊》图"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from figlib_page import page

HEAD = '<div style="max-width:820px;margin:0 auto">\n<svg viewBox="0 30 760 364" preserveAspectRatio="xMidYMid meet" style="width:760px;max-width:100%;height:auto;display:block">\n'

A_HTML = HEAD + r"""
  <g>
    <rect x="28" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="42" y="84" font-size="10" fill="#8C2E23" stroke="none">一　简</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.4">
      <path d="M44 272 L238 272" stroke-width="0.16"/>
      <path d="M84 254 L176 254 L176 226 L84 226 Z" stroke-width="0.7"/>
      <ellipse cx="176" cy="240" rx="8" ry="14" stroke-width="0.5"/>
      <g stroke-width="0.14">
        <path d="M104 226 L104 254 M124 226 L124 254 M144 226 L144 254"/>
        <path d="M84 240 L176 240"/>
      </g>
      <path d="M110 226 L110 254 M148 226 L148 254" stroke-width="0.34"/>
      <path d="M110 226 C116 216 142 216 148 226" stroke-width="0.24"/>
      <rect x="118" y="210" width="12" height="16" fill="#8C2E23" opacity="0.82" stroke="none"/>
      <path d="M184 232 L216 226 M184 236 L216 230" stroke-width="0.3"/>
      <path d="M184 246 L212 250 M184 250 L212 254" stroke-width="0.3"/>
    </g>
    <text x="141" y="100" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">使者相望于道</text>
    <text x="141" y="112" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">各言其所闻</text>
    <text x="141" y="292" text-anchor="middle" font-size="9" fill="#1B1A17" stroke="none">一言之众</text>
    <text x="141" y="312" text-anchor="middle" font-size="7.5" fill="#6B655C" stroke="none">闻者不同　则上愈疑</text>
  </g>

  <g>
    <rect x="266" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="280" y="84" font-size="10" fill="#8C2E23" stroke="none">二　锸</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.4">
      <path d="M280 272 L484 272" stroke-width="0.16"/>
      <path d="M330 268 L430 268 L430 254 L330 254 Z" fill="#3B3630" opacity="0.22" stroke="none"/>
      <path d="M330 268 L330 254 L430 254 L430 268" stroke-width="0.5"/>
      <path d="M336 260 L358 260 M366 258 L392 258 M400 261 L422 261" stroke-width="0.18"/>
      <path d="M354 186 L348 232 M366 186 L360 232" stroke-width="0.6"/>
      <path d="M354 186 L366 186" stroke-width="0.6"/>
      <path d="M338 236 L386 236 L386 248 L338 248 Z" stroke-width="0.6"/>
      <path d="M348 236 L372 236 L372 242 L348 242 Z" fill="#3B3630" opacity="0.45" stroke-width="0.3"/>
      <path d="M340 248 L384 248 L382 272 L342 272 Z" stroke-width="0.8"/>
      <path d="M342 272 L382 272" stroke-width="0.8"/>
      <path d="M352 248 L352 272 M360 248 L360 272 M368 248 L368 272" stroke-width="0.1"/>
      <path d="M366 188 L366 182" stroke-width="0.2"/>
      <g stroke-width="0.3">
        <path d="M436 272 C446 258 456 268 468 256"/>
        <path d="M440 272 C452 264 462 270 474 260"/>
      </g>
    </g>
    <text x="380" y="100" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">掘地纵横　求木人</text>
    <text x="380" y="112" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">坏御座　掘地无所得</text>
    <text x="380" y="292" text-anchor="middle" font-size="9" fill="#1B1A17" stroke="none">一锸之入</text>
    <text x="380" y="312" text-anchor="middle" font-size="7.5" fill="#6B655C" stroke="none">不择地者　不择人</text>
  </g>

  <g>
    <rect x="504" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="518" y="84" font-size="10" fill="#8C2E23" stroke="none">三　案</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.4">
      <path d="M520 272 L732 272" stroke-width="0.16"/>
      <path d="M540 266 L660 266 L660 250 L540 250 Z" stroke-width="0.6"/>
      <path d="M546 256 L654 256 L654 240 L546 240 Z" stroke-width="0.55"/>
      <path d="M552 246 L648 246 L648 230 L552 230 Z" stroke-width="0.5"/>
      <path d="M556 236 L644 236" stroke-width="0.1"/>
      <g stroke-width="0.14">
        <path d="M560 240 L560 244 M572 240 L572 244 M584 240 L584 244 M596 240 L596 244 M608 240 L608 244 M620 240 L620 244 M632 240 L632 244"/>
      </g>
      <path d="M596 266 L596 232 M606 266 L606 232" stroke-width="0.3"/>
      <rect x="620" y="256" width="18" height="14" fill="#8C2E23" opacity="0.8" stroke="none"/>
      <path d="M666 272 L666 250 M674 272 L674 250" stroke-width="0.12"/>
    </g>
    <text x="618" y="100" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">不胜痛　辄诬服</text>
    <text x="618" y="112" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">坐巫蛊死者数万人</text>
    <text x="618" y="292" text-anchor="middle" font-size="9" fill="#1B1A17" stroke="none">一案之成</text>
    <text x="618" y="312" text-anchor="middle" font-size="7.5" fill="#6B655C" stroke="none">取其口　不取其心</text>
  </g>
</svg>
</div>
"""

B_HTML = HEAD + r"""
  <g>
    <rect x="28" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="42" y="84" font-size="10" fill="#8C2E23" stroke="none">一　桐</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.4">
      <path d="M44 272 L238 272" stroke-width="0.16"/>
      <path d="M92 264 L196 264 L196 224 L92 224 Z" stroke-width="0.7"/>
      <ellipse cx="92" cy="244" rx="8" ry="20" stroke-width="0.55"/>
      <g stroke-width="0.16">
        <ellipse cx="92" cy="244" rx="4.5" ry="12"/>
        <ellipse cx="92" cy="244" rx="2" ry="5.5"/>
      </g>
      <path d="M196 226 L202 232 L198 240 L204 248 L198 256 L196 262" stroke-width="0.3"/>
      <path d="M120 228 L120 262 M152 228 L152 262" stroke-width="0.12"/>
      <g stroke="#1B1A17" stroke-width="0.24">
        <path d="M112 236 L130 234 M112 243 L132 244 M114 250 L128 250"/>
        <path d="M160 234 L176 235 M160 241 L178 240 M160 248 L176 249"/>
      </g>
      <path d="M126 262 C140 266 154 260 170 264" stroke-width="0.7"/>
      <rect x="180" y="230" width="10" height="14" fill="#8C2E23" opacity="0.8" stroke="none"/>
    </g>
    <text x="141" y="100" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">掘得桐木人六枚</text>
    <text x="141" y="112" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">木上之书　可以为其手</text>
    <text x="141" y="292" text-anchor="middle" font-size="9" fill="#1B1A17" stroke="none">一木之六</text>
    <text x="141" y="312" text-anchor="middle" font-size="7.5" fill="#6B655C" stroke="none">不言者最可用</text>
  </g>

  <g>
    <rect x="266" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="280" y="84" font-size="10" fill="#8C2E23" stroke="none">二　门</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.4">
      <path d="M280 272 L484 272" stroke-width="0.16"/>
      <path d="M322 272 L322 204 L438 204 L438 272" stroke-width="0.7"/>
      <path d="M334 204 L426 204 L426 196 L334 196 Z" stroke-width="0.45"/>
      <path d="M326 272 L326 210 L378 210 L378 272" stroke-width="0.55"/>
      <path d="M382 272 L382 210 L434 210 L434 272" stroke-width="0.55"/>
      <g stroke-width="0.12">
        <path d="M338 216 L370 216 M338 226 L370 226 M338 236 L370 236 M338 246 L370 246 M338 256 L370 256"/>
        <path d="M390 216 L422 216 M390 226 L422 226 M390 236 L422 236 M390 246 L422 246 M390 256 L422 256"/>
      </g>
      <circle cx="368" cy="240" r="4" stroke-width="0.3"/>
      <circle cx="392" cy="240" r="4" stroke-width="0.3"/>
      <path d="M330 246 L430 246 L430 254 L330 254 Z" stroke-width="0.5" fill="#3B3630" opacity="0.3"/>
      <rect x="372" y="242" width="16" height="16" stroke-width="0.4"/>
      <path d="M326 272 L318 271 M434 272 L442 271" stroke-width="0.14"/>
    </g>
    <text x="380" y="100" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">太子南奔覆盎门</text>
    <text x="380" y="112" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">门开　而疑不可复闭</text>
    <text x="380" y="292" text-anchor="middle" font-size="9" fill="#1B1A17" stroke="none">一门之开</text>
    <text x="380" y="312" text-anchor="middle" font-size="7.5" fill="#6B655C" stroke="none">不忍于门　而成万世之案</text>
  </g>

  <g>
    <rect x="504" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="518" y="84" font-size="10" fill="#8C2E23" stroke="none">三　台</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.4">
      <path d="M520 272 L732 272" stroke-width="0.16"/>
      <path d="M552 272 L684 272 L672 250 L564 250 Z" stroke-width="0.7"/>
      <path d="M564 250 L672 250 L662 228 L574 228 Z" stroke-width="0.65"/>
      <path d="M574 228 L662 228 L654 208 L582 208 Z" stroke-width="0.6"/>
      <path d="M552 262 L684 262" stroke-width="0.1"/>
      <path d="M564 240 L672 240" stroke-width="0.1"/>
      <path d="M582 208 L582 196 M654 208 L654 196" stroke-width="0.45"/>
      <path d="M578 196 L658 196" stroke-width="0.5"/>
      <g stroke-width="0.18">
        <path d="M600 196 L600 208 M618 196 L618 208 M636 196 L636 208"/>
      </g>
      <path d="M632 272 L660 250 L648 250 L624 272" stroke-width="0.3"/>
      <path d="M540 272 L552 272" stroke-width="0.1"/>
    </g>
    <text x="618" y="100" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">作思子宫</text>
    <text x="618" y="112" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">为归来望思之台于湖</text>
    <text x="618" y="292" text-anchor="middle" font-size="9" fill="#1B1A17" stroke="none">一台之望</text>
    <text x="618" y="312" text-anchor="middle" font-size="7.5" fill="#6B655C" stroke="none">台可待　而归不可待</text>
  </g>
</svg>
</div>
"""

def a():
    return page("一言之众", "简·锸·案", A_HTML, height=600, tip="第二十二回 图一：道上之简成疑，一锸入地，案卷成狱")

def b():
    return page("一木之六", "桐·门·台", B_HTML, height=600, tip="第二十二回 图二：桐木六枚，一门之开，湖上望思")

FIGS = {"lu022-a-sanwu": a, "lu022-b-sanshi": b}

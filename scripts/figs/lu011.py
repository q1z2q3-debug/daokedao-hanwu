# -*- coding: utf-8 -*-
"""HW011《第十一回 张骞》图"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from figlib_page import page

A_HTML = r"""
<div style="max-width:820px;margin:0 auto">
<svg viewBox="0 30 760 364" preserveAspectRatio="xMidYMid meet" style="width:760px;max-width:100%;height:364px;display:block">
  <g>
    <rect x="28" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="42" y="84" font-size="10" fill="#8C2E23" stroke="none">一　汉节</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M44 272 L238 272" stroke-width="0.12"/>
      <path d="M141 266 L141 190" stroke-width="0.32"/>
      <path d="M138 190 L138 266" stroke-width="0.06"/>
      <path d="M132 212 L150 212 M132 234 L150 234 M132 254 L150 254" stroke-width="0.1"/>
      <path d="M132 216 L132 230 M150 216 L150 230 M132 238 L150 238" stroke-width="0.04"/>
      <circle cx="141" cy="187" r="3.6" stroke-width="0.22"/>
      <path d="M135 184 L147 184 L147 179 L135 179 Z" stroke-width="0.18"/>
      <path d="M137 190 Q126 202 128 216 Q130 226 138 232" stroke-width="0.24"/>
      <path d="M145 190 Q156 202 154 216 Q152 226 144 232" stroke-width="0.24"/>
      <path d="M133 196 L131 214 M137 196 L136 224 M145 196 L146 224 M149 196 L151 214 M141 194 L141 228" stroke-width="0.06"/>
      <path d="M136 228 Q141 236 146 228" stroke-width="0.1"/>
      <path d="M141 187 L133 196 M141 187 L149 196" stroke-width="0.14"/>
      <path d="M133 196 L126 202 M149 196 L156 202" stroke-width="0.06"/>
      <path d="M141 262 L133 266 M141 262 L149 266" stroke-width="0.06"/>
    </g>
    <text x="141" y="100" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">竹柄　旄其上　缨其下</text>
    <text x="141" y="112" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">持之十三年　毛尽而柄在</text>
    <text x="141" y="292" text-anchor="middle" font-size="9" fill="#1B1A17" stroke="none">一柄汉节</text>
    <text x="141" y="312" text-anchor="middle" font-size="7.5" fill="#6B655C" stroke="none">竹一柄　而重于千乘</text>
  </g>

  <g>
    <rect x="266" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="280" y="84" font-size="10" fill="#8C2E23" stroke="none">二　道里</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M280 272 L484 272" stroke-width="0.12"/>
      <path d="M332 178 L428 178 L428 250 L332 250 Z" stroke-width="0.28"/>
      <path d="M324 174 L332 174 L332 254 L324 254 Z" stroke-width="0.24"/>
      <path d="M428 174 L436 174 L436 254 L428 254 Z" stroke-width="0.24"/>
      <path d="M320 174 L324 170 M320 254 L324 258 M436 170 L440 174 M436 258 L440 254" stroke-width="0.08"/>
      <path d="M338 214 L352 196 L366 216 L380 198 L394 218" stroke-width="0.14"/>
      <path d="M338 220 L352 202 L366 222 L380 204 L394 224" stroke-width="0.05"/>
      <path d="M402 236 Q414 228 424 238" stroke-width="0.14"/>
      <path d="M402 242 Q414 234 424 244" stroke-width="0.05"/>
      <circle cx="344" cy="232" r="2" stroke-width="0.12"/>
      <circle cx="366" cy="236" r="2" stroke-width="0.12"/>
      <circle cx="390" cy="240" r="2" stroke-width="0.12"/>
      <g stroke="#8C2E23" stroke-width="0.16">
        <path d="M342 238 L358 228 L372 232 L388 220 L404 210"/>
        <path d="M404 210 L397 208 M404 210 L402 217"/>
      </g>
      <path d="M352 226 L352 232 M370 226 L370 232 M388 214 L388 220" stroke-width="0.06"/>
    </g>
    <text x="380" y="100" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">帛上之里数　某至某几里</text>
    <text x="380" y="112" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">两轴卷之　可以携行</text>
    <text x="380" y="292" text-anchor="middle" font-size="9" fill="#1B1A17" stroke="none">一卷道里</text>
    <text x="380" y="312" text-anchor="middle" font-size="7.5" fill="#6B655C" stroke="none">图者其形　道者其神</text>
  </g>

  <g>
    <rect x="504" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="518" y="84" font-size="10" fill="#8C2E23" stroke="none">三　博望</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M512 272 L724 272" stroke-width="0.12"/>
      <path d="M584 220 L640 220 L640 258 L584 258 Z" stroke-width="0.3"/>
      <path d="M584 220 L640 220 L650 210 L594 210 Z" stroke-width="0.26"/>
      <path d="M640 220 L650 210 L650 248 L640 258" stroke-width="0.16"/>
      <path d="M594 210 L606 200 L628 200 L634 210" stroke-width="0.24"/>
      <path d="M600 206 L630 206" stroke-width="0.06"/>
      <path d="M588 226 L636 226" stroke-width="0.06"/>
      <path d="M584 258 L576 262 M640 258 L648 262" stroke-width="0.08"/>
      <path d="M664 222 L704 222 L704 258 L664 258 Z" stroke-width="0.2" stroke="#8C2E23"/>
      <path d="M684 222 L684 258 M664 241 L704 241" stroke-width="0.08" stroke="#8C2E23"/>
      <g stroke="#8C2E23" stroke-width="0.05">
        <path d="M668 226 L680 226 M688 226 L700 226 M668 245 L680 245 M688 245 L700 245"/>
      </g>
    </g>
    <text x="618" y="100" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">覆斗之钮　田字之文</text>
    <text x="618" y="112" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">侯死而名可以为质</text>
    <text x="618" y="292" text-anchor="middle" font-size="9" fill="#1B1A17" stroke="none">一印博望</text>
    <text x="618" y="312" text-anchor="middle" font-size="7.5" fill="#6B655C" stroke="none">名可假　则名必败</text>
  </g>
</svg>
<div style="text-align:center;font-size:11.5px;color:#6B655C;margin-top:2px;letter-spacing:.5px">
第十一回　义理三物：一柄汉节、一卷道里、一印博望
</div>
</div>
"""

B_HTML = r"""
<div style="max-width:820px;margin:0 auto">
<svg viewBox="0 30 760 364" preserveAspectRatio="xMidYMid meet" style="width:760px;max-width:100%;height:364px;display:block">
  <g>
    <rect x="28" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="42" y="84" font-size="10" fill="#8C2E23" stroke="none">一　出塞</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M44 272 L238 272" stroke-width="0.12"/>
      <path d="M56 238 L226 238 L226 272 L56 272 Z" stroke-width="0.32"/>
      <path d="M58 230 L66 230 L66 238 M72 230 L80 230 L80 238 M86 230 L94 230 L94 238 M108 230 L116 230 L116 238 M122 230 L130 230 L130 238 M136 230 L144 230 L144 238 M150 230 L158 230 L158 238 M164 230 L172 230 L172 238 M178 230 L186 230 L186 238 M192 230 L200 230 L200 238 M206 230 L214 230 L214 238 M218 230 L226 230 L226 238" stroke-width="0.16"/>
      <path d="M118 240 L162 240 L162 272 L118 272 Z" stroke-width="0.26"/>
      <path d="M116 236 L164 236 L164 242 L116 242 Z" stroke-width="0.2"/>
      <path d="M118 240 L118 272 M162 240 L162 272" stroke-width="0.12"/>
      <path d="M92 238 L96 206 L114 206 L118 238" stroke-width="0.28"/>
      <path d="M94 222 L116 222" stroke-width="0.05"/>
      <path d="M90 206 L120 206 L120 198 L90 198 Z" stroke-width="0.24"/>
      <path d="M94 198 L94 190 L116 190 L116 198" stroke-width="0.18"/>
      <path d="M96 194 L114 194" stroke-width="0.06"/>
      <path d="M56 272 L48 275 M226 272 L234 275" stroke-width="0.06"/>
    </g>
    <text x="141" y="100" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">塞墙有垛　燧上积薪</text>
    <text x="141" y="112" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">出此一步　即无汉法</text>
    <text x="141" y="292" text-anchor="middle" font-size="9" fill="#1B1A17" stroke="none">一出汉塞</text>
    <text x="141" y="312" text-anchor="middle" font-size="7.5" fill="#6B655C" stroke="none">百人出　二人还</text>
  </g>

  <g>
    <rect x="266" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="280" y="84" font-size="10" fill="#8C2E23" stroke="none">二　穹庐</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M280 272 L484 272" stroke-width="0.12"/>
      <path d="M336 264 Q334 234 358 224 Q380 214 402 224 Q426 234 424 264" stroke-width="0.3"/>
      <path d="M336 264 Q380 270 424 264" stroke-width="0.24"/>
      <path d="M342 262 Q341 238 360 228 Q380 219 400 228 Q419 238 418 262" stroke-width="0.05"/>
      <circle cx="380" cy="216" r="4.2" stroke-width="0.18"/>
      <path d="M368 242 L392 242 L392 266 L368 266 Z" stroke-width="0.24"/>
      <path d="M368 242 L374 250 L392 250" stroke-width="0.1"/>
      <path d="M380 242 L380 266" stroke-width="0.05"/>
      <path d="M392 246 L400 262" stroke-width="0.08"/>
      <path d="M350 228 L338 266 M410 228 L422 266" stroke-width="0.12"/>
      <path d="M338 266 L332 269 M422 266 L428 269" stroke-width="0.08"/>
      <path d="M366 254 L394 254" stroke-width="0.04"/>
    </g>
    <text x="380" y="100" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">圆壁而穹顶　门向东</text>
    <text x="380" y="112" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">居此十余岁　节在枕下</text>
    <text x="380" y="292" text-anchor="middle" font-size="9" fill="#1B1A17" stroke="none">一庐之留</text>
    <text x="380" y="312" text-anchor="middle" font-size="7.5" fill="#6B655C" stroke="none">妻与子在此　节不在</text>
  </g>

  <g>
    <rect x="504" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="518" y="84" font-size="10" fill="#8C2E23" stroke="none">三　入关</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M512 272 L724 272" stroke-width="0.12"/>
      <path d="M584 208 L664 208 L664 272 L584 272 Z" stroke-width="0.32"/>
      <path d="M580 200 L668 200 L668 208 L580 208 Z" stroke-width="0.26"/>
      <path d="M592 214 L620 214 L620 268 L592 268 Z" stroke-width="0.22"/>
      <path d="M628 214 L656 214 L656 268 L628 268 Z" stroke-width="0.22"/>
      <path d="M598 220 L598 262 M606 220 L606 262 M614 220 L614 262 M634 220 L634 262 M642 220 L642 262 M650 220 L650 262" stroke-width="0.04"/>
      <circle cx="592" cy="218" r="2.4" stroke-width="0.1"/>
      <circle cx="656" cy="218" r="2.4" stroke-width="0.1"/>
      <path d="M592 268 L656 268" stroke-width="0.16"/>
      <g stroke="#8C2E23" stroke-width="0.14">
        <path d="M608 188 L640 188 L640 200 L608 200 Z"/>
        <path d="M612 193 L636 193" stroke-width="0.05"/>
      </g>
      <path d="M600 214 L600 232" stroke-width="0.12"/>
      <path d="M596 232 Q592 240 596 244 Q600 248 600 240" stroke-width="0.14"/>
      <path d="M604 232 Q608 240 604 244 Q600 248 600 240" stroke-width="0.14"/>
      <path d="M598 232 L602 232" stroke-width="0.12"/>
      <path d="M584 272 L576 275 M664 272 L672 275" stroke-width="0.06"/>
    </g>
    <text x="618" y="100" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">关有额　门有节</text>
    <text x="618" y="112" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">入此关者　十三年之人</text>
    <text x="618" y="292" text-anchor="middle" font-size="9" fill="#1B1A17" stroke="none">一关之入</text>
    <text x="618" y="312" text-anchor="middle" font-size="7.5" fill="#6B655C" stroke="none">去时百人　归时二人</text>
  </g>
</svg>
<div style="text-align:center;font-size:11.5px;color:#6B655C;margin-top:2px;letter-spacing:.5px">
第十一回　义理三事：一出汉塞、一庐之留、一关之入
</div>
</div>
"""


def a():
    return page("节图印", "卷三 元狩　第十一回　汉节　道里　博望", A_HTML, height=600, tip="三格：汉节·道里·博望印")


def b():
    return page("塞庐关", "卷三 元狩　第十一回　出塞　穹庐　入关", B_HTML, height=600, tip="三格：出塞·穹庐·入关")


FIGS = {"lu011-a-sanwu": a, "lu011-b-sanshi": b}

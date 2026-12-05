# -*- coding: utf-8 -*-
"""HW014《第十四回 南越》图"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from figlib_page import page

A_HTML = r"""
<div style="max-width:820px;margin:0 auto">
<svg viewBox="0 30 760 364" preserveAspectRatio="xMidYMid meet" style="width:760px;max-width:100%;height:364px;display:block">
  <g>
    <rect x="28" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="42" y="84" font-size="10" fill="#8C2E23" stroke="none">一　银印</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M44 272 L238 272" stroke-width="0.12"/>
      <path d="M96 240 L154 240 L162 232 L104 232 Z" stroke-width="0.2"/>
      <path d="M104 232 L104 214 L162 214 L162 232" stroke-width="0.24"/>
      <path d="M154 240 L162 232 L162 214" stroke-width="0.12"/>
      <path d="M112 214 L142 214 L138 202 L116 202 Z" stroke-width="0.22"/>
      <path d="M116 202 L138 202" stroke-width="0.08"/>
      <path d="M92 240 L168 240 L168 250 L92 250 Z" stroke-width="0.22"/>
      <path d="M92 250 L86 253 M168 250 L174 253" stroke-width="0.06"/>
      <g stroke="#8C2E23" stroke-width="0.16">
        <path d="M178 244 Q192 236 204 244 Q192 250 178 244"/>
        <path d="M180 244 Q192 240 202 244" stroke-width="0.08"/>
      </g>
      <path d="M112 222 L146 222 M112 228 L146 228" stroke-width="0.05"/>
    </g>
    <text x="141" y="100" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">银印一　丞相之秩</text>
    <text x="141" y="112" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">绶下垂　而权在其族</text>
    <text x="141" y="292" text-anchor="middle" font-size="9" fill="#1B1A17" stroke="none">一印之赐</text>
    <text x="141" y="312" text-anchor="middle" font-size="7.5" fill="#6B655C" stroke="none">位可赐　族不可赐</text>
  </g>

  <g>
    <rect x="266" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="280" y="84" font-size="10" fill="#8C2E23" stroke="none">二　函节</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M280 272 L484 272" stroke-width="0.12"/>
      <path d="M326 240 L430 240 L430 268 L326 268 Z" stroke-width="0.28"/>
      <path d="M326 234 L430 234 L436 240 L326 240 Z" stroke-width="0.2"/>
      <path d="M430 240 L436 234 L436 262 L430 268" stroke-width="0.12"/>
      <path d="M326 234 L326 240" stroke-width="0.16"/>
      <path d="M376 234 L376 268" stroke-width="0.12"/>
      <path d="M330 256 L424 256" stroke-width="0.1"/>
      <g stroke="#8C2E23" stroke-width="0.18">
        <path d="M368 244 Q376 240 384 244 L384 262 Q376 266 368 262 Z"/>
        <path d="M372 252 L380 252 M374 256 L378 256" stroke-width="0.06"/>
      </g>
      <path d="M320 268 L312 271 M430 268 L438 271" stroke-width="0.06"/>
    </g>
    <text x="380" y="100" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">一封之函　节在其中</text>
    <text x="380" y="112" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">置塞上　以谢其罪</text>
    <text x="380" y="292" text-anchor="middle" font-size="9" fill="#1B1A17" stroke="none">一函之节</text>
    <text x="380" y="312" text-anchor="middle" font-size="7.5" fill="#6B655C" stroke="none">敬其节　不畏其人</text>
  </g>

  <g>
    <rect x="504" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="518" y="84" font-size="10" fill="#8C2E23" stroke="none">三　楼船</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M512 272 L724 272" stroke-width="0.12"/>
      <path d="M540 246 L700 246 L676 268 L564 268 Z" stroke-width="0.32"/>
      <path d="M540 246 L536 236 L544 236" stroke-width="0.16"/>
      <path d="M700 246 L708 236 L700 236" stroke-width="0.16"/>
      <path d="M556 254 L684 254" stroke-width="0.08"/>
      <rect x="576" y="206" width="88" height="40" stroke-width="0.26"/>
      <path d="M576 214 L664 214" stroke-width="0.08"/>
      <path d="M590 206 L590 246 M606 206 L606 246 M622 206 L622 246 M638 206 L638 246 M654 206 L654 246" stroke-width="0.05"/>
      <rect x="592" y="176" width="56" height="30" stroke-width="0.24"/>
      <path d="M592 184 L648 184" stroke-width="0.06"/>
      <path d="M602 176 L602 206 M616 176 L616 206 M630 176 L630 206 M642 176 L642 206" stroke-width="0.04"/>
      <path d="M606 176 L606 166 L634 166 L634 176" stroke-width="0.18"/>
      <path d="M620 166 L620 150" stroke-width="0.14"/>
      <path d="M620 152 L654 158 L620 164" stroke-width="0.16"/>
      <path d="M568 232 L552 240 M674 232 L690 240" stroke-width="0.14"/>
      <path d="M570 228 L692 228" stroke-width="0.06"/>
      <path d="M700 262 L712 266" stroke-width="0.08"/>
    </g>
    <text x="618" y="100" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">舟如楼　自上攻其城</text>
    <text x="618" y="112" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">越以水为国　故以水攻</text>
    <text x="618" y="292" text-anchor="middle" font-size="9" fill="#1B1A17" stroke="none">一楼之船</text>
    <text x="618" y="312" text-anchor="middle" font-size="7.5" fill="#6B655C" stroke="none">其险在水　其败亦在水</text>
  </g>
</svg>
<div style="text-align:center;font-size:11.5px;color:#6B655C;margin-top:2px;letter-spacing:.5px">
第十四回　义理三物：一银印、一函之节、一楼之船
</div>
</div>
"""

B_HTML = r"""
<div style="max-width:820px;margin:0 auto">
<svg viewBox="0 30 760 364" preserveAspectRatio="xMidYMid meet" style="width:760px;max-width:100%;height:364px;display:block">
  <g>
    <rect x="28" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="42" y="84" font-size="10" fill="#8C2E23" stroke="none">一　除关</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M44 272 L240 272" stroke-width="0.12"/>
      <path d="M52 220 L228 220 L228 268 L52 268 Z" stroke-width="0.3"/>
      <path d="M52 228 L228 228" stroke-width="0.12"/>
      <path d="M52 220 L52 208 L62 208 L62 220 M74 220 L74 208 L84 208 L84 220 M96 220 L96 208 L106 208 L106 220 M174 220 L174 208 L184 208 L184 220 M196 220 L196 208 L206 208 L206 220 M218 220 L218 208 L228 208 L228 220" stroke-width="0.16"/>
      <path d="M118 234 L162 234 L162 268 L118 268 Z" stroke-width="0.18"/>
      <path d="M114 230 L166 230" stroke-width="0.14"/>
      <path d="M118 234 L118 268" stroke-width="0.22"/>
      <path d="M118 240 L134 250 L134 268" stroke-width="0.14"/>
      <path d="M52 268 L44 271 M228 268 L236 271" stroke-width="0.06"/>
      <path d="M108 272 L116 272 M164 272 L172 272" stroke-width="0.08"/>
    </g>
    <text x="141" y="100" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">关去其守　则门不闭</text>
    <text x="141" y="112" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">使者至　不需符传</text>
    <text x="141" y="292" text-anchor="middle" font-size="9" fill="#1B1A17" stroke="none">一关之除</text>
    <text x="141" y="312" text-anchor="middle" font-size="7.5" fill="#6B655C" stroke="none">守撤则门开</text>
  </g>

  <g>
    <rect x="266" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="280" y="84" font-size="10" fill="#8C2E23" stroke="none">二　番禺</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M280 272 L484 272" stroke-width="0.12"/>
      <path d="M318 228 L440 228 L440 268 L318 268 Z" stroke-width="0.28"/>
      <path d="M318 220 L326 220 L326 228 M340 220 L348 220 L348 228 M362 220 L370 220 L370 228 M396 220 L404 220 L404 228 M418 220 L426 220 L426 228 M432 220 L440 220 L440 228" stroke-width="0.14"/>
      <path d="M352 190 L406 190 L406 228 L352 228 Z" stroke-width="0.24"/>
      <path d="M352 198 L406 198" stroke-width="0.06"/>
      <path d="M364 190 L364 228 M380 190 L380 228 M394 190 L394 228" stroke-width="0.04"/>
      <path d="M358 190 L400 190 L400 180 L358 180 Z" stroke-width="0.2"/>
      <path d="M360 236 L372 236 L372 268 L360 268 Z" stroke-width="0.14"/>
      <path d="M318 268 L310 271 M440 268 L448 271" stroke-width="0.06"/>
    </g>
    <g fill="#8C2E23" stroke="none">
      <path d="M366 178 C358 166 362 158 356 146 C366 152 364 144 370 136 C376 148 374 156 380 164 C384 170 380 176 376 178 Z"/>
      <path d="M386 178 C380 168 384 160 380 150 C388 156 387 148 392 142 C398 154 396 162 398 170 C400 175 394 178 390 178 Z"/>
      <path d="M348 178 C342 170 345 164 342 156 C350 162 350 156 354 152 C358 162 356 168 358 174 C358 177 352 179 348 178 Z"/>
    </g>
    <g fill="none" stroke="#8C2E23" stroke-width="0.08">
      <path d="M364 172 C360 164 364 158 362 152"/>
      <path d="M388 172 C384 164 388 158 386 154"/>
      <path d="M326 216 Q322 206 327 198"/>
      <path d="M430 216 Q435 206 430 198"/>
    </g>
    <text x="380" y="100" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">会暮纵火　城上皆火</text>
    <text x="380" y="112" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">犁旦而降　降者不战</text>
    <text x="380" y="292" text-anchor="middle" font-size="9" fill="#1B1A17" stroke="none">一夜之火</text>
    <text x="380" y="312" text-anchor="middle" font-size="7.5" fill="#6B655C" stroke="none">火其城　不火其粟</text>
  </g>

  <g>
    <rect x="504" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="518" y="84" font-size="10" fill="#8C2E23" stroke="none">三　九郡</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M512 272 L724 272" stroke-width="0.12"/>
      <path d="M598 268 L598 196 L642 196 L642 268 Z" stroke-width="0.3"/>
      <path d="M594 196 L646 196 L646 188 L594 188 Z" stroke-width="0.22"/>
      <path d="M600 204 L640 204" stroke-width="0.08"/>
      <path d="M512 264 L596 264" stroke-width="0.1"/>
      <path d="M644 264 L724 264" stroke-width="0.1"/>
      <path d="M512 258 L512 270 M540 260 L540 270 M570 260 L570 270 M676 260 L676 270 M700 258 L700 270" stroke-width="0.05"/>
      <path d="M560 268 L560 250 M570 268 L570 244 M580 268 L580 252" stroke-width="0.08"/>
      <path d="M556 250 L560 244 M566 244 L570 238 M576 252 L580 246" stroke-width="0.05"/>
      <path d="M660 268 L660 250 M670 268 L670 244 M680 268 L680 252" stroke-width="0.08"/>
      <path d="M656 250 L660 244 M666 244 L670 238 M676 252 L680 246" stroke-width="0.05"/>
      <path d="M598 268 L590 271 M642 268 L650 271" stroke-width="0.06"/>
    </g>
    <g stroke="#8C2E23" stroke-width="0.14">
      <path d="M606 212 L634 212 M606 222 L634 222 M606 232 L634 232 M606 242 L634 242"/>
    </g>
    <text x="618" y="100" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">石立于界　刻其郡名</text>
    <text x="618" y="112" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">自南海至日南　九郡</text>
    <text x="618" y="292" text-anchor="middle" font-size="9" fill="#1B1A17" stroke="none">一石之界</text>
    <text x="618" y="312" text-anchor="middle" font-size="7.5" fill="#6B655C" stroke="none">郡者非其名　是其吏</text>
  </g>
</svg>
<div style="text-align:center;font-size:11.5px;color:#6B655C;margin-top:2px;letter-spacing:.5px">
第十四回　义理三事：一关之除、一夜之火、一石之界
</div>
</div>
"""


def a():
    return page("印节船", "卷二 元狩　第十四回　银印　函节　楼船", A_HTML, height=600, tip="三格：银印·函节·楼船")


def b():
    return page("关火界", "卷二 元狩　第十四回　除关　番禺　九郡", B_HTML, height=600, tip="三格：除关·番禺火·九郡界")


FIGS = {"lu014-a-sanwu": a, "lu014-b-sanshi": b}

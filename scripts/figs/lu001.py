# -*- coding: utf-8 -*-
"""HW001《第一回 建元》图"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from figlib_page import page

A_HTML = r"""
<div style="max-width:820px;margin:0 auto">
<svg viewBox="0 30 760 364" preserveAspectRatio="xMidYMid meet" style="width:760px;max-width:100%;height:364px;display:block">
  <g>
    <rect x="28" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <g>
    <rect x="28" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="42" y="84" font-size="10" fill="#8C2E23" stroke="none">一　冠</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M44 272 L238 272" stroke-width="0.12"/>
      <path d="M114 238 L124 202 L162 202 L172 238 Z" stroke-width="0.34"/>
      <path d="M124 202 L162 202" stroke-width="0.28"/>
      <path d="M110 238 L176 238" stroke-width="0.3"/>
      <path d="M120 214 L166 214 M118 224 L168 224 M116 233 L170 233" stroke-width="0.14"/>
      <path d="M124 202 L128 196 L158 196 L162 202" stroke-width="0.14"/>
      <path d="M112 238 L112 252 L174 252 L174 238" stroke-width="0.26"/>
      <path d="M112 245 L174 245" stroke-width="0.06"/>
      <path d="M110 238 L104 260 M104 260 L100 268" stroke-width="0.14"/>
      <path d="M176 238 L182 260 M182 260 L186 268" stroke-width="0.14"/>
      <path d="M126 252 L126 266 M136 252 L136 266 M146 252 L146 266 M156 252 L156 264" stroke-width="0.04"/>
    </g>
    <text x="141" y="100" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">前高后低　三梁</text>
    <text x="141" y="112" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">冠在其首　而国在其上</text>
    <text x="141" y="292" text-anchor="middle" font-size="9" fill="#1B1A17" stroke="none">一顶朝冠</text>
    <text x="141" y="312" text-anchor="middle" font-size="7.5" fill="#6B655C" stroke="none">十六即位　冠未及三加</text>
  </g>
    <text x="141" y="100" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">前高后低　三梁</text>
    <text x="141" y="112" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">冠在其首　而国在其上</text>
    <text x="141" y="292" text-anchor="middle" font-size="9" fill="#1B1A17" stroke="none">一顶朝冠</text>
    <text x="141" y="312" text-anchor="middle" font-size="7.5" fill="#6B655C" stroke="none">十六即位　冠未及三加</text>
  </g>

  <g>
    <rect x="266" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="280" y="84" font-size="10" fill="#8C2E23" stroke="none">二　印</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M280 272 L484 272" stroke-width="0.12"/>
      <path d="M350 236 L414 236 L414 268 L350 268 Z" stroke-width="0.3"/>
      <path d="M356 236 L368 224 L396 224 L408 236" stroke-width="0.2"/>
      <path d="M374 224 L379 213 L390 213 L394 224 Z" stroke-width="0.2"/>
      <path d="M379 213 L390 213" stroke-width="0.15"/>
      <path d="M356 240 L408 240 M356 244 L408 244" stroke-width="0.04"/>
      <path d="M350 252 L414 252 M382 236 L382 268" stroke-width="0.1"/>
      <path d="M362 258 L374 246 M392 258 L404 248" stroke-width="0.03"/>
      <g stroke="#8C2E23" stroke-width="0.14">
        <path d="M424 246 L438 246 L438 260 L424 260 Z"/>
        <path d="M427 250 L435 250 M427 256 L435 256"/>
      </g>
      <path d="M348 268 L344 272 M416 268 L420 272" stroke-width="0.06"/>
    </g>
    <text x="380" y="100" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">方　覆斗钮　四字界格</text>
    <text x="380" y="112" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">一印在其手　则一牍可行</text>
    <text x="380" y="292" text-anchor="middle" font-size="9" fill="#1B1A17" stroke="none">一枚官印</text>
    <text x="380" y="312" text-anchor="middle" font-size="7.5" fill="#6B655C" stroke="none">丞相御史　各以其印封</text>
  </g>

  <g>
    <rect x="504" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <g>
    <rect x="504" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="518" y="84" font-size="10" fill="#8C2E23" stroke="none">三　牍</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M512 272 L724 272" stroke-width="0.12"/>
      <path d="M576 196 L660 196 L660 268 L576 268 Z" stroke-width="0.34"/>
      <path d="M582 202 L654 202 L654 262 L582 262" stroke-width="0.07"/>
      <path d="M596 208 L596 256 M610 208 L610 256 M624 208 L624 256 M638 208 L638 256" stroke-width="0.06"/>
      <path d="M576 212 L576 212 M576 212 L572 212 M660 212 L664 212 M576 250 L572 250 M660 250 L664 250" stroke-width="0.14"/>
      <path d="M576 212 L660 212 M576 250 L660 250" stroke-width="0.05"/>
      <path d="M576 268 L572 272 M660 268 L664 272" stroke-width="0.06"/>
      <path d="M586 196 L586 190 L650 190 L650 196" stroke-width="0.06"/>
    </g>
    <text x="618" y="100" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">一尺之牍　四行</text>
    <text x="618" y="112" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">自上而下　不待其请</text>
    <text x="618" y="292" text-anchor="middle" font-size="9" fill="#1B1A17" stroke="none">一具诏牍</text>
    <text x="618" y="312" text-anchor="middle" font-size="7.5" fill="#6B655C" stroke="none">举贤良方正　直言极谏</text>
  </g>
    <text x="618" y="100" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">一尺之牍　四行</text>
    <text x="618" y="112" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">自上而下　不待其请</text>
    <text x="618" y="292" text-anchor="middle" font-size="9" fill="#1B1A17" stroke="none">一具诏牍</text>
    <text x="618" y="312" text-anchor="middle" font-size="7.5" fill="#6B655C" stroke="none">举贤良方正　直言极谏</text>
  </g>
</svg>
<div style="text-align:center;font-size:11.5px;color:#6B655C;margin-top:2px;letter-spacing:.5px">
第一回　名物三事：一顶朝冠、一枚官印、一具诏牍
</div>
</div>
"""

B_HTML = r"""
<div style="max-width:820px;margin:0 auto">
<svg viewBox="0 30 760 364" preserveAspectRatio="xMidYMid meet" style="width:760px;max-width:100%;height:364px;display:block">
  <g>
    <rect x="28" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="42" y="84" font-size="10" fill="#8C2E23" stroke="none">一　简首</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M44 272 L238 272" stroke-width="0.12"/>
      <path d="M104 190 L120 190 L120 268 L104 268 Z" stroke-width="0.3"/>
      <path d="M126 208 L142 208 L142 268 L126 268 Z" stroke-width="0.2"/>
      <path d="M148 208 L164 208 L164 268 L148 268 Z" stroke-width="0.2"/>
      <path d="M170 208 L186 208 L186 268 L170 268 Z" stroke-width="0.2"/>
      <path d="M100 224 L190 224 M100 252 L190 252" stroke-width="0.14"/>
      <path d="M108 198 L108 264 M130 214 L130 264 M152 214 L152 264 M174 214 L174 264" stroke-width="0.04"/>
      <g stroke="#8C2E23" stroke-width="0.14">
        <path d="M112 196 L112 204"/>
      </g>
      <path d="M104 268 L100 272 M186 268 L190 272" stroke-width="0.06"/>
    </g>
    <text x="141" y="100" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">首简高一寸　余简齐</text>
    <text x="141" y="112" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">一在其前　则余皆附</text>
    <text x="141" y="292" text-anchor="middle" font-size="9" fill="#1B1A17" stroke="none">一束简首</text>
    <text x="141" y="312" text-anchor="middle" font-size="7.5" fill="#6B655C" stroke="none">古以元年　至是乃有号</text>
  </g>

  <g>
    <rect x="266" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <g>
    <rect x="266" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="280" y="84" font-size="10" fill="#8C2E23" stroke="none">二　两席</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M280 272 L484 272" stroke-width="0.12"/>
      <path d="M318 194 L424 194 L424 226 L318 226 Z" stroke-width="0.3"/>
      <path d="M324 200 L418 200 L418 220 L324 220" stroke-width="0.09"/>
      <path d="M324 200 L418 220 M418 200 L324 220 M324 206 L418 214 M324 214 L418 206 M340 200 L340 220 M362 200 L362 220 M386 200 L386 220 M408 200 L408 220" stroke-width="0.035"/>
      <path d="M318 226 L314 236 M424 226 L428 236 M318 194 L314 186 M424 194 L428 186" stroke-width="0.1"/>
      <path d="M330 232 L440 232 L440 268 L330 268 Z" stroke-width="0.32"/>
      <path d="M336 238 L434 238 L434 262 L336 262" stroke-width="0.09"/>
      <path d="M336 238 L434 262 M434 238 L336 262 M336 244 L434 256 M336 256 L434 244 M352 238 L352 262 M376 238 L376 262 M400 238 L400 262 M422 238 L422 262" stroke-width="0.035"/>
      <path d="M330 268 L326 278 M440 268 L444 278 M330 232 L326 224 M440 232 L444 224" stroke-width="0.1"/>
    </g>
    <text x="380" y="100" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">两席　一前一后　不并列</text>
    <text x="380" y="112" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">并尊者　各守其分</text>
    <text x="380" y="292" text-anchor="middle" font-size="9" fill="#1B1A17" stroke="none">两领席</text>
    <text x="380" y="312" text-anchor="middle" font-size="7.5" fill="#6B655C" stroke="none">一主旧法　一主内事</text>
  </g>
    <text x="380" y="100" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">两席　一前一后　不并列</text>
    <text x="380" y="112" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">并尊者　各守其分</text>
    <text x="380" y="292" text-anchor="middle" font-size="9" fill="#1B1A17" stroke="none">两领席</text>
    <text x="380" y="312" text-anchor="middle" font-size="7.5" fill="#6B655C" stroke="none">一主旧法　一主内事</text>
  </g>

  <g>
    <rect x="504" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <g>
    <rect x="504" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="518" y="84" font-size="10" fill="#8C2E23" stroke="none">三　束</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M512 272 L724 272" stroke-width="0.12"/>
      <path d="M586 198 L652 198 L652 268 L586 268 Z" stroke-width="0.32"/>
      <path d="M592 204 L646 204 L646 262 L592 262" stroke-width="0.08"/>
      <path d="M604 204 L604 262 M616 204 L616 262 M628 204 L628 262 M640 204 L640 262" stroke-width="0.09"/>
      <path d="M582 216 L656 216 M582 252 L656 252" stroke-width="0.2"/>
      <path d="M586 216 L582 216 M586 252 L582 252 M652 216 L656 216 M652 252 L656 252" stroke-width="0.12"/>
      <g stroke="#8C2E23" stroke-width="0.16">
        <path d="M622 210 L638 210 L638 224 L622 224 Z"/>
        <path d="M626 217 L634 217"/>
      </g>
      <path d="M630 208 L634 212 M634 208 L630 212" stroke-width="0.08"/>
      <path d="M586 268 L582 272 M652 268 L656 272" stroke-width="0.06"/>
    </g>
    <text x="618" y="100" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">束以两绳　封以泥</text>
    <text x="618" y="112" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">解之者　在其任</text>
    <text x="618" y="292" text-anchor="middle" font-size="9" fill="#1B1A17" stroke="none">一束简册</text>
    <text x="618" y="312" text-anchor="middle" font-size="7.5" fill="#6B655C" stroke="none">奏可而后下　下则人知所趋</text>
  </g>
      <path d="M634 204 L638 208 M638 204 L634 208" stroke-width="0.06"/>
      <path d="M604 198 L604 268 M616 198 L616 268 M628 198 L628 268 M640 198 L640 268" stroke-width="0.07"/>
      <path d="M586 268 L582 272 M652 268 L656 272" stroke-width="0.06"/>
    </g>
    <text x="618" y="100" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">束以两绳　封以泥</text>
    <text x="618" y="112" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">解之者　在其任</text>
    <text x="618" y="292" text-anchor="middle" font-size="9" fill="#1B1A17" stroke="none">一束简册</text>
    <text x="618" y="312" text-anchor="middle" font-size="7.5" fill="#6B655C" stroke="none">奏可而后下　下则人知所趋</text>
  </g>
</svg>
<div style="text-align:center;font-size:11.5px;color:#6B655C;margin-top:2px;letter-spacing:.5px">
第一回　义理三事：一束简首、两领席、一束简册
</div>
</div>
"""


def a():
    return page("冠印牍", "卷一 建元　第一回　冠　印　牍", A_HTML, height=600, tip="三格：冠·印·牍")


def b():
    return page("首席束", "卷一 建元　第一回　简首　两席　束", B_HTML, height=600, tip="三格：简首·两席·束")


FIGS = {"lu001-a-sanwu": a, "lu001-b-sanshi": b}

# -*- coding: utf-8 -*-
"""HW004《第四回 长门》图"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from figlib_page import page

A_HTML = r"""
<div style="max-width:820px;margin:0 auto">
<svg viewBox="0 30 760 364" preserveAspectRatio="xMidYMid meet" style="width:760px;max-width:100%;height:364px;display:block">
  <g>
    <rect x="28" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="42" y="84" font-size="10" fill="#8C2E23" stroke="none">一　约书</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M44 272 L238 272" stroke-width="0.12"/>
      <path d="M100 198 L182 198 L182 262 L100 262 Z" stroke-width="0.32"/>
      <path d="M106 204 L176 204 L176 256 L106 256" stroke-width="0.07"/>
      <path d="M106 216 L176 216 M106 228 L170 228 M106 240 L176 240" stroke-width="0.14"/>
      <path d="M120 246 L120 250 M140 246 L140 250 M160 246 L160 250" stroke-width="0.05"/>
      <g stroke="#8C2E23" stroke-width="0.16">
        <path d="M110 250 L122 250 L122 258 L110 258 Z"/>
        <path d="M154 250 L166 250 L166 258 L154 258 Z"/>
      </g>
      <path d="M100 198 L100 190 L182 190 L182 198" stroke-width="0.1"/>
      <path d="M100 262 L96 266 M182 262 L186 266" stroke-width="0.06"/>
    </g>
    <text x="141" y="100" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">两押相合　一约乃成</text>
    <text x="141" y="112" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">约在其前　位在其后</text>
    <text x="141" y="292" text-anchor="middle" font-size="9" fill="#1B1A17" stroke="none">一纸婚约</text>
    <text x="141" y="312" text-anchor="middle" font-size="7.5" fill="#6B655C" stroke="none">姑为媒　母为诺</text>
  </g>

  <g>
    <rect x="266" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="280" y="84" font-size="10" fill="#8C2E23" stroke="none">二　后玺</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M280 272 L484 272" stroke-width="0.12"/>
      <path d="M350 232 L420 232 L420 264 L350 264 Z" stroke-width="0.34"/>
      <path d="M356 232 L366 218 L404 218 L414 232" stroke-width="0.24"/>
      <path d="M370 218 L370 212 L394 212 L394 218" stroke-width="0.16"/>
      <path d="M374 212 L374 208 M390 212 L390 208" stroke-width="0.12"/>
      <path d="M366 218 L404 218" stroke-width="0.22"/>
      <path d="M356 238 L414 238 M356 242 L414 242" stroke-width="0.05"/>
      <path d="M350 250 L420 250 M385 232 L385 264" stroke-width="0.1"/>
      <path d="M360 256 L372 244 M400 257 L412 246" stroke-width="0.03"/>
      <path d="M348 264 L344 268 M422 264 L426 268" stroke-width="0.06"/>
    </g>
    <text x="380" y="100" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">方　斗钮　界格四字</text>
    <text x="380" y="112" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">玺在手　则令行于宫</text>
    <text x="380" y="292" text-anchor="middle" font-size="9" fill="#1B1A17" stroke="none">一枚后玺</text>
    <text x="380" y="312" text-anchor="middle" font-size="7.5" fill="#6B655C" stroke="none">收其玺绶　位乃去</text>
  </g>

  <g>
    <rect x="504" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="518" y="84" font-size="10" fill="#8C2E23" stroke="none">三　医金</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M512 272 L724 272" stroke-width="0.12"/>
      <path d="M596 214 L600 214 Q598 208 604 206 L626 206 Q632 208 630 214 L634 214" stroke-width="0.2"/>
      <path d="M600 214 Q580 226 578 244 Q576 266 600 270 L628 270 Q652 266 650 244 Q648 226 630 214" stroke-width="0.32"/>
      <path d="M596 220 Q590 232 590 244 Q590 260 602 264" stroke-width="0.06"/>
      <path d="M634 220 Q640 232 640 244 Q640 260 628 264" stroke-width="0.06"/>
      <path d="M598 216 L632 216" stroke-width="0.16"/>
      <path d="M604 210 Q614 218 624 210" stroke-width="0.12"/>
      <path d="M614 218 L614 226 M610 226 L618 226" stroke-width="0.1"/>
      <circle cx="672" cy="262" r="8" stroke-width="0.28"/>
      <path d="M668 262 L676 262 M672 258 L672 266" stroke-width="0.08"/>
      <circle cx="690" cy="266" r="7" stroke-width="0.24"/>
      <path d="M686 266 L694 266 M690 262 L690 270" stroke-width="0.07"/>
      <circle cx="682" cy="250" r="6" stroke-width="0.2"/>
      <path d="M679 250 L685 250 M682 247 L682 253" stroke-width="0.06"/>
    </g>
  </g>
    <text x="618" y="100" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">九千万　一囊</text>
    <text x="618" y="112" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">钱尽而子不至</text>
    <text x="618" y="292" text-anchor="middle" font-size="9" fill="#1B1A17" stroke="none">一囊医金</text>
    <text x="618" y="312" text-anchor="middle" font-size="7.5" fill="#6B655C" stroke="none">求子之尽　一无所获</text>
  </g>
</svg>
<div style="text-align:center;font-size:11.5px;color:#6B655C;margin-top:2px;letter-spacing:.5px">
第四回　名物三事：一纸婚约、一枚后玺、一囊医金
</div>
</div>
"""

B_HTML = r"""
<div style="max-width:820px;margin:0 auto">
<svg viewBox="0 30 760 364" preserveAspectRatio="xMidYMid meet" style="width:760px;max-width:100%;height:364px;display:block">
  <g>
    <rect x="28" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="42" y="84" font-size="10" fill="#8C2E23" stroke="none">一　长门</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M44 272 L238 272" stroke-width="0.12"/>
      <path d="M96 272 L96 208 L186 208 L186 272" stroke-width="0.3"/>
      <path d="M88 208 L194 208 L194 198 L88 198 Z" stroke-width="0.24"/>
      <path d="M102 272 L102 214 M180 272 L180 214" stroke-width="0.06"/>
      <path d="M132 272 L132 216 L150 216 L150 272" stroke-width="0.28"/>
      <path d="M150 272 L150 216 L168 216 L168 272" stroke-width="0.28"/>
      <path d="M132 226 L150 226 M132 240 L150 240 M132 254 L150 254" stroke-width="0.05"/>
      <path d="M150 226 L168 226 M150 240 L168 240 M150 254 L168 254" stroke-width="0.05"/>
      <circle cx="146" cy="246" r="2.4" stroke-width="0.14"/>
      <circle cx="154" cy="246" r="2.4" stroke-width="0.14"/>
      <path d="M141 272 L137 266 M159 272 L163 266" stroke-width="0.06"/>
      <path d="M100 262 L104 258 M176 262 L172 258" stroke-width="0.04"/>
    </g>
    <text x="141" y="100" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">两扇　闭而无入</text>
    <text x="141" y="112" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">门在　而无入者</text>
    <text x="141" y="292" text-anchor="middle" font-size="9" fill="#1B1A17" stroke="none">一扇长门</text>
    <text x="141" y="312" text-anchor="middle" font-size="7.5" fill="#6B655C" stroke="none">罢退居之　不复其位</text>
  </g>

  <g>
    <rect x="266" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="280" y="84" font-size="10" fill="#8C2E23" stroke="none">二　长门赋</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M280 272 L484 272" stroke-width="0.12"/>
      <path d="M330 196 L342 196 L342 258 L330 258 Z" stroke-width="0.26"/>
      <path d="M348 196 L360 196 L360 258 L348 258 Z" stroke-width="0.26"/>
      <path d="M366 196 L378 196 L378 258 L366 258 Z" stroke-width="0.26"/>
      <path d="M384 196 L396 196 L396 258 L384 258 Z" stroke-width="0.26"/>
      <path d="M402 196 L414 196 L414 258 L402 258 Z" stroke-width="0.26"/>
      <path d="M420 196 L432 196 L432 258 L420 258 Z" stroke-width="0.26"/>
      <path d="M326 210 L436 210 M326 246 L436 246" stroke-width="0.18"/>
      <path d="M326 210 L322 210 M326 246 L322 246 M432 210 L436 210 M432 246 L436 246" stroke-width="0.1"/>
      <path d="M336 202 L336 254 M354 202 L354 254 M372 202 L372 254 M390 202 L390 254 M408 202 L408 254 M426 202 L426 254" stroke-width="0.04"/>
      <g stroke-width="0.05">
        <path d="M336 216 L336 244 M354 214 L354 246 M372 212 L372 248 M390 214 L390 246 M408 216 L408 244 M426 218 L426 242"/>
      </g>
      <g stroke="#8C2E23" stroke-width="0.1">
        <path d="M414 250 L426 250 L426 258 L414 258 Z"/>
      </g>
      <path d="M330 258 L326 262 M432 258 L436 262" stroke-width="0.06"/>
    </g>
    <text x="380" y="100" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">六简　两绳　一束</text>
    <text x="380" y="112" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">文存而事亡</text>
    <text x="380" y="292" text-anchor="middle" font-size="9" fill="#1B1A17" stroke="none">一束长门赋</text>
    <text x="380" y="312" text-anchor="middle" font-size="7.5" fill="#6B655C" stroke="none">见文选　序为后人所加</text>
  </g>

  <g>
    <rect x="504" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="518" y="84" font-size="10" fill="#8C2E23" stroke="none">三　空庭</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M512 272 L724 272" stroke-width="0.12"/>
      <path d="M566 272 L566 246 L678 246 L678 272" stroke-width="0.3"/>
      <path d="M572 246 L572 234 L672 234 L672 246" stroke-width="0.26"/>
      <path d="M578 234 L578 226 L666 226 L666 234" stroke-width="0.2"/>
      <path d="M566 258 L678 258" stroke-width="0.06"/>
      <path d="M594 246 L594 240 M608 246 L608 240 M622 246 L622 240 M636 246 L636 240 M650 246 L650 240" stroke-width="0.04"/>
      <g stroke-width="0.1">
        <path d="M700 272 Q698 254 704 242"/>
        <path d="M706 272 Q708 252 714 244"/>
        <path d="M694 272 Q688 258 690 248"/>
      </g>
      <path d="M702 268 L698 274 M710 268 L714 272" stroke-width="0.05"/>
    </g>
    <text x="618" y="100" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">三阶　无履　草在阶侧</text>
    <text x="618" y="112" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">阶不改　而无人上</text>
    <text x="618" y="292" text-anchor="middle" font-size="9" fill="#1B1A17" stroke="none">一庭空阶</text>
    <text x="618" y="312" text-anchor="middle" font-size="7.5" fill="#6B655C" stroke="none">一人在内　其阶自空</text>
  </g>
</svg>
<div style="text-align:center;font-size:11.5px;color:#6B655C;margin-top:2px;letter-spacing:.5px">
第四回　义理三事：一扇长门、一束长门赋、一庭空阶
</div>
</div>
"""


def a():
    return page("约玺金", "卷一 建元　第四回　约书　后玺　医金", A_HTML, height=600, tip="三格：约书·后玺·医金")


def b():
    return page("门赋阶", "卷一 建元　第四回　长门　长门赋　空阶", B_HTML, height=600, tip="三格：长门·长门赋·空阶")


FIGS = {"lu004-a-sanwu": a, "lu004-b-sanshi": b}

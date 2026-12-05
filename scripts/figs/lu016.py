# -*- coding: utf-8 -*-
"""HW016《第十六回 封禅》图"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from figlib_page import page

A_HTML = r"""
<div style="max-width:820px;margin:0 auto">
<svg viewBox="0 30 760 364" preserveAspectRatio="xMidYMid meet" style="width:760px;max-width:100%;height:364px;display:block">
  <g>
    <rect x="28" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="42" y="84" font-size="10" fill="#8C2E23" stroke="none">一　玉牒</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M44 272 L238 272" stroke-width="0.12"/>
      <path d="M70 232 L212 232 L212 268 L70 268 Z" stroke-width="0.3"/>
      <path d="M70 224 L212 224 L220 232 L70 232 Z" stroke-width="0.22"/>
      <path d="M212 232 L220 224 L220 260 L212 268" stroke-width="0.12"/>
      <path d="M78 232 L78 168 L120 168 L120 232 Z" stroke-width="0.26"/>
      <path d="M78 168 L84 162 L126 162 L120 168" stroke-width="0.12"/>
      <g stroke="#8C2E23" stroke-width="0.09">
        <path d="M86 182 L112 182 M86 192 L112 192 M86 202 L112 202 M86 212 L112 212"/>
      </g>
      <path d="M120 232 L126 226 L126 162" stroke-width="0.1"/>
      <path d="M70 244 L212 244" stroke-width="0.06"/>
      <g stroke="#8C2E23" stroke-width="0.16">
        <path d="M130 240 L152 240 L152 260 L130 260 Z"/>
        <path d="M136 246 L146 246 M136 252 L146 252" stroke-width="0.06"/>
      </g>
      <path d="M70 268 L62 271 M212 268 L220 271" stroke-width="0.06"/>
    </g>
    <text x="141" y="100" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">牒书其辞　辞秘不宣</text>
    <text x="141" y="112" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">金泥检缝　银绳三绕</text>
    <text x="141" y="292" text-anchor="middle" font-size="9" fill="#1B1A17" stroke="none">一牒之秘</text>
    <text x="141" y="312" text-anchor="middle" font-size="7.5" fill="#6B655C" stroke="none">辞秘则美恶皆不可知</text>
  </g>

  <g>
    <rect x="266" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="280" y="84" font-size="10" fill="#8C2E23" stroke="none">二　五色</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M280 272 L484 272" stroke-width="0.12"/>
      <path d="M316 268 L344 200 L412 200 L440 268 Z" stroke-width="0.3"/>
      <path d="M340 226 L416 226" stroke-width="0.14"/>
      <path d="M336 214 L420 214" stroke-width="0.1"/>
      <path d="M332 240 L424 240" stroke-width="0.1"/>
      <path d="M328 254 L428 254" stroke-width="0.1"/>
      <g stroke="#8C2E23" stroke-width="0.14">
        <path d="M336 214 L420 214"/>
        <path d="M332 240 L424 240"/>
      </g>
      <path d="M350 200 L346 268" stroke-width="0.04"/>
      <path d="M406 200 L410 268" stroke-width="0.04"/>
      <path d="M452 268 L452 232 M456 268 L456 226 M460 268 L460 236" stroke-width="0.1"/>
      <path d="M448 234 L452 228 M452 230 L456 222 M456 238 L460 232" stroke-width="0.07"/>
      <path d="M468 268 L468 236 M472 268 L472 230 M476 268 L476 240" stroke-width="0.08"/>
      <path d="M464 238 L468 232 M468 234 L472 226 M472 242 L476 236" stroke-width="0.06"/>
      <path d="M316 268 L308 271 M440 268 L448 271" stroke-width="0.06"/>
    </g>
    <text x="380" y="100" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">五色土益杂封　合四方之气</text>
    <text x="380" y="112" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">一茅三脊　以为神藉</text>
    <text x="380" y="292" text-anchor="middle" font-size="9" fill="#1B1A17" stroke="none">一封五色</text>
    <text x="380" y="312" text-anchor="middle" font-size="7.5" fill="#6B655C" stroke="none">杂者不专一色</text>
  </g>

  <g>
    <rect x="504" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="518" y="84" font-size="10" fill="#8C2E23" stroke="none">三　明堂</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M512 272 L724 272" stroke-width="0.12"/>
      <path d="M540 268 L540 250 L700 250 L700 268 Z" stroke-width="0.28"/>
      <path d="M534 250 L706 250" stroke-width="0.18"/>
      <path d="M556 250 L556 216 L684 216 L684 250 Z" stroke-width="0.26"/>
      <path d="M568 216 L568 250 M588 216 L588 250 M608 216 L608 250 M628 216 L628 250 M648 216 L648 250 M672 216 L672 250" stroke-width="0.05"/>
      <path d="M556 232 L684 232" stroke-width="0.05"/>
      <path d="M546 216 L620 182 L694 216" stroke-width="0.3"/>
      <path d="M552 216 L620 186 L688 216" stroke-width="0.08"/>
      <path d="M620 182 L620 172" stroke-width="0.14"/>
      <path d="M630 178 L640 182" stroke-width="0.06"/>
      <path d="M540 268 L532 271 M700 268 L708 271" stroke-width="0.06"/>
    </g>
    <text x="618" y="100" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">明堂之制　出公玉带图</text>
    <text x="618" y="112" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">制度未晓　得图而后作</text>
    <text x="618" y="292" text-anchor="middle" font-size="9" fill="#1B1A17" stroke="none">一堂之制</text>
    <text x="618" y="312" text-anchor="middle" font-size="7.5" fill="#6B655C" stroke="none">图至而制出</text>
  </g>
</svg>
<div style="text-align:center;font-size:11.5px;color:#6B655C;margin-top:2px;letter-spacing:.5px">
第十六回　义理三物：一牒之秘、一封五色、一堂之制
</div>
</div>
"""

B_HTML = r"""
<div style="max-width:820px;margin:0 auto">
<svg viewBox="0 30 760 364" preserveAspectRatio="xMidYMid meet" style="width:760px;max-width:100%;height:364px;display:block">
  <g>
    <rect x="28" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="42" y="84" font-size="10" fill="#8C2E23" stroke="none">一　立石</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M44 272 L238 272" stroke-width="0.12"/>
      <path d="M58 272 Q101 212 141 214 Q181 216 232 272" stroke-width="0.24"/>
      <path d="M96 236 Q120 222 141 222" stroke-width="0.06"/>
      <path d="M128 272 L128 190 L152 190 L152 272 Z" stroke-width="0.3"/>
      <path d="M134 200 L146 200 M134 210 L146 210 M134 220 L146 220" stroke-width="0.05"/>
      <path d="M122 272 L134 272 M146 272 L158 272" stroke-width="0.1"/>
      <path d="M128 190 L140 182 L152 190" stroke-width="0.16"/>
      <path d="M58 272 L50 274 M232 272 L240 274" stroke-width="0.06"/>
      <path d="M70 262 L114 230 M212 262 L168 230" stroke-width="0.04"/>
    </g>
    <text x="141" y="100" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">草木叶未生　令人上石</text>
    <text x="141" y="112" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">立之泰山之巅</text>
    <text x="141" y="292" text-anchor="middle" font-size="9" fill="#1B1A17" stroke="none">一石之立</text>
    <text x="141" y="312" text-anchor="middle" font-size="7.5" fill="#6B655C" stroke="none">无文故可久</text>
  </g>

  <g>
    <rect x="266" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="280" y="84" font-size="10" fill="#8C2E23" stroke="none">二　石函</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M280 272 L484 272" stroke-width="0.12"/>
      <path d="M292 272 L330 272 L330 240 L434 240 L434 272 L472 272" stroke-width="0.2"/>
      <path d="M292 264 L330 264 M434 264 L472 264" stroke-width="0.05"/>
      <path d="M298 268 L298 272 M308 266 L308 272 M466 268 L466 272 M456 266 L456 272" stroke-width="0.04"/>
      <path d="M334 236 L430 236 L430 266 L334 266 Z" stroke-width="0.28"/>
      <path d="M334 236 L340 230 L436 230 L430 236" stroke-width="0.18"/>
      <path d="M430 236 L436 230 L436 260 L430 266" stroke-width="0.12"/>
      <g stroke="#8C2E23" stroke-width="0.14">
        <path d="M374 242 L390 242 L390 258 L374 258 Z"/>
      </g>
      <path d="M334 252 L430 252" stroke-width="0.05"/>
      <path d="M348 226 L360 220 M390 222 L404 218 M418 224 L426 220" stroke-width="0.06"/>
      <path d="M326 240 L320 238 M438 240 L444 238" stroke-width="0.05"/>
    </g>
    <text x="380" y="100" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">玉牒在下　石函藏之</text>
    <text x="380" y="112" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">埋于封下　土覆其上</text>
    <text x="380" y="292" text-anchor="middle" font-size="9" fill="#1B1A17" stroke="none">一函之藏</text>
    <text x="380" y="312" text-anchor="middle" font-size="7.5" fill="#6B655C" stroke="none">入土则其书不与人见</text>
  </g>

  <g>
    <rect x="504" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="518" y="84" font-size="10" fill="#8C2E23" stroke="none">三　云光</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M512 272 L724 272" stroke-width="0.12"/>
      <path d="M556 268 L584 224 L656 224 L684 268 Z" stroke-width="0.3"/>
      <path d="M578 244 L662 244" stroke-width="0.1"/>
      <path d="M590 224 L590 268 M650 224 L650 268" stroke-width="0.04"/>
      <path d="M556 268 L548 271 M684 268 L692 271" stroke-width="0.06"/>
      <path d="M566 196 Q588 182 610 196 Q632 182 654 196 Q672 186 686 196" stroke-width="0.2"/>
      <path d="M556 208 Q580 194 604 208 Q628 194 652 208 Q670 198 684 208" stroke-width="0.12"/>
    </g>
    <g fill="none" stroke="#8C2E23" stroke-width="0.12">
      <path d="M604 222 L604 206 M620 220 L620 200 M636 222 L636 206"/>
      <path d="M598 214 L604 204 M614 210 L620 198 M630 214 L636 204"/>
    </g>
    <text x="618" y="100" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">其夜若有光　昼有白云</text>
    <text x="618" y="112" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">起于封中</text>
    <text x="618" y="292" text-anchor="middle" font-size="9" fill="#1B1A17" stroke="none">一夜之光</text>
    <text x="618" y="312" text-anchor="middle" font-size="7.5" fill="#6B655C" stroke="none">光在封中　不在天上</text>
  </g>
</svg>
<div style="text-align:center;font-size:11.5px;color:#6B655C;margin-top:2px;letter-spacing:.5px">
第十六回　义理三事：一石之立、一函之藏、一夜之光
</div>
</div>
"""


def a():
    return page("牒色堂", "卷二 元狩　第十六回　玉牒　五色　明堂", A_HTML, height=600, tip="三格：玉牒·五色土·明堂")


def b():
    return page("石函云", "卷二 元狩　第十六回　立石　石函　云光", B_HTML, height=600, tip="三格：立石·石函·云光")


FIGS = {"lu016-a-sanwu": a, "lu016-b-sanshi": b}

# -*- coding: utf-8 -*-
"""HW007《第七回 龍城》图"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from figlib_page import page

A_HTML = r"""
<div style="max-width:820px;margin:0 auto">
<svg viewBox="0 30 760 364" preserveAspectRatio="xMidYMid meet" style="width:760px;max-width:100%;height:364px;display:block">
  <g>
    <rect x="28" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="42" y="84" font-size="10" fill="#8C2E23" stroke="none">一　奴籍</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M44 272 L238 272" stroke-width="0.12"/>
      <path d="M92 180 L118 180 L118 262 L92 262 Z" stroke-width="0.26"/>
      <path d="M124 178 L150 178 L150 262 L124 262 Z" stroke-width="0.26"/>
      <path d="M156 180 L182 180 L182 262 L156 262 Z" stroke-width="0.26"/>
      <path d="M96 196 L114 196 M128 194 L146 194 M160 196 L178 196" stroke-width="0.1"/>
      <path d="M96 210 L114 210 M128 208 L146 208 M160 210 L178 210" stroke-width="0.1"/>
      <path d="M96 224 L114 224 M128 222 L146 222 M160 224 L178 224" stroke-width="0.1"/>
      <path d="M96 238 L114 238 M128 236 L146 236 M160 238 L178 238" stroke-width="0.07"/>
      <path d="M90 214 L184 214 M90 234 L184 234" stroke-width="0.14"/>
      <path d="M90 214 L86 208 M184 214 L188 208" stroke-width="0.06"/>
      <g stroke="#8C2E23" stroke-width="0.13">
        <path d="M158 246 L174 246 L174 258 L158 258 Z"/>
        <path d="M163 250 L169 250 M166 248 L166 254" stroke-width="0.06"/>
      </g>
      <path d="M92 262 L86 266 M182 262 L188 266" stroke-width="0.06"/>
    </g>
    <text x="141" y="100" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">名在籍　不在其家</text>
    <text x="141" y="112" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">冒姓者　从其母</text>
    <text x="141" y="292" text-anchor="middle" font-size="9" fill="#1B1A17" stroke="none">一纸奴籍</text>
    <text x="141" y="312" text-anchor="middle" font-size="7.5" fill="#6B655C" stroke="none">其始为僮　其终为侯</text>
  </g>

  <g>
    <rect x="266" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="280" y="84" font-size="10" fill="#8C2E23" stroke="none">二　鞍</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M280 272 L484 272" stroke-width="0.12"/>
      <path d="M318 248 L454 248 L450 268 L322 268 Z" stroke-width="0.28"/>
      <path d="M324 254 L448 254" stroke-width="0.06"/>
      <path d="M338 250 Q336 214 358 210 Q374 208 382 220" stroke-width="0.32"/>
      <path d="M382 220 Q396 230 410 220" stroke-width="0.28"/>
      <path d="M410 220 Q418 208 434 214 Q452 220 450 250" stroke-width="0.32"/>
      <path d="M344 220 Q350 214 358 216" stroke-width="0.1"/>
      <path d="M434 222 Q440 216 446 222" stroke-width="0.1"/>
      <path d="M380 224 L380 248 M412 224 L412 248" stroke-width="0.12"/>
      <path d="M366 232 L366 248 M426 232 L426 248" stroke-width="0.06"/>
      <path d="M356 214 L352 208 M436 218 L440 212" stroke-width="0.08"/>
    </g>
    <text x="380" y="100" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">前橋後橋　韂在其下</text>
    <text x="380" y="112" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">鞍在　則人附於馬</text>
    <text x="380" y="292" text-anchor="middle" font-size="9" fill="#1B1A17" stroke="none">一具鞍具</text>
    <text x="380" y="312" text-anchor="middle" font-size="7.5" fill="#6B655C" stroke="none">近马十年　乃能将其骑</text>
  </g>

  <g>
    <rect x="504" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="518" y="84" font-size="10" fill="#8C2E23" stroke="none">三　侯印</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M512 272 L724 272" stroke-width="0.12"/>
      <path d="M584 238 L652 238 L652 268 L584 268 Z" stroke-width="0.34"/>
      <path d="M590 244 L646 244 M590 250 L646 250" stroke-width="0.05"/>
      <path d="M611 238 L625 238" stroke-width="0.18"/>
      <path d="M600 238 Q600 222 618 222 Q636 222 636 238" stroke-width="0.3"/>
      <path d="M606 238 Q606 228 618 228 Q630 228 630 238" stroke-width="0.1"/>
      <path d="M584 256 L652 256 M618 238 L618 268" stroke-width="0.1"/>
      <path d="M592 262 L604 250 M644 263 L632 251" stroke-width="0.03"/>
      <path d="M582 268 L578 272 M654 268 L658 272" stroke-width="0.06"/>
    </g>
    <text x="618" y="100" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">瓦鈕　方寸之印</text>
    <text x="618" y="112" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">侯而未邑　食在其後</text>
    <text x="618" y="292" text-anchor="middle" font-size="9" fill="#1B1A17" stroke="none">一枚侯印</text>
    <text x="618" y="312" text-anchor="middle" font-size="7.5" fill="#6B655C" stroke="none">爵在身　邑未赐</text>
  </g>
</svg>
<div style="text-align:center;font-size:11.5px;color:#6B655C;margin-top:2px;letter-spacing:.5px">
第七回　义理三物：一纸奴籍、一具鞍具、一枚侯印
</div>
</div>
"""

B_HTML = r"""
<div style="max-width:820px;margin:0 auto">
<svg viewBox="0 30 760 364" preserveAspectRatio="xMidYMid meet" style="width:760px;max-width:100%;height:364px;display:block">
  <g>
    <rect x="28" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="42" y="84" font-size="10" fill="#8C2E23" stroke="none">一　塞</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M44 272 L238 272" stroke-width="0.12"/>
      <path d="M70 198 L100 198 L100 266 L70 266 Z" stroke-width="0.3"/>
      <path d="M182 198 L212 198 L212 266 L182 266 Z" stroke-width="0.3"/>
      <path d="M74 208 L96 208 M186 208 L208 208" stroke-width="0.06"/>
      <path d="M66 198 L216 198 L216 188 L66 188 Z" stroke-width="0.28"/>
      <path d="M96 188 L96 176 L186 176 L186 188" stroke-width="0.12"/>
      <path d="M112 176 L112 188 M132 176 L132 188 M152 176 L152 188 M172 176 L172 188" stroke-width="0.06"/>
      <path d="M100 214 L182 214 L182 266" stroke-width="0.1"/>
      <path d="M104 222 L178 222" stroke-width="0.06"/>
      <path d="M66 266 L58 270 M216 266 L224 270" stroke-width="0.08"/>
      <path d="M84 240 L84 226 M198 240 L198 226" stroke-width="0.05"/>
    </g>
    <text x="141" y="100" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">兩墩夾門　門上一樓</text>
    <text x="141" y="112" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">出此門者　八百余里</text>
    <text x="141" y="292" text-anchor="middle" font-size="9" fill="#1B1A17" stroke="none">一塞上谷</text>
    <text x="141" y="312" text-anchor="middle" font-size="7.5" fill="#6B655C" stroke="none">门在北　而功在其外</text>
  </g>

  <g>
    <rect x="266" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="280" y="84" font-size="10" fill="#8C2E23" stroke="none">二　軍簿</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M280 272 L484 272" stroke-width="0.12"/>
      <path d="M326 178 L444 178 L444 262 L326 262 Z" stroke-width="0.3"/>
      <path d="M332 186 L438 186 L438 256 L332 256" stroke-width="0.05"/>
      <path d="M332 200 L438 200 M332 216 L438 216 M332 232 L438 232 M332 248 L438 248" stroke-width="0.12"/>
      <path d="M332 208 L438 208 M332 224 L438 224 M332 240 L438 240" stroke-width="0.04"/>
      <g stroke-width="0.06">
        <path d="M352 194 L352 202 M372 194 L372 202 M392 192 L392 200 M412 194 L412 202"/>
        <path d="M352 210 L352 218 M372 210 L372 218 M392 208 L392 216 M412 210 L412 218"/>
        <path d="M352 242 L352 250 M372 242 L372 250 M392 240 L392 248 M412 242 L412 250"/>
      </g>
      <g stroke="#8C2E23" stroke-width="0.12">
        <path d="M416 226 L430 226 L430 238 L416 238 Z"/>
      </g>
      <path d="M326 178 L322 172 M444 178 L448 172" stroke-width="0.06"/>
      <path d="M326 262 L322 266 M444 262 L448 266" stroke-width="0.06"/>
    </g>
    <text x="380" y="100" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">一歲之出　皆有簿</text>
    <text x="380" y="112" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">七百與七千　同书一行</text>
    <text x="380" y="292" text-anchor="middle" font-size="9" fill="#1B1A17" stroke="none">一簿首虏</text>
    <text x="380" y="312" text-anchor="middle" font-size="7.5" fill="#6B655C" stroke="none">数可核　而战状不可核</text>
  </g>

  <g>
    <rect x="504" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="518" y="84" font-size="10" fill="#8C2E23" stroke="none">三　壇</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M512 272 L724 272" stroke-width="0.12"/>
      <path d="M566 272 L670 272 Q664 258 650 256 L586 256 Q572 258 566 272" stroke-width="0.3"/>
      <path d="M584 256 L652 256 Q646 240 634 238 L602 238 Q590 240 584 256" stroke-width="0.28"/>
      <path d="M600 238 L636 238 Q632 224 618 222 Q604 224 600 238" stroke-width="0.26"/>
      <path d="M618 222 L618 214" stroke-width="0.1"/>
      <path d="M566 272 L558 276 M670 272 L678 276" stroke-width="0.1"/>
      <path d="M576 264 L660 264 M592 248 L644 248" stroke-width="0.05"/>
      <g stroke-width="0.1">
        <path d="M684 272 L690 264 L696 272 M690 264 L690 258"/>
        <path d="M540 272 L546 265 L552 272 M546 265 L546 259"/>
      </g>
      <path d="M638 226 Q644 232 642 238" stroke-width="0.05"/>
    </g>
    <text x="618" y="100" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">三成之壇　石在其側</text>
    <text x="618" y="112" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">祭天者　其众所聚</text>
    <text x="618" y="292" text-anchor="middle" font-size="9" fill="#1B1A17" stroke="none">一坛龙城</text>
    <text x="618" y="312" text-anchor="middle" font-size="7.5" fill="#6B655C" stroke="none">非要害　而汉兵始至此</text>
  </g>
</svg>
<div style="text-align:center;font-size:11.5px;color:#6B655C;margin-top:2px;letter-spacing:.5px">
第七回　义理三事：一塞上谷、一簿首虏、一坛龙城
</div>
</div>
"""


def a():
    return page("籍鞍印", "卷一 建元　第七回　奴籍　鞍　侯印", A_HTML, height=600, tip="三格：奴籍·鞍·侯印")


def b():
    return page("塞簿壇", "卷一 建元　第七回　塞　軍簿　壇", B_HTML, height=600, tip="三格：塞·军簿·坛")


FIGS = {"lu007-a-sanwu": a, "lu007-b-sanshi": b}

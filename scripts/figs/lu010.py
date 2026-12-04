# -*- coding: utf-8 -*-
"""HW010《第十回 淮南》图"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from figlib_page import page

_S=[]
for _x in range(82,198,5):
    _S.append('<rect x="%d" y="178" width="3.4" height="72" stroke-width="0.1"/>'%_x)
SLATS="\n      ".join(_S)

A_HTML = r"""
<div style="max-width:820px;margin:0 auto">
<svg viewBox="0 30 760 364" preserveAspectRatio="xMidYMid meet" style="width:760px;max-width:100%;height:364px;display:block">
  <g>
    <rect x="28" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="42" y="84" font-size="10" fill="#8C2E23" stroke="none">一　内篇</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M44 272 L238 272" stroke-width="0.12"/>
@SLATS@
      <path d="M80 196 L200 196 L200 202 L80 202 Z" stroke-width="0.2"/>
      <path d="M80 228 L200 228 L200 234 L80 234 Z" stroke-width="0.2"/>
      <path d="M200 199 L208 199 L208 208" stroke-width="0.14"/>
      <path d="M200 231 L208 231 L208 240" stroke-width="0.14"/>
      <path d="M84 186 L84 242 M196 186 L196 242" stroke-width="0.05"/>
      <g stroke="#8C2E23" stroke-width="0.14">
        <path d="M206 186 L216 186 L216 208 L206 208 Z"/>
        <path d="M209 192 L213 192 M209 197 L213 197 M209 202 L213 202" stroke-width="0.06"/>
      </g>
    </g>
    <text x="141" y="100" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">二十一简　两编绳</text>
    <text x="141" y="112" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">书成而名　名成而疑</text>
    <text x="141" y="292" text-anchor="middle" font-size="9" fill="#1B1A17" stroke="none">一编内篇</text>
    <text x="141" y="312" text-anchor="middle" font-size="7.5" fill="#6B655C" stroke="none">其言在道　其祸在名</text>
  </g>

  <g>
    <rect x="266" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="280" y="84" font-size="10" fill="#8C2E23" stroke="none">二　削</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M280 272 L484 272" stroke-width="0.12"/>
      <path d="M330 174 L406 174 L406 258 L330 258 Z" stroke-width="0.32"/>
      <path d="M336 180 L400 180 L400 252 L336 252" stroke-width="0.06"/>
      <path d="M352 180 L352 252 M374 180 L374 252 M396 180 L396 252" stroke-width="0.1"/>
      <g stroke="#1B1A17" stroke-width="0.05">
        <path d="M340 194 L348 194 M358 192 L366 192 M380 192 L388 192"/>
        <path d="M340 206 L348 206 M358 204 L366 204 M380 204 L388 204"/>
        <path d="M340 218 L348 218 M358 216 L366 216 M380 216 L388 216"/>
        <path d="M340 242 L348 242 M358 240 L366 240 M380 240 L388 240"/>
      </g>
      <g stroke="#8C2E23" stroke-width="0.16">
        <path d="M338 186 L368 214 M368 186 L338 214"/>
        <path d="M370 186 L398 214 M398 186 L370 214"/>
      </g>
      <path d="M420 244 L448 244 L452 249 L448 254 L420 254 Z" stroke-width="0.26"/>
      <path d="M420 249 L448 249" stroke-width="0.06"/>
      <path d="M420 246 L406 246 L406 252 L420 252 Z" stroke-width="0.2"/>
      <path d="M406 249 L400 249" stroke-width="0.12"/>
      <circle cx="396" cy="249" r="4.2" stroke-width="0.18"/>
      <circle cx="396" cy="249" r="1.6" stroke-width="0.08"/>
      <path d="M330 258 L322 262 M406 258 L414 262" stroke-width="0.08"/>
    </g>
    <text x="380" y="100" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">牍上二县　朱笔削之</text>
    <text x="380" y="112" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">削者　书刀之名</text>
    <text x="380" y="292" text-anchor="middle" font-size="9" fill="#1B1A17" stroke="none">一牍削县</text>
    <text x="380" y="312" text-anchor="middle" font-size="7.5" fill="#6B655C" stroke="none">去其二县　而其心不去</text>
  </g>

  <g>
    <rect x="504" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="518" y="84" font-size="10" fill="#8C2E23" stroke="none">三　舆图</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M512 272 L724 272" stroke-width="0.12"/>
      <path d="M548 168 L692 168 L692 254 L548 254 Z" stroke-width="0.3"/>
      <path d="M552 172 L688 172 L688 250 L552 250" stroke-width="0.05"/>
      <path d="M560 214 L578 196 L596 216 L614 198 L632 220" stroke-width="0.16"/>
      <path d="M560 220 L578 202 L596 222 L614 204 L632 226" stroke-width="0.06"/>
      <path d="M568 236 Q590 228 612 238 Q634 248 660 238" stroke-width="0.18"/>
      <path d="M568 242 Q590 234 612 244 Q634 254 660 244" stroke-width="0.06"/>
      <path d="M650 196 L666 196 L666 210 L650 210 Z" stroke-width="0.18"/>
      <path d="M652 202 L664 202" stroke-width="0.05"/>
      <path d="M572 186 L584 186 L584 194 L572 194 Z" stroke-width="0.14"/>
      <path d="M604 182 L616 182 L616 190 L604 190 Z" stroke-width="0.14"/>
      <g stroke="#8C2E23" stroke-width="0.18">
        <path d="M580 206 L648 232"/>
        <path d="M648 232 L640 226 M648 232 L642 236"/>
      </g>
      <path d="M548 168 L542 162 M692 168 L698 162 M548 254 L542 260 M692 254 L698 260" stroke-width="0.06"/>
    </g>
    <text x="618" y="100" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">帛上之山川　指之可入</text>
    <text x="618" y="112" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">图在其手　而路在他人</text>
    <text x="618" y="292" text-anchor="middle" font-size="9" fill="#1B1A17" stroke="none">一图舆地</text>
    <text x="618" y="312" text-anchor="middle" font-size="7.5" fill="#6B655C" stroke="none">按图者易　行者难</text>
  </g>
</svg>
<div style="text-align:center;font-size:11.5px;color:#6B655C;margin-top:2px;letter-spacing:.5px">
第十回　义理三物：一编内篇、一牍削县、一图舆地
</div>
</div>
"""

B_HTML = r"""
<div style="max-width:820px;margin:0 auto">
<svg viewBox="0 30 760 364" preserveAspectRatio="xMidYMid meet" style="width:760px;max-width:100%;height:364px;display:block">
  <g>
    <rect x="28" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="42" y="84" font-size="10" fill="#8C2E23" stroke="none">一　城下</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M44 272 L238 272" stroke-width="0.12"/>
      <path d="M56 218 L226 218 L226 272 L56 272 Z" stroke-width="0.34"/>
      <path d="M58 211 L66 211 L66 218 M72 211 L80 211 L80 218 M86 211 L94 211 L94 218 M100 211 L108 211 L108 218 M114 211 L122 211 L122 218 M136 211 L144 211 L144 218 M150 211 L158 211 L158 218 M164 211 L172 211 L172 218 M178 211 L186 211 L186 218 M192 211 L200 211 L200 218 M206 211 L214 211 L214 218 M218 211 L225 211 L225 218" stroke-width="0.22"/>
      <path d="M128 236 L158 236 L158 272 L128 272 Z" stroke-width="0.24"/>
      <path d="M126 236 L160 236" stroke-width="0.14"/>
      <path d="M128 236 L128 272 M158 236 L158 272" stroke-width="0.1"/>
      <path d="M134 258 L150 258 L150 268 L134 268 Z" stroke-width="0.22"/>
      <path d="M137 262 L147 262" stroke-width="0.06"/>
      <path d="M56 272 L48 275 M226 272 L234 275" stroke-width="0.06"/>
    </g>
    <text x="141" y="100" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">城有垛　门有牍</text>
    <text x="141" y="112" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">上书者　以小搏大</text>
    <text x="141" y="292" text-anchor="middle" font-size="9" fill="#1B1A17" stroke="none">一阙上书</text>
    <text x="141" y="312" text-anchor="middle" font-size="7.5" fill="#6B655C" stroke="none">讼者非其冤　是其生</text>
  </g>

  <g>
    <rect x="266" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="280" y="84" font-size="10" fill="#8C2E23" stroke="none">二　户下</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M280 272 L484 272" stroke-width="0.12"/>
      <path d="M336 176 L424 176 L424 268 L336 268 Z" stroke-width="0.3"/>
      <path d="M341 181 L419 181 L419 264 L341 264" stroke-width="0.05"/>
      <path d="M341 181 L377 181 L377 264 L341 264 Z" stroke-width="0.24"/>
      <path d="M355 190 L355 256" stroke-width="0.05"/>
      <circle cx="365" cy="222" r="3.6" stroke-width="0.1"/>
      <path d="M419 181 L419 264 L389 250 L389 196 Z" stroke-width="0.24"/>
      <circle cx="419" cy="184" r="2.6" stroke-width="0.1"/>
      <circle cx="419" cy="261" r="2.6" stroke-width="0.1"/>
      <path d="M341 264 L419 264" stroke-width="0.1"/>
      <path d="M430 250 L472 250 L470 262 L432 262 Z" stroke-width="0.26"/>
      <path d="M436 262 L434 268 M466 262 L468 268" stroke-width="0.14"/>
      <path d="M446 240 L460 240 L460 250 L446 250 Z" stroke-width="0.2"/>
      <g stroke="#8C2E23" stroke-width="0.12">
        <path d="M449 243 L457 243 L457 247 L449 247 Z"/>
      </g>
      <path d="M336 268 L328 271 M424 268 L432 271" stroke-width="0.06"/>
    </g>
    <text x="380" y="100" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">户半开　枢在内</text>
    <text x="380" y="112" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">坐此者　进亦此　退亦此</text>
    <text x="380" y="292" text-anchor="middle" font-size="9" fill="#1B1A17" stroke="none">一户之下</text>
    <text x="380" y="312" text-anchor="middle" font-size="7.5" fill="#6B655C" stroke="none">兵未动　而其谋已尽</text>
  </g>

  <g>
    <rect x="504" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="518" y="84" font-size="10" fill="#8C2E23" stroke="none">三　中秘</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M512 272 L724 272" stroke-width="0.12"/>
      <path d="M556 200 L682 200 L682 264 L556 264 Z" stroke-width="0.32"/>
      <path d="M552 190 L686 190 L686 202 L552 202 Z" stroke-width="0.28"/>
      <path d="M556 208 L682 208" stroke-width="0.07"/>
      <path d="M572 202 L572 264 M666 202 L666 264" stroke-width="0.1"/>
      <path d="M556 264 L548 268 M682 264 L690 268" stroke-width="0.08"/>
      <g stroke="#8C2E23" stroke-width="0.14">
        <path d="M600 194 L638 194 L638 204 L600 204 Z"/>
        <path d="M604 199 L634 199" stroke-width="0.06"/>
        <path d="M610 232 L628 232 L628 252 L610 252 Z"/>
        <path d="M614 238 L624 238 M614 244 L624 244" stroke-width="0.06"/>
      </g>
      <path d="M560 214 L560 236 M560 214 L564 214 M560 236 L564 236" stroke-width="0.1"/>
      <path d="M678 214 L678 236" stroke-width="0.1"/>
    </g>
    <text x="618" y="100" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">箧封而藏之　不入于罪</text>
    <text x="618" y="112" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">国除　而书不除</text>
    <text x="618" y="292" text-anchor="middle" font-size="9" fill="#1B1A17" stroke="none">一书入秘</text>
    <text x="618" y="312" text-anchor="middle" font-size="7.5" fill="#6B655C" stroke="none">除国者一诏　除书者无诏</text>
  </g>
</svg>
<div style="text-align:center;font-size:11.5px;color:#6B655C;margin-top:2px;letter-spacing:.5px">
第十回　义理三事：一阙上书、一户之下、一书入秘
</div>
</div>
"""


def a():
    return page("内篇削圖", "卷二 元朔　第十回　内篇　削县　舆图", A_HTML.replace("@SLATS@", SLATS), height=600, tip="三格：内篇·削县·舆图")


def b():
    return page("城户秘", "卷二 元朔　第十回　城下　户下　中秘", B_HTML, height=600, tip="三格：城下·户下·中秘")


FIGS = {"lu010-a-sanwu": a, "lu010-b-sanshi": b}

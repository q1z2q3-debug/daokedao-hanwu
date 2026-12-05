# -*- coding: utf-8 -*-
"""HW021《第二十一回 貳師》图"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from figlib_page import page

A_HTML = r"""
<div style="max-width:820px;margin:0 auto">
<svg viewBox="0 30 760 364" preserveAspectRatio="xMidYMid meet" style="width:760px;max-width:100%;height:auto;display:block">
  <g>
    <rect x="28" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="42" y="84" font-size="10" fill="#8C2E23" stroke="none">一　宛</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.4">
      <path d="M44 272 L74 272" stroke-width="0.16"/>
      <path d="M76 272 L76 178 L176 178 L176 272" stroke-width="0.7"/>
      <path d="M78 188 L174 188" stroke-width="0.24"/>
      <path d="M78 208 L174 208 M78 228 L174 228" stroke-width="0.12"/>
      <g stroke-width="0.4">
        <path d="M76 178 L76 169 L86 169 L86 178"/>
        <path d="M91 178 L91 169 L101 169 L101 178"/>
        <path d="M106 178 L106 169 L116 169 L116 178"/>
        <path d="M121 178 L121 169 L131 169 L131 178"/>
        <path d="M136 178 L136 169 L146 169 L146 178"/>
        <path d="M151 178 L151 169 L161 169 L161 178"/>
        <path d="M166 178 L166 169 L176 169 L176 178"/>
      </g>
      <path d="M118 272 L118 246 A16 16 0 0 1 150 246 L150 272" stroke-width="0.6"/>
      <path d="M134 272 L134 248" stroke-width="0.22"/>
      <path d="M176 250 L240 250 M176 268 L240 268 M240 250 L240 268" stroke-width="0.5"/>
      <g stroke-width="0.22">
        <path d="M196 259 L186 253 M196 259 L186 265"/>
        <path d="M214 259 L204 253 M214 259 L204 265"/>
        <path d="M232 259 L222 253 M232 259 L222 265"/>
      </g>
      <path d="M170 252 L176 252 M170 266 L176 266" stroke-width="0.24"/>
      <path d="M78 176 L78 172 M110 176 L110 172 M142 176 L142 172" stroke-width="0.1"/>
    </g>
    <text x="141" y="100" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">宛王城中无井</text>
    <text x="141" y="112" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">皆汲城外流水</text>
    <text x="141" y="292" text-anchor="middle" font-size="9" fill="#1B1A17" stroke="none">一城之水</text>
    <text x="141" y="312" text-anchor="middle" font-size="7.5" fill="#6B655C" stroke="none">城者非其城　是其水</text>
  </g>

  <g>
    <rect x="266" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="280" y="84" font-size="10" fill="#8C2E23" stroke="none">二　金</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.4">
      <path d="M280 272 L484 272" stroke-width="0.16"/>
      <path d="M304 268 L452 268 L452 232 L304 232 Z" stroke-width="0.7"/>
      <path d="M300 232 L456 232 L456 222 L300 222 Z" stroke-width="0.55"/>
      <path d="M300 222 L456 222" stroke-width="0.3"/>
      <path d="M304 244 L452 244" stroke-width="0.18"/>
      <g stroke-width="0.45">
        <circle cx="346" cy="204" r="15"/>
        <circle cx="346" cy="204" r="9" stroke-width="0.18"/>
        <circle cx="392" cy="204" r="15"/>
        <circle cx="392" cy="204" r="9" stroke-width="0.18"/>
      </g>
      <path d="M330 204 L362 204 M376 204 L408 204" stroke-width="0.12"/>
      <path d="M346 219 L346 222 M392 219 L392 222" stroke-width="0.3"/>
      <rect x="428" y="224" width="13" height="44" fill="#8C2E23" opacity="0.85" stroke="none"/>
      <path d="M428 224 L441 224 M428 268 L441 268" stroke="#8C2E23" stroke-width="0.2"/>
    </g>
    <text x="380" y="100" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">持千金及金马</text>
    <text x="380" y="112" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">以请贰师城善马</text>
    <text x="380" y="292" text-anchor="middle" font-size="9" fill="#1B1A17" stroke="none">一币之轻</text>
    <text x="380" y="312" text-anchor="middle" font-size="7.5" fill="#6B655C" stroke="none">币至而马不出　则币为轻</text>
  </g>

  <g>
    <rect x="504" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="518" y="84" font-size="10" fill="#8C2E23" stroke="none">三　斷</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.4">
      <path d="M520 272 L732 272" stroke-width="0.16"/>
      <path d="M522 230 L730 230 M522 258 L730 258" stroke-width="0.6"/>
      <path d="M522 230 L522 258 M730 230 L730 258" stroke-width="0.3"/>
      <g stroke-width="0.24">
        <path d="M532 244 L546 236 M532 244 L546 252"/>
        <path d="M552 244 L566 236 M552 244 L566 252"/>
        <path d="M572 244 L586 236 M572 244 L586 252"/>
      </g>
      <rect x="598" y="226" width="20" height="34" fill="#3B3630" opacity="0.3" stroke="#1B1A17" stroke-width="0.55"/>
      <path d="M594 222 L594 262 M622 222 L622 262" stroke-width="0.34"/>
      <path d="M590 222 L626 222" stroke-width="0.34"/>
      <g stroke-width="0.26">
        <path d="M598 240 L618 236 M598 252 L618 248"/>
      </g>
      <g stroke-width="0.2">
        <path d="M638 240 L654 237 M662 246 L676 243 M684 239 L698 242 M706 246 L718 241"/>
        <path d="M640 251 L652 253 M664 249 L674 252"/>
      </g>
      <path d="M522 268 L730 268" stroke-width="0.12"/>
    </g>
    <text x="618" y="100" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">决其水源　移之</text>
    <text x="618" y="112" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">则宛固已忧困</text>
    <text x="618" y="292" text-anchor="middle" font-size="9" fill="#1B1A17" stroke="none">一渠之断</text>
    <text x="618" y="312" text-anchor="middle" font-size="7.5" fill="#6B655C" stroke="none">断水者非攻　是其不待攻</text>
  </g>
</svg>
</div>
"""

B_HTML = r"""
<div style="max-width:820px;margin:0 auto">
<svg viewBox="0 30 760 364" preserveAspectRatio="xMidYMid meet" style="width:760px;max-width:100%;height:auto;display:block">
  <g>
    <rect x="28" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="42" y="84" font-size="10" fill="#8C2E23" stroke="none">一　印</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.4">
      <path d="M44 272 L238 272" stroke-width="0.16"/>
      <path d="M104 266 L156 266 L156 236 L104 236 Z" stroke-width="0.7"/>
      <path d="M100 236 L160 236 L160 228 L100 228 Z" stroke-width="0.55"/>
      <path d="M118 228 L118 216 L142 216 L142 228" stroke-width="0.6"/>
      <path d="M100 246 L160 246" stroke-width="0.14"/>
      <rect x="178" y="242" width="30" height="23" fill="#8C2E23" opacity="0.85" stroke="none"/>
      <path d="M182 248 L202 248 M182 254 L196 254 M182 260 L204 260" stroke="#F7F4EE" stroke-width="0.3"/>
      <path d="M104 266 L96 270 M156 266 L164 270" stroke-width="0.14"/>
    </g>
    <text x="141" y="100" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">封广利为海西侯</text>
    <text x="141" y="112" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">赵弟为新畤侯</text>
    <text x="141" y="292" text-anchor="middle" font-size="9" fill="#1B1A17" stroke="none">一印之侯</text>
    <text x="141" y="312" text-anchor="middle" font-size="7.5" fill="#6B655C" stroke="none">赏者非其功　是其名</text>
  </g>

  <g>
    <rect x="266" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="280" y="84" font-size="10" fill="#8C2E23" stroke="none">二　節</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.4">
      <path d="M280 272 L484 272" stroke-width="0.16"/>
      <path d="M376 176 L376 258 M384 176 L384 258" stroke-width="0.6"/>
      <path d="M372 258 L388 258 L388 268 L372 268 Z" stroke-width="0.5"/>
      <path d="M372 176 L388 176" stroke-width="0.4"/>
      <path d="M380 176 L380 160" stroke-width="0.5"/>
      <circle cx="380" cy="153" r="7" stroke-width="0.45"/>
      <g stroke-width="0.28">
        <path d="M371 180 C366 194 363 206 364 218"/>
        <path d="M374 180 C373 196 371 208 370 224"/>
        <path d="M377 180 C377 198 376 212 375 228"/>
        <path d="M381 180 C380 200 380 214 379 230"/>
        <path d="M385 180 C385 198 385 212 384 226"/>
        <path d="M388 180 C390 196 391 208 390 220"/>
        <path d="M391 180 C394 194 396 206 396 216"/>
      </g>
      <g stroke-width="0.18">
        <path d="M364 218 L361 229 M370 224 L368 235 M375 228 L374 240"/>
        <path d="M379 230 L378 242 M384 226 L386 238 M390 220 L393 231 M396 216 L400 226"/>
      </g>
      <path d="M376 206 L384 206 M376 230 L384 230" stroke-width="0.16"/>
    </g>
    <text x="380" y="100" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">发使十余辈至宛西</text>
    <text x="380" y="112" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">风览以伐宛之威德</text>
    <text x="380" y="292" text-anchor="middle" font-size="9" fill="#1B1A17" stroke="none">一节之远</text>
    <text x="380" y="312" text-anchor="middle" font-size="7.5" fill="#6B655C" stroke="none">节者不持兵　而兵在其后</text>
  </g>

  <g>
    <rect x="504" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="518" y="84" font-size="10" fill="#8C2E23" stroke="none">三　亭</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.4">
      <path d="M520 272 L732 272" stroke-width="0.16"/>
      <path d="M536 272 L636 272 L636 262 L536 262 Z" stroke-width="0.55"/>
      <path d="M548 262 L548 226 M624 262 L624 226" stroke-width="0.55"/>
      <path d="M548 226 L624 226" stroke-width="0.3"/>
      <path d="M526 226 L646 226 L600 200 L572 200 Z" stroke-width="0.7"/>
      <path d="M526 226 L646 226" stroke-width="0.4"/>
      <path d="M536 232 L636 232" stroke-width="0.12"/>
      <path d="M572 200 L600 200" stroke-width="0.35"/>
      <path d="M586 200 L586 188" stroke-width="0.28"/>
      <g stroke-width="0.2">
        <path d="M560 262 L560 240 M612 262 L612 240"/>
      </g>
      <path d="M648 272 L728 272" stroke-width="0.1"/>
    </g>
    <text x="618" y="100" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">西至盐水　往往有亭</text>
    <text x="618" y="112" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">仑头有田卒数百人</text>
    <text x="618" y="292" text-anchor="middle" font-size="9" fill="#1B1A17" stroke="none">一亭之守</text>
    <text x="618" y="312" text-anchor="middle" font-size="7.5" fill="#6B655C" stroke="none">兵之所至　吏随之</text>
  </g>
</svg>
</div>
"""

def a():
    return page("一城之水", "宛·金·斷", A_HTML, height=600, tip="第二十一回 图一：宛城汲外水，金马为币，决源断流")

def b():
    return page("一印之侯", "印·節·亭", B_HTML, height=600, tip="第二十一回 图二：侯印出赏，汉节致远，边亭置吏")

FIGS = {"lu021-a-sanwu": a, "lu021-b-sanshi": b}

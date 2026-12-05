# -*- coding: utf-8 -*-
"""HW023《第二十三回 據》图"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from figlib_page import page

HEAD = '<div style="max-width:820px;margin:0 auto">\n<svg viewBox="0 30 760 364" preserveAspectRatio="xMidYMid meet" style="width:760px;max-width:100%;height:auto;display:block">\n'

A_HTML = HEAD + r"""
  <g>
    <rect x="28" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="42" y="84" font-size="10" fill="#8C2E23" stroke="none">一　嗣</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.4">
      <path d="M44 272 L238 272" stroke-width="0.16"/>
      <path d="M96 272 L186 272 L186 258 L96 258 Z" stroke-width="0.6"/>
      <path d="M102 258 L180 258 L180 246 L102 246 Z" stroke-width="0.65"/>
      <path d="M110 246 L110 198 L172 198 L172 246" stroke-width="0.7"/>
      <path d="M116 204 L166 204" stroke-width="0.18"/>
      <path d="M110 216 L94 216 L94 246" stroke-width="0.55"/>
      <path d="M172 216 L188 216 L188 246" stroke-width="0.55"/>
      <path d="M94 246 L102 246 M180 246 L188 246" stroke-width="0.3"/>
      <path d="M96 264 L186 264" stroke-width="0.12"/>
    </g>
    <text x="141" y="100" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">太子既死　嗣位空</text>
    <text x="141" y="112" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">空者非无人　是无名</text>
    <text x="141" y="292" text-anchor="middle" font-size="9" fill="#1B1A17" stroke="none">一席之空</text>
    <text x="141" y="312" text-anchor="middle" font-size="7.5" fill="#6B655C" stroke="none">位空一日　天下之望一日不定</text>
  </g>

  <g>
    <rect x="266" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="280" y="84" font-size="10" fill="#8C2E23" stroke="none">二　約</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.4">
      <path d="M280 272 L484 272" stroke-width="0.16"/>
      <path d="M312 210 L360 210 L360 230 L354 230 L360 240 L354 240 L360 250 L354 250 L360 260 L360 268 L312 268 Z" stroke-width="0.7"/>
      <path d="M368 218 L368 226 L374 226 L368 236 L374 236 L368 246 L374 246 L368 256 L368 268 L416 268 L416 218 Z" stroke-width="0.7"/>
      <g stroke-width="0.14">
        <path d="M320 228 L352 228 M320 242 L352 242 M320 256 L352 256"/>
        <path d="M376 236 L408 236 M376 250 L408 250"/>
      </g>
      <path d="M336 212 L336 268" stroke-width="0.3"/>
      <path d="M392 220 L392 268" stroke-width="0.3"/>
      <rect x="384" y="222" width="12" height="16" fill="#8C2E23" opacity="0.82" stroke="none"/>
      <path d="M428 268 L452 268" stroke-width="0.12"/>
    </g>
    <text x="380" y="100" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">愿君侯早请昌邑王</text>
    <text x="380" y="112" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">为太子　屈氂许之</text>
    <text x="380" y="292" text-anchor="middle" font-size="9" fill="#1B1A17" stroke="none">一约之私</text>
    <text x="380" y="312" text-anchor="middle" font-size="7.5" fill="#6B655C" stroke="none">一辞而许　即为相应</text>
  </g>

  <g>
    <rect x="504" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="518" y="84" font-size="10" fill="#8C2E23" stroke="none">三　降</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.4">
      <path d="M520 272 L732 272" stroke-width="0.16"/>
      <path d="M606 174 L648 264" stroke-width="0.7"/>
      <path d="M606 174 L600 170" stroke-width="0.5"/>
      <path d="M616 196 L710 232 L700 268 L648 264 Z" stroke-width="0.8"/>
      <path d="M616 196 L700 268" stroke-width="0.12"/>
      <path d="M664 214 L656 266" stroke-width="0.14"/>
      <path d="M688 224 L682 267" stroke-width="0.12"/>
      <g stroke-width="0.2">
        <path d="M712 268 C722 264 730 268 738 264"/>
      </g>
    </g>
    <text x="618" y="100" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">闻其家以巫蛊族灭</text>
    <text x="618" y="112" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">深入要功　兵败遂降</text>
    <text x="618" y="292" text-anchor="middle" font-size="9" fill="#1B1A17" stroke="none">一旗之偃</text>
    <text x="618" y="312" text-anchor="middle" font-size="7.5" fill="#6B655C" stroke="none">降者非其一人　其众数万</text>
  </g>
</svg>
</div>
"""

B_HTML = HEAD + r"""
  <g>
    <rect x="28" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="42" y="84" font-size="10" fill="#8C2E23" stroke="none">一　封</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.4">
      <path d="M44 272 L238 272" stroke-width="0.16"/>
      <path d="M92 264 L192 264 L192 230 L92 230 Z" stroke-width="0.7"/>
      <path d="M92 240 L192 240" stroke-width="0.14"/>
      <path d="M120 230 L120 264 M164 230 L164 264" stroke-width="0.28"/>
      <path d="M108 234 L176 260 M176 234 L108 260" stroke-width="0.22"/>
      <path d="M120 230 C120 220 164 220 164 230" stroke-width="0.3"/>
      <rect x="132" y="222" width="22" height="18" fill="#A8843C" opacity="0.55" stroke-width="0.35"/>
      <rect x="138" y="226" width="10" height="10" fill="#8C2E23" opacity="0.9" stroke="none"/>
      <path d="M92 264 L84 272 M192 264 L200 272" stroke-width="0.12"/>
    </g>
    <text x="141" y="100" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">燕王旦上书求入宿卫</text>
    <text x="141" y="112" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">上怒　斩其使者于长安</text>
    <text x="141" y="292" text-anchor="middle" font-size="9" fill="#1B1A17" stroke="none">一封之书</text>
    <text x="141" y="312" text-anchor="middle" font-size="7.5" fill="#6B655C" stroke="none">斩使者者　斩其书也</text>
  </g>

  <g>
    <rect x="266" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="280" y="84" font-size="10" fill="#8C2E23" stroke="none">二　車</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.4">
      <path d="M280 272 L484 272" stroke-width="0.16"/>
      <path d="M322 240 L404 240 L404 210 L322 210 Z" stroke-width="0.7"/>
      <path d="M322 210 L404 210" stroke-width="0.35"/>
      <path d="M330 218 L396 218" stroke-width="0.12"/>
      <path d="M322 232 L404 232" stroke-width="0.14"/>
      <g stroke-width="0.6">
        <circle cx="340" cy="256" r="15"/>
        <circle cx="340" cy="256" r="4" stroke-width="0.2"/>
        <circle cx="392" cy="256" r="15"/>
        <circle cx="392" cy="256" r="4" stroke-width="0.2"/>
      </g>
      <path d="M340 241 L340 240 M392 241 L392 240" stroke-width="0.3"/>
      <path d="M322 240 L286 252" stroke-width="0.5"/>
      <path d="M322 246 L288 258" stroke-width="0.4"/>
      <path d="M284 250 L288 260" stroke-width="0.35"/>
      <path d="M404 240 L414 240" stroke-width="0.2"/>
    </g>
    <text x="380" y="100" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">载屈氂厨车以徇</text>
    <text x="380" y="112" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">要斩东市　妻子枭首</text>
    <text x="380" y="292" text-anchor="middle" font-size="9" fill="#1B1A17" stroke="none">一车之徇</text>
    <text x="380" y="312" text-anchor="middle" font-size="7.5" fill="#6B655C" stroke="none">刑于市者　刑其名</text>
  </g>

  <g>
    <rect x="504" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="518" y="84" font-size="10" fill="#8C2E23" stroke="none">三　社</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.4">
      <path d="M520 272 L732 272" stroke-width="0.16"/>
      <path d="M546 272 L690 272 L690 262 L546 262 Z" stroke-width="0.6"/>
      <path d="M556 262 L680 262 L680 252 L556 252 Z" stroke-width="0.55"/>
      <path d="M566 252 L670 252 L670 242 L566 242 Z" stroke-width="0.5"/>
      <path d="M588 242 L588 198 L602 198 L602 242" stroke-width="0.65"/>
      <path d="M590 208 L600 208 M590 220 L600 220 M590 232 L600 232" stroke-width="0.12"/>
      <path d="M588 198 L602 198" stroke-width="0.4"/>
      <path d="M643 208 L671 208" stroke-width="0.6"/>
      <path d="M645 208 L645 214 C645 230 669 230 669 214 L669 208" stroke-width="0.65"/>
      <path d="M649 208 L649 199 M665 208 L665 199" stroke-width="0.4"/>
      <path d="M646 199 L652 199 M662 199 L668 199" stroke-width="0.4"/>
      <path d="M650 228 L648 240 M657 230 L657 242 M664 228 L666 240" stroke-width="0.45"/>
      <path d="M642 242 L672 242" stroke-width="0.14"/>
      <path d="M556 268 L680 268" stroke-width="0.1"/>
    </g>
    <text x="618" y="100" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">后为单于所杀</text>
    <text x="618" y="112" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">以祠社</text>
    <text x="618" y="292" text-anchor="middle" font-size="9" fill="#1B1A17" stroke="none">一祠之杀</text>
    <text x="618" y="312" text-anchor="middle" font-size="7.5" fill="#6B655C" stroke="none">杀降将以祠　史不书其状</text>
  </g>
</svg>
</div>
"""

def a():
    return page("一席之空", "嗣·約·降", A_HTML, height=600, tip="第二十三回 图一：空位待嗣，剖符为约，旗偃而降")

def b():
    return page("一封之书", "封·車·社", B_HTML, height=600, tip="第二十三回 图二：封检上书，厨车徇市，社前杀降")

FIGS = {"lu023-a-sanwu": a, "lu023-b-sanshi": b}

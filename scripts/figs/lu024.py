# -*- coding: utf-8 -*-
"""HW024《第二十四回 望思》图"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from figlib_page import page

HEAD = '<div style="max-width:820px;margin:0 auto">\n<svg viewBox="0 30 760 364" preserveAspectRatio="xMidYMid meet" style="width:760px;max-width:100%;height:auto;display:block">\n'

A_HTML = HEAD + r"""
  <g>
    <rect x="28" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="42" y="84" font-size="10" fill="#8C2E23" stroke="none">一　宫</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.4">
      <path d="M44 272 L238 272" stroke-width="0.16"/>
      <path d="M92 272 L92 200 L116 200 L116 272" stroke-width="0.7"/>
      <path d="M166 272 L166 200 L190 200 L190 272" stroke-width="0.7"/>
      <path d="M84 200 L124 200 L124 192 L84 192 Z" stroke-width="0.6"/>
      <path d="M158 200 L198 200 L198 192 L158 192 Z" stroke-width="0.6"/>
      <path d="M88 192 L120 192 L120 184 L88 184 Z" stroke-width="0.4"/>
      <path d="M162 192 L194 192 L194 184 L162 184 Z" stroke-width="0.4"/>
      <path d="M116 272 L116 206 L166 206 L166 272" stroke-width="0.55"/>
      <path d="M116 214 L166 214" stroke-width="0.45"/>
      <path d="M122 224 L160 224 M122 234 L160 234" stroke-width="0.14"/>
      <path d="M141 214 L141 272" stroke-width="0.3"/>
    </g>
    <text x="141" y="100" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">思子宫　作而不居</text>
    <text x="141" y="112" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">宫成　而其人不在</text>
    <text x="141" y="292" text-anchor="middle" font-size="9" fill="#1B1A17" stroke="none">一宫之思</text>
    <text x="141" y="312" text-anchor="middle" font-size="7.5" fill="#6B655C" stroke="none">作宫者上　居者无人</text>
  </g>

  <g>
    <rect x="266" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="280" y="84" font-size="10" fill="#8C2E23" stroke="none">二　门</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.4">
      <path d="M280 272 L484 272" stroke-width="0.16"/>
      <path d="M330 272 L330 204 L380 204 L380 272" stroke-width="0.65"/>
      <path d="M380 272 L380 204 L430 204 L430 272" stroke-width="0.65"/>
      <path d="M324 204 L436 204 L436 196 L324 196 Z" stroke-width="0.7"/>
      <path d="M344 240 L416 240" stroke-width="0.85"/>
      <path d="M344 232 L346 232 L346 248 L344 248 Z" stroke-width="0.5"/>
      <path d="M414 232 L416 232 L416 248 L414 248 Z" stroke-width="0.5"/>
      <path d="M374 232 L386 232 L386 250 L374 250 Z" stroke-width="0.55"/>
      <path d="M377 250 L377 256 L383 256 L383 250" stroke-width="0.4"/>
      <path d="M448 272 L448 234 L482 234" stroke-width="0.5"/>
      <path d="M482 272 L482 234" stroke-width="0.5"/>
      <path d="M452 240 L478 240 L478 266 L452 266 Z" stroke-width="0.5"/>
      <path d="M458 248 L470 248 M458 256 L470 256" stroke-width="0.14"/>
      <path d="M458 240 L456 234 M470 240 L472 234" stroke-width="0.28"/>
    </g>
    <text x="380" y="100" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">使者夜至　闭门不纳</text>
    <text x="380" y="112" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">一木之阖　抗天子之诏</text>
    <text x="380" y="292" text-anchor="middle" font-size="9" fill="#1B1A17" stroke="none">一门之闭</text>
    <text x="380" y="312" text-anchor="middle" font-size="7.5" fill="#6B655C" stroke="none">门外持诏　门内有人在</text>
  </g>

  <g>
    <rect x="504" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="518" y="84" font-size="10" fill="#8C2E23" stroke="none">三　印</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.4">
      <path d="M516 272 L712 272" stroke-width="0.16"/>
      <path d="M586 200 L650 200 L650 258 L586 258 Z" stroke-width="0.75"/>
      <path d="M604 200 L604 184 Q618 172 632 184 L632 200" stroke-width="0.6"/>
      <path d="M598 190 L638 190" stroke-width="0.2"/>
      <path d="M586 214 L650 214 M586 228 L650 228 M586 242 L650 242" stroke-width="0.14"/>
      <path d="M618 214 L618 258" stroke-width="0.18"/>
      <path d="M662 240 L712 240 L712 264 L662 264 Z" stroke-width="0.3" stroke-dasharray="2 2"/>
      <path d="M670 248 L704 248 M670 256 L704 256" stroke-width="0.12" stroke-dasharray="2 2"/>
    </g>
    <text x="618" y="100" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">田千秋为丞相　封富民侯</text>
    <text x="618" y="112" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">一言取相　于事无所建明</text>
    <text x="618" y="292" text-anchor="middle" font-size="9" fill="#1B1A17" stroke="none">一印之默</text>
    <text x="618" y="312" text-anchor="middle" font-size="7.5" fill="#6B655C" stroke="none">相在印在　而事归尚书</text>
  </g>
</svg>
</div>
"""

B_HTML = HEAD + r"""
  <g>
    <rect x="28" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="42" y="84" font-size="10" fill="#8C2E23" stroke="none">一　台</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.4">
      <path d="M44 274 L238 274" stroke-width="0.16"/>
      <path d="M96 274 L96 248 L186 248 L186 274" stroke-width="0.65"/>
      <path d="M104 248 L104 224 L178 224 L178 248" stroke-width="0.65"/>
      <path d="M112 224 L112 204 L170 204 L170 224" stroke-width="0.65"/>
      <path d="M112 214 L170 214" stroke-width="0.14"/>
      <path d="M104 236 L178 236 M96 260 L186 260" stroke-width="0.14"/>
      <path d="M116 204 L116 186" stroke-width="0.6"/>
      <path d="M166 204 L166 186" stroke-width="0.6"/>
      <path d="M110 186 L172 186" stroke-width="0.8"/>
      <path d="M112 194 L170 194" stroke-width="0.25"/>
      <path d="M132 204 L132 196 M150 204 L150 196" stroke-width="0.2"/>
    </g>
    <text x="141" y="100" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">归来望思之台　在湖</text>
    <text x="141" y="112" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">台高而无所望</text>
    <text x="141" y="292" text-anchor="middle" font-size="9" fill="#1B1A17" stroke="none">一台之望</text>
    <text x="141" y="312" text-anchor="middle" font-size="7.5" fill="#6B655C" stroke="none">台成而人不归　望者为虚</text>
  </g>

  <g>
    <rect x="266" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="280" y="84" font-size="10" fill="#8C2E23" stroke="none">二　狱</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.4">
      <path d="M280 274 L484 274" stroke-width="0.16"/>
      <path d="M316 274 L316 190 L448 190 L448 274" stroke-width="0.75"/>
      <path d="M310 190 L454 190" stroke-width="0.85"/>
      <path d="M316 198 L448 198" stroke-width="0.2"/>
      <path d="M374 274 L374 228 L408 228 L408 274" stroke-width="0.6"/>
      <path d="M374 236 L408 236" stroke-width="0.4"/>
      <path d="M391 236 L391 274" stroke-width="0.3"/>
      <path d="M336 208 L364 208 L364 226 L336 226 Z" stroke-width="0.55"/>
      <path d="M343 208 L343 226 M350 208 L350 226 M357 208 L357 226" stroke-width="0.25"/>
      <path d="M316 266 L448 266" stroke-width="0.12"/>
    </g>
    <text x="380" y="100" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">郡邸狱　皇曾孙在焉</text>
    <text x="380" y="112" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">墙高窗小　而不为人所望</text>
    <text x="380" y="292" text-anchor="middle" font-size="9" fill="#1B1A17" stroke="none">一室之暗</text>
    <text x="380" y="312" text-anchor="middle" font-size="7.5" fill="#6B655C" stroke="none">生其中者　不知其在狱</text>
  </g>

  <g>
    <rect x="504" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="518" y="84" font-size="10" fill="#8C2E23" stroke="none">三　田</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.4">
      <path d="M516 274 L712 274" stroke-width="0.16"/>
      <path d="M528 246 L706 246" stroke-width="0.55"/>
      <path d="M548 252 L578 252" stroke-width="0.14"/>
      <path d="M630 252 L690 252" stroke-width="0.14"/>
      <path d="M576 246 L582 268 L616 268 L622 246" stroke-width="0.8"/>
      <path d="M582 268 L616 268" stroke-width="0.35"/>
      <path d="M556 246 L548 254 M566 246 L558 254 M666 246 L658 254 M680 246 L672 254" stroke-width="0.18"/>
      <path d="M582 258 L616 258" stroke-width="0.14"/>
      <path d="M676 236 L700 208" stroke-width="0.7"/>
      <path d="M666 244 L682 244 L686 252 L662 252 Z" stroke-width="0.5"/>
    </g>
    <text x="618" y="100" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">赵过为搜粟都尉　教民代田</text>
    <text x="618" y="112" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">一亩三圳　岁代处</text>
    <text x="618" y="292" text-anchor="middle" font-size="9" fill="#1B1A17" stroke="none">一亩之代</text>
    <text x="618" y="312" text-anchor="middle" font-size="7.5" fill="#6B655C" stroke="none">沟深广各一尺　岁易其处</text>
  </g>
</svg>
</div>
"""


def a():
    return page("一宫之思", "宫·门·印", A_HTML, height=600, tip="第二十四回 图一：思宫不居，闭门拒诏，相印之默")

def b():
    return page("一台之望", "台·狱·田", B_HTML, height=600, tip="第二十四回 图二：望思之台，狱室之暗，代田之利")

FIGS = {"lu024-a-sanwu": a, "lu024-b-sanshi": b}

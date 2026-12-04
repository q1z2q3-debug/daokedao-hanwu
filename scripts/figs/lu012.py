# -*- coding: utf-8 -*-
"""HW012《第十二回 渾邪》图"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from figlib_page import page

A_HTML = r"""
<div style="max-width:820px;margin:0 auto">
<svg viewBox="0 30 760 364" preserveAspectRatio="xMidYMid meet" style="width:760px;max-width:100%;height:364px;display:block">
  <g>
    <rect x="28" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="42" y="84" font-size="10" fill="#8C2E23" stroke="none">一　焉支</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M44 272 L238 272" stroke-width="0.12"/>
      <path d="M52 272 L92 190 L132 272" stroke-width="0.32"/>
      <path d="M92 190 L104 214 L98 220 L92 194" stroke-width="0.06"/>
      <path d="M112 272 L156 200 L204 272" stroke-width="0.32"/>
      <path d="M156 200 L168 226 L160 232" stroke-width="0.06"/>
      <path d="M66 240 L78 240 M80 224 L92 224 M104 248 L118 248 M120 232 L132 232" stroke-width="0.05"/>
      <path d="M94 196 L104 232 M96 202 L88 238 M158 206 L148 240 M160 212 L170 244" stroke-width="0.05"/>
      <g stroke="#8C2E23" stroke-width="0.16">
        <path d="M48 266 Q76 240 96 218 Q124 226 156 228 Q196 240 230 266"/>
      </g>
      <path d="M52 272 L44 275 M204 272 L212 275" stroke-width="0.06"/>
    </g>
    <text x="141" y="100" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">山有口　道出其間</text>
    <text x="141" y="112" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">失其山者　失其生</text>
    <text x="141" y="292" text-anchor="middle" font-size="9" fill="#1B1A17" stroke="none">一山焉支</text>
    <text x="141" y="312" text-anchor="middle" font-size="7.5" fill="#6B655C" stroke="none">其草美　其歌哀</text>
  </g>

  <g>
    <rect x="266" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="280" y="84" font-size="10" fill="#8C2E23" stroke="none">二　封检</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M280 272 L484 272" stroke-width="0.12"/>
      <path d="M330 180 L432 180 L432 254 L330 254 Z" stroke-width="0.32"/>
      <path d="M336 186 L426 186 L426 248" stroke-width="0.05"/>
      <path d="M330 210 L432 210 M330 226 L432 226" stroke-width="0.14"/>
      <path d="M380 180 L380 254" stroke-width="0.14"/>
      <path d="M382 180 L382 254" stroke-width="0.05"/>
      <path d="M366 204 L394 204 L394 234 L366 234 Z" stroke-width="0.26"/>
      <path d="M370 202 L390 202" stroke-width="0.1"/>
      <g stroke="#8C2E23" stroke-width="0.14">
        <path d="M371 210 L389 210 L389 228 L371 228 Z"/>
        <path d="M380 210 L380 228 M371 219 L389 219" stroke-width="0.06"/>
      </g>
      <path d="M330 254 L322 258 M432 254 L440 258" stroke-width="0.08"/>
    </g>
    <text x="380" y="100" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">检束以绳　泥加其上</text>
    <text x="380" y="112" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">印入泥中　而信在其外</text>
    <text x="380" y="292" text-anchor="middle" font-size="9" fill="#1B1A17" stroke="none">一封之泥</text>
    <text x="380" y="312" text-anchor="middle" font-size="7.5" fill="#6B655C" stroke="none">万户易一王　此其价</text>
  </g>

  <g>
    <rect x="504" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="518" y="84" font-size="10" fill="#8C2E23" stroke="none">三　河西</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M512 272 L724 272" stroke-width="0.12"/>
      <path d="M556 172 L692 172 L692 250 L556 250 Z" stroke-width="0.28"/>
      <path d="M560 176 L688 176 L688 246 L560 246" stroke-width="0.05"/>
      <path d="M576 176 Q568 200 584 214 Q600 228 592 246" stroke-width="0.24"/>
      <path d="M588 176 Q580 200 596 214 Q612 228 604 246" stroke-width="0.24"/>
      <path d="M582 182 Q576 202 590 216 Q604 228 598 244" stroke-width="0.05"/>
      <path d="M620 184 L648 184 L648 198 L620 198 Z" stroke-width="0.18"/>
      <path d="M624 188 L644 188" stroke-width="0.05"/>
      <path d="M620 206 L648 206 L648 220 L620 220 Z" stroke-width="0.18"/>
      <path d="M624 210 L644 210" stroke-width="0.05"/>
      <path d="M620 228 L648 228 L648 242 L620 242 Z" stroke-width="0.18"/>
      <path d="M626 232 L642 232" stroke-width="0.05"/>
      <path d="M660 196 L684 196 L684 208 L660 208 Z" stroke-width="0.14"/>
      <path d="M660 216 L684 216 L684 228 L660 228 Z" stroke-width="0.14"/>
      <path d="M566 188 L574 196 M566 196 L574 204 M558 196 L566 204" stroke-width="0.06"/>
      <path d="M556 172 L550 166 M692 172 L698 166" stroke-width="0.06"/>
    </g>
    <text x="618" y="100" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">河在其左　四郡沿之</text>
    <text x="618" y="112" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">地空而后置　置而后费</text>
    <text x="618" y="292" text-anchor="middle" font-size="9" fill="#1B1A17" stroke="none">一图河西</text>
    <text x="618" y="312" text-anchor="middle" font-size="7.5" fill="#6B655C" stroke="none">得地者必得其费</text>
  </g>
</svg>
<div style="text-align:center;font-size:11.5px;color:#6B655C;margin-top:2px;letter-spacing:.5px">
第十二回　义理三物：一山焉支、一印漯阴、一图河西
</div>
</div>
"""

B_HTML = r"""
<div style="max-width:820px;margin:0 auto">
<svg viewBox="0 30 760 364" preserveAspectRatio="xMidYMid meet" style="width:760px;max-width:100%;height:364px;display:block">
  <g>
    <rect x="28" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="42" y="84" font-size="10" fill="#8C2E23" stroke="none">一　令</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M44 272 L238 272" stroke-width="0.12"/>
      <path d="M84 272 L84 240 M102 272 L102 240" stroke-width="0.24"/>
      <path d="M78 236 L108 236 L108 242 L78 242 Z" stroke-width="0.22"/>
      <path d="M84 272 L76 275 M102 272 L110 275" stroke-width="0.06"/>
      <path d="M94 238 L172 194" stroke-width="0.24"/>
      <path d="M172 194 L167 203 L163 193 Z" stroke-width="0.22"/>
      <path d="M102 234 L108 231 M110 231 L116 228" stroke-width="0.08"/>
      <path d="M94 238 L86 242 M88 234 L80 238" stroke-width="0.1"/>
      <g stroke="#8C2E23" stroke-width="0.14">
        <path d="M144 210 L152 205 L155 212 L147 217 Z"/>
      </g>
      <path d="M118 228 L124 225" stroke-width="0.05"/>
      <path d="M76 272 L68 275 M110 272 L118 275" stroke-width="0.06"/>
    </g>
    <text x="141" y="100" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">令在箭　案在架</text>
    <text x="141" y="112" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">召而诛之　是以法杀人</text>
    <text x="141" y="292" text-anchor="middle" font-size="9" fill="#1B1A17" stroke="none">一箭之令</text>
    <text x="141" y="312" text-anchor="middle" font-size="7.5" fill="#6B655C" stroke="none">一怒而两地皆动</text>
  </g>

  <g>
    <rect x="266" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="280" y="84" font-size="10" fill="#8C2E23" stroke="none">二　渡</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M280 272 L484 272" stroke-width="0.12"/>
      <path d="M316 254 L352 254 L352 272 L316 272 Z" stroke-width="0.28"/>
      <path d="M412 254 L448 254 L448 272 L412 272 Z" stroke-width="0.28"/>
      <path d="M356 240 Q366 232 376 240 Q386 248 396 240 Q402 236 408 240" stroke-width="0.16"/>
      <path d="M356 252 Q366 244 376 252 Q386 260 396 252 Q402 248 408 252" stroke-width="0.16"/>
      <path d="M360 262 Q370 256 380 262 Q390 268 398 262" stroke-width="0.06"/>
      <path d="M344 224 L420 224 L420 230 L344 230 Z" stroke-width="0.26"/>
      <path d="M344 218 L420 218" stroke-width="0.12"/>
      <path d="M352 218 L352 224 M372 218 L372 224 M392 218 L392 224 M410 218 L410 224" stroke-width="0.08"/>
      <path d="M356 230 L356 250 M380 230 L380 254 M404 230 L404 250" stroke-width="0.12"/>
      <path d="M348 230 L348 236 M416 230 L416 236" stroke-width="0.06"/>
      <path d="M326 268 L318 271 M442 268 L450 271" stroke-width="0.06"/>
    </g>
    <text x="380" y="100" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">两岸架梁　梁下承柱</text>
    <text x="380" y="112" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">一日之渡　百年之界</text>
    <text x="380" y="292" text-anchor="middle" font-size="9" fill="#1B1A17" stroke="none">一河之渡</text>
    <text x="380" y="312" text-anchor="middle" font-size="7.5" fill="#6B655C" stroke="none">渡者其界　非其水</text>
  </g>

  <g>
    <rect x="504" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="518" y="84" font-size="10" fill="#8C2E23" stroke="none">三　界石</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M512 272 L724 272" stroke-width="0.12"/>
      <path d="M604 272 L600 212 L610 198 L630 198 L636 214 L634 272 Z" stroke-width="0.32"/>
      <path d="M606 268 L606 218 L612 206 L628 206 L630 218" stroke-width="0.05"/>
      <g stroke="#8C2E23" stroke-width="0.14">
        <path d="M610 220 L610 232 M616 218 L616 234 M622 220 L622 232"/>
      </g>
      <path d="M608 242 L632 242" stroke-width="0.05"/>
      <path d="M556 268 L556 254 L564 254 L564 268 Z" stroke-width="0.18"/>
      <path d="M572 268 L572 258 L580 258 L580 268 Z" stroke-width="0.14"/>
      <path d="M588 268 L588 260 L596 260 L596 268 Z" stroke-width="0.12"/>
      <path d="M642 268 L642 260 L650 260 L650 268 Z" stroke-width="0.12"/>
      <path d="M658 268 L658 256 L666 256 L666 268 Z" stroke-width="0.14"/>
      <path d="M674 268 L674 254 L682 254 L682 268 Z" stroke-width="0.18"/>
      <path d="M512 272 L504 275 M724 272 L732 275" stroke-width="0.06"/>
    </g>
    <text x="618" y="100" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">石立于界　桩列其旁</text>
    <text x="618" y="112" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">因其故俗　为五属国</text>
    <text x="618" y="292" text-anchor="middle" font-size="9" fill="#1B1A17" stroke="none">一石之界</text>
    <text x="618" y="312" text-anchor="middle" font-size="7.5" fill="#6B655C" stroke="none">地在汉　而其心未可知</text>
  </g>
</svg>
<div style="text-align:center;font-size:11.5px;color:#6B655C;margin-top:2px;letter-spacing:.5px">
第十二回　义理三事：一箭之令、一河之渡、一石之界
</div>
</div>
"""


def a():
    return page("山印圖", "卷二 元狩　第十二回　焉支　封泥　河西", A_HTML, height=600, tip="三格：焉支·封泥印·河西图")


def b():
    return page("令渡界", "卷二 元狩　第十二回　令　渡　界石", B_HTML, height=600, tip="三格：令箭·渡河·界石")


FIGS = {"lu012-a-sanwu": a, "lu012-b-sanshi": b}

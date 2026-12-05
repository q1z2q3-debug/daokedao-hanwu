# -*- coding: utf-8 -*-
"""HW018《第十八回 酷吏》图"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from figlib_page import page

A_HTML = r"""
<div style="max-width:820px;margin:0 auto">
<svg viewBox="0 30 760 364" preserveAspectRatio="xMidYMid meet" style="width:760px;max-width:100%;height:364px;display:block">
  <g>
    <rect x="28" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="42" y="84" font-size="10" fill="#8C2E23" stroke="none">一　律</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M44 272 L238 272" stroke-width="0.12"/>
      <g stroke-width="0.22">
        <path d="M96 268 L96 176 L112 176 L112 268 Z"/>
        <path d="M120 268 L120 174 L136 174 L136 268 Z"/>
        <path d="M144 268 L144 176 L160 176 L160 268 Z"/>
        <path d="M168 268 L168 174 L184 174 L184 268 Z"/>
      </g>
      <path d="M92 200 L188 198" stroke-width="0.2"/>
      <path d="M92 242 L188 240" stroke-width="0.2"/>
      <g stroke="#8C2E23" stroke-width="0.09">
        <path d="M100 208 L108 208 M124 206 L132 206 M148 208 L156 208 M172 206 L180 206"/>
        <path d="M100 218 L108 218 M124 216 L132 216 M148 218 L156 218 M172 216 L180 216"/>
        <path d="M100 252 L108 252 M124 250 L132 250 M148 252 L156 252 M172 250 L180 250"/>
      </g>
      <path d="M96 268 L88 271 M184 268 L192 271" stroke-width="0.06"/>
    </g>
    <text x="141" y="100" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">法令者　治之具</text>
    <text x="141" y="112" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">非制治清浊之源</text>
    <text x="141" y="292" text-anchor="middle" font-size="9" fill="#1B1A17" stroke="none">一律之具</text>
    <text x="141" y="312" text-anchor="middle" font-size="7.5" fill="#6B655C" stroke="none">器可以治　不可以化</text>
  </g>

  <g>
    <rect x="266" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="280" y="84" font-size="10" fill="#8C2E23" stroke="none">二　狱</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M280 272 L484 272" stroke-width="0.12"/>
      <path d="M318 272 L318 206 L442 206 L442 272" stroke-width="0.32"/>
      <path d="M310 206 L310 192 L450 192 L450 206" stroke-width="0.26"/>
      <path d="M310 192 L450 192" stroke-width="0.16"/>
      <path d="M318 272 L318 206 M442 272 L442 206" stroke-width="0.1"/>
      <path d="M350 272 L350 210 L410 210 L410 272" stroke-width="0.22"/>
      <path d="M350 210 L410 210" stroke-width="0.14"/>
      <path d="M380 210 L380 272" stroke-width="0.12"/>
      <circle cx="370" cy="240" r="3" stroke-width="0.16"/>
      <circle cx="390" cy="240" r="3" stroke-width="0.16"/>
      <path d="M330 272 L330 262 M430 272 L430 262" stroke-width="0.06"/>
      <g stroke="#8C2E23" stroke-width="0.14">
        <path d="M362 196 L398 196 L398 206 L362 206 Z"/>
        <path d="M368 200 L392 200" stroke-width="0.06"/>
      </g>
      <path d="M330 272 L330 268 M430 272 L430 268" stroke-width="0.05"/>
      <path d="M324 272 L316 275 M436 272 L444 275" stroke-width="0.06"/>
    </g>
    <text x="380" y="100" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">上使八辈簿责　汤不服</text>
    <text x="380" y="112" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">狱者　上意与群怨合</text>
    <text x="380" y="292" text-anchor="middle" font-size="9" fill="#1B1A17" stroke="none">一狱之门</text>
    <text x="380" y="312" text-anchor="middle" font-size="7.5" fill="#6B655C" stroke="none">门有额　额有其名</text>
  </g>

  <g>
    <rect x="504" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="518" y="84" font-size="10" fill="#8C2E23" stroke="none">三　尺</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M518 272 L724 272" stroke-width="0.12"/>
      <path d="M546 236 L698 236 L698 252 L546 252 Z" stroke-width="0.32"/>
      <path d="M546 236 L546 252 M698 236 L698 252" stroke-width="0.16"/>
      <path d="M546 244 L698 244" stroke-width="0.08"/>
      <g stroke-width="0.12">
        <path d="M566 236 L566 228 M586 236 L586 224 M606 236 L606 228 M626 236 L626 220 M646 236 L646 226 M666 236 L666 222 M686 236 L686 226"/>
      </g>
      <g stroke-width="0.08">
        <path d="M556 252 L556 258 M576 252 L576 258 M596 252 L596 258 M616 252 L616 258 M636 252 L636 258 M656 252 L656 258 M676 252 L676 258 M696 252 L696 258"/>
      </g>
      <g stroke="#8C2E23" stroke-width="0.14">
        <path d="M600 262 L644 262 L644 272 L600 272 Z"/>
      </g>
      <path d="M546 252 L538 254 M698 252 L706 254" stroke-width="0.06"/>
    </g>
    <text x="618" y="100" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">三尺安出哉</text>
    <text x="618" y="112" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">前主所是著为律　后主所是疏为令</text>
    <text x="618" y="292" text-anchor="middle" font-size="9" fill="#1B1A17" stroke="none">一尺之律</text>
    <text x="618" y="312" text-anchor="middle" font-size="7.5" fill="#6B655C" stroke="none">法在人手　不在纸上</text>
  </g>
</svg>
</div>
"""

B_HTML = r"""
<div style="max-width:820px;margin:0 auto">
<svg viewBox="0 30 760 364" preserveAspectRatio="xMidYMid meet" style="width:760px;max-width:100%;height:364px;display:block">
  <g>
    <rect x="28" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="42" y="84" font-size="10" fill="#8C2E23" stroke="none">一　鄣</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M44 272 L238 272" stroke-width="0.12"/>
      <path d="M62 272 L62 214 L216 214 L216 272 Z" stroke-width="0.3"/>
      <g stroke-width="0.12">
        <path d="M62 214 L62 206 L82 206 L82 214 M82 206 L82 214 M96 214 L96 206 L116 206 L116 214 M116 206 L116 214 M130 214 L130 206 L150 206 L150 214 M150 206 L150 214 M164 214 L164 206 L184 206 L184 214 M184 206 L184 214 M198 214 L198 206 L216 206 L216 214"/>
      </g>
      <path d="M126 272 L126 236 L152 236 L152 272" stroke-width="0.2"/>
      <path d="M126 236 L126 230 L152 230 L152 236" stroke-width="0.14"/>
      <path d="M139 236 L139 272" stroke-width="0.1"/>
      <path d="M70 240 L70 272 M88 240 L88 272 M190 240 L190 272 M206 240 L206 272" stroke-width="0.05"/>
      <path d="M62 272 L54 275 M216 272 L224 275" stroke-width="0.06"/>
    </g>
    <text x="141" y="100" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">居一鄣间　能无使虏入盗</text>
    <text x="141" y="112" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">狄山乘鄣　月余被斩</text>
    <text x="141" y="292" text-anchor="middle" font-size="9" fill="#1B1A17" stroke="none">一鄣之险</text>
    <text x="141" y="312" text-anchor="middle" font-size="7.5" fill="#6B655C" stroke="none">非鄣之险　是言之重</text>
  </g>

  <g>
    <rect x="266" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="280" y="84" font-size="10" fill="#8C2E23" stroke="none">二　缿</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M280 272 L484 272" stroke-width="0.12"/>
      <path d="M350 268 L350 204 L412 204 L412 268 Z" stroke-width="0.3"/>
      <path d="M350 204 L350 196 L412 196 L412 204" stroke-width="0.18"/>
      <path d="M366 196 L366 188 M396 196 L396 188" stroke-width="0.14"/>
      <path d="M366 188 L396 188" stroke-width="0.12"/>
      <path d="M372 188 L390 188" stroke-width="0.3"/>
      <g stroke="#8C2E23" stroke-width="0.14">
        <path d="M372 206 L390 206 L390 218 L372 218 Z"/>
      </g>
      <path d="M358 246 L404 246" stroke-width="0.1"/>
      <g stroke="#8C2E23" stroke-width="0.09">
        <path d="M366 232 L396 232 M366 240 L396 240" stroke-width="0.06"/>
      </g>
      <path d="M350 268 L342 271 M412 268 L420 271" stroke-width="0.06"/>
      <path d="M336 254 L344 250 M426 254 L418 250" stroke-width="0.08"/>
    </g>
    <text x="380" y="100" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">投缿购告言奸</text>
    <text x="380" y="112" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">置伯格长以牧司奸盗</text>
    <text x="380" y="292" text-anchor="middle" font-size="9" fill="#1B1A17" stroke="none">一缿之告</text>
    <text x="380" y="312" text-anchor="middle" font-size="7.5" fill="#6B655C" stroke="none">告者不名　被告者不辩</text>
  </g>

  <g>
    <rect x="504" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="518" y="84" font-size="10" fill="#8C2E23" stroke="none">三　车</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M518 272 L724 272" stroke-width="0.12"/>
      <path d="M556 252 L668 252 L668 216 L556 216 Z" stroke-width="0.28"/>
      <path d="M556 216 L564 208 L676 208 L668 216" stroke-width="0.16"/>
      <path d="M668 216 L676 208 L676 244 L668 252" stroke-width="0.1"/>
      <path d="M556 234 L668 234" stroke-width="0.08"/>
      <circle cx="586" cy="256" r="14" stroke-width="0.24"/>
      <circle cx="644" cy="256" r="14" stroke-width="0.24"/>
      <path d="M586 256 L586 256 M644 256 L644 256" stroke-width="0.1"/>
      <path d="M586 242 L586 270 M644 242 L644 270" stroke-width="0.05"/>
      <path d="M676 226 L706 214 M706 214 L710 220" stroke-width="0.16"/>
      <path d="M568 252 L560 256 M668 252 L660 256" stroke-width="0.1"/>
      <g stroke="#8C2E23" stroke-width="0.1">
        <path d="M598 222 L626 222 L626 230 L598 230 Z"/>
      </g>
      <path d="M556 252 L548 255 M676 244 L684 242" stroke-width="0.06"/>
    </g>
    <text x="618" y="100" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">载以牛车　有棺无椁</text>
    <text x="618" y="112" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">家产直不过五百金</text>
    <text x="618" y="292" text-anchor="middle" font-size="9" fill="#1B1A17" stroke="none">一车之薄</text>
    <text x="618" y="312" text-anchor="middle" font-size="7.5" fill="#6B655C" stroke="none">薄葬者非贫　是不受污名之厚</text>
  </g>
</svg>
</div>
"""

def a():
    return page("一律之具", "律·狱·尺", A_HTML, height=600, tip="第十八回 图一：法为具，狱为门，尺为律")

def b():
    return page("一鄣之险", "鄣·缿·车", B_HTML, height=600, tip="第十八回 图二：一言杀士，一缿告人，一车薄葬")

FIGS = {"lu018-a-sanwu": a, "lu018-b-sanshi": b}

# -*- coding: utf-8 -*-
"""HW030《第三十回 论》图"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from figlib_page import page

HEAD = '<div style="max-width:820px;margin:0 auto">\n<svg viewBox="0 30 760 364" preserveAspectRatio="xMidYMid meet" style="width:760px;max-width:100%;height:auto;display:block">\n'

A_HTML = HEAD + r"""
  <g>
    <rect x="28" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="42" y="84" font-size="10" fill="#8C2E23" stroke="none">一　简</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.4">
      <path d="M44 272 L238 272" stroke-width="0.16"/>
      <path d="M70 226 L86 226 L86 268 L70 268 Z" stroke-width="0.5"/>
      <path d="M70 232 L86 232 M70 240 L86 240 M70 248 L86 248 M70 256 L86 256" stroke-width="0.14"/>
      <path d="M92 226 L108 226 L108 268 L92 268 Z" stroke-width="0.5"/>
      <path d="M92 232 L108 232 M92 240 L108 240 M92 248 L108 248" stroke-width="0.14"/>
      <path d="M114 226 L130 226 L130 248 L114 248 Z" stroke-width="0.5"/>
      <path d="M114 232 L130 232 M114 240 L130 240" stroke-width="0.14"/>
      <path d="M116 250 L132 262 L130 266 L114 254 Z" stroke-width="0.45"/>
      <path d="M138 262 L150 246 L194 258 L182 270 Z" stroke-width="0.5"/>
      <path d="M146 260 L186 266" stroke-width="0.14"/>
      <path d="M154 250 L200 240 L204 250 L158 262 Z" stroke-width="0.5"/>
      <path d="M160 252 L196 244" stroke-width="0.14"/>
      <path d="M204 226 L220 226 L220 268 L204 268 Z" stroke-width="0.5"/>
      <path d="M204 232 L220 232 M204 240 L220 240 M204 248 L220 248 M204 256 L220 256" stroke-width="0.14"/>
    </g>
    <text x="141" y="100" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">竹简散置　一枚中断</text>
    <text x="141" y="112" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">十篇有录无书　余者补之</text>
    <text x="141" y="292" text-anchor="middle" font-size="9" fill="#1B1A17" stroke="none">一简之残</text>
    <text x="141" y="312" text-anchor="middle" font-size="7.5" fill="#6B655C" stroke="none">亡者其十篇之一　补者非作</text>
  </g>

  <g>
    <rect x="266" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="280" y="84" font-size="10" fill="#8C2E23" stroke="none">二　纪</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.4">
      <path d="M282 272 L476 272" stroke-width="0.16"/>
      <path d="M304 268 L304 238 L448 238 L448 268 Z" stroke-width="0.7"/>
      <path d="M304 238 L300 228 L452 228 L448 238" stroke-width="0.55"/>
      <path d="M310 244 L442 244" stroke-width="0.16"/>
      <path d="M334 228 L334 268 M380 228 L380 268 M426 228 L426 268" stroke-width="0.2"/>
      <path d="M366 220 L414 220 L414 232 L366 232 Z" stroke-width="0.5"/>
      <path d="M370 224 L410 224 M370 229 L410 229" stroke-width="0.14"/>
      <path d="M388 214 L388 220" stroke-width="0.3"/>
      <path d="M306 256 L444 256" stroke-width="0.3"/>
      <path d="M310 262 L318 262 M422 262 L430 262" stroke-width="0.25"/>
    </g>
    <text x="378" y="100" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">箧以藏简　封以缄之</text>
    <text x="378" y="112" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">百三十篇　五体相经纬</text>
    <text x="378" y="292" text-anchor="middle" font-size="9" fill="#1B1A17" stroke="none">一椟之藏</text>
    <text x="378" y="312" text-anchor="middle" font-size="7.5" fill="#6B655C" stroke="none">纲举而目不张　则纲为虚设</text>
  </g>

  <g>
    <rect x="504" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="518" y="84" font-size="10" fill="#8C2E23" stroke="none">三　笔</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.4">
      <path d="M520 272 L714 272" stroke-width="0.16"/>
      <path d="M558 246 L648 238 L649 243 L559 251 Z" stroke-width="0.55"/>
      <path d="M648 238 L662 236 L668 244 L649 243 Z" stroke-width="0.5"/>
      <path d="M660 236 L666 244" stroke-width="0.2"/>
      <path d="M566 230 L654 222 L655 227 L567 235 Z" stroke-width="0.55"/>
      <path d="M654 222 L668 220 L674 228 L655 227 Z" stroke-width="0.5"/>
      <path d="M666 220 L672 228" stroke-width="0.2"/>
      <path d="M570 262 L612 262 L612 267 L570 267 Z" stroke-width="0.5"/>
      <path d="M612 262 L640 264 L612 267 Z" stroke-width="0.45"/>
      <path d="M552 264 L570 264 L570 266 L552 266 Z" stroke-width="0.4"/>
    </g>
    <text x="618" y="100" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">笔以书　削以备误</text>
    <text x="618" y="112" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">述其事　不述其断</text>
    <text x="618" y="292" text-anchor="middle" font-size="9" fill="#1B1A17" stroke="none">一笔之退</text>
    <text x="618" y="312" text-anchor="middle" font-size="7.5" fill="#6B655C" stroke="none">事有次第　则善恶自见</text>
  </g>
</svg>
</div>
"""

B_HTML = HEAD + r"""
  <g>
    <rect x="28" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="42" y="84" font-size="10" fill="#8C2E23" stroke="none">一　量</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.4">
      <path d="M44 272 L238 272" stroke-width="0.16"/>
      <path d="M82 240 L158 240 L152 268 L88 268 Z" stroke-width="0.75"/>
      <path d="M78 234 L162 234 L158 240 L82 240 Z" stroke-width="0.55"/>
      <path d="M94 268 L94 272 M146 268 L146 272" stroke-width="0.4"/>
      <path d="M162 268 L214 268 L210 240 L166 240 Z" stroke-width="0.7"/>
      <path d="M164 234 L212 234 L210 240 L166 240 Z" stroke-width="0.5"/>
      <path d="M168 252 L208 252 M170 260 L206 260" stroke-width="0.14"/>
      <path d="M80 230 L160 230 L160 235 L80 235 Z" stroke-width="0.5"/>
      <path d="M160 230 L172 228 L172 234 L160 235" stroke-width="0.35"/>
    </g>
    <text x="141" y="100" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">量以斗　平以概</text>
    <text x="141" y="112" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">取之有度　则俱存</text>
    <text x="141" y="292" text-anchor="middle" font-size="9" fill="#1B1A17" stroke="none">一概之平</text>
    <text x="141" y="312" text-anchor="middle" font-size="7.5" fill="#6B655C" stroke="none">取之无度　则二者俱竭</text>
  </g>

  <g>
    <rect x="266" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="280" y="84" font-size="10" fill="#8C2E23" stroke="none">二　镜</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.4">
      <path d="M282 272 L476 272" stroke-width="0.16"/>
      <circle cx="360" cy="248" r="30" stroke-width="0.75"/>
      <circle cx="360" cy="248" r="25" stroke-width="0.25"/>
      <circle cx="360" cy="248" r="13" stroke-width="0.35"/>
      <path d="M360 235 L360 242 M360 254 L360 261 M347 248 L353 248 M367 248 L373 248" stroke-width="0.3"/>
      <path d="M356 244 L364 244 L364 252 L356 252 Z" stroke-width="0.45"/>
      <path d="M386 258 L400 258 L400 262 L386 262 Z" stroke-width="0.35"/>
      <path d="M392 262 L388 272 L396 272 L394 262 Z" stroke-width="0.3"/>
      <path d="M418 244 L448 244 L448 258 L418 258 Z" stroke-width="0.45"/>
      <path d="M422 249 L444 249 M422 255 L444 255" stroke-width="0.14"/>
    </g>
    <text x="373" y="100" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">镜以照形　不照其心</text>
    <text x="373" y="112" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">史书其事　事具而心可推</text>
    <text x="373" y="292" text-anchor="middle" font-size="9" fill="#1B1A17" stroke="none">一镜之明</text>
    <text x="373" y="312" text-anchor="middle" font-size="7.5" fill="#6B655C" stroke="none">推之而不得　则阙之</text>
  </g>

  <g>
    <rect x="504" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="518" y="84" font-size="10" fill="#8C2E23" stroke="none">三　烬</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.4">
      <path d="M520 272 L714 272" stroke-width="0.16"/>
      <path d="M564 256 L656 256 L646 268 L574 268 Z" stroke-width="0.7"/>
      <path d="M568 256 L652 256" stroke-width="0.25"/>
      <path d="M592 256 L590 240" stroke-width="0.3"/>
      <path d="M628 256 L630 242" stroke-width="0.3"/>
      <path d="M586 240 L596 232 L600 238 L592 246 Z" stroke-width="0.35"/>
      <path d="M634 242 L644 236 L646 242 L638 248 Z" stroke-width="0.35"/>
      <path d="M610 256 L610 246 L616 244 L618 256" stroke-width="0.3"/>
      <path d="M574 268 L574 272 M646 268 L646 272" stroke-width="0.3"/>
      <path d="M666 264 L690 264 L688 270 L668 270 Z" stroke-width="0.4"/>
      <path d="M670 264 L672 258 M680 264 L678 258" stroke-width="0.25"/>
    </g>
    <text x="610" y="100" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">灯尽而烬存　烬不复燃</text>
    <text x="610" y="112" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">一环之止　不足以止其环</text>
    <text x="610" y="292" text-anchor="middle" font-size="9" fill="#1B1A17" stroke="none">一烬之灯</text>
    <text x="610" y="312" text-anchor="middle" font-size="7.5" fill="#6B655C" stroke="none">成于其制　败于其制之失守</text>
  </g>
</svg>
</div>
"""

def a():
    return page("一简之残", "简·纪·笔", A_HTML, height=600, tip="第三十回 图一：残简散置，箧藏百三十篇，笔削以退")

def b():
    return page("一概之平", "量·镜·烬", B_HTML, height=600, tip="第三十回 图二：斗斛与概，镜以照形，灯尽烬存")

FIGS = {"lu030-a-sanwu": a, "lu030-b-sanshi": b}

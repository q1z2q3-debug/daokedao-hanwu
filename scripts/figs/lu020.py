# -*- coding: utf-8 -*-
"""HW020《第二十回 楼船》图"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from figlib_page import page

A_HTML = r"""
<div style="max-width:820px;margin:0 auto">
<svg viewBox="0 30 760 364" preserveAspectRatio="xMidYMid meet" style="width:760px;max-width:100%;height:364px;display:block">
  <g>
    <rect x="28" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="42" y="84" font-size="10" fill="#8C2E23" stroke="none">一　郡</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M44 272 L238 272" stroke-width="0.12"/>
      <path d="M84 268 L84 194 L124 194 L124 268 Z" stroke-width="0.3"/>
      <path d="M84 194 L124 194" stroke-width="0.18"/>
      <path d="M90 188 L118 188 L124 194" stroke-width="0.12"/>
      <path d="M84 202 L124 202" stroke-width="0.08"/>
      <g stroke="#8C2E23" stroke-width="0.09">
        <path d="M92 204 L92 256 M102 202 L102 256 M112 204 L112 256"/>
      </g>
      <g stroke-width="0.05">
        <path d="M44 250 L238 250 M44 232 L238 232 M44 214 L238 214"/>
        <path d="M150 272 L150 214 M178 272 L178 214 M206 272 L206 214"/>
      </g>
      <path d="M84 268 L76 271 M124 268 L132 271" stroke-width="0.06"/>
      <path d="M150 268 L150 272 M206 268 L206 272" stroke-width="0.06"/>
    </g>
    <text x="141" y="100" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">南越已平　遂为九郡</text>
    <text x="141" y="112" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">朝鲜四郡　东越地虚</text>
    <text x="141" y="292" text-anchor="middle" font-size="9" fill="#1B1A17" stroke="none">一石之界</text>
    <text x="141" y="312" text-anchor="middle" font-size="7.5" fill="#6B655C" stroke="none">界者非地　是其人可治</text>
  </g>

  <g>
    <rect x="266" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="280" y="84" font-size="10" fill="#8C2E23" stroke="none">二　徙</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M280 272 L484 272" stroke-width="0.12"/>
      <path d="M300 252 L392 252 L392 222 L300 222 Z" stroke-width="0.28"/>
      <path d="M300 222 L308 214 L400 214 L392 222" stroke-width="0.16"/>
      <path d="M392 222 L400 214 L400 244 L392 252" stroke-width="0.1"/>
      <circle cx="320" cy="258" r="12" stroke-width="0.22"/>
      <circle cx="372" cy="258" r="12" stroke-width="0.22"/>
      <path d="M400 232 L434 220" stroke-width="0.16"/>
      <path d="M412 268 L412 244 L440 244 L440 268 Z" stroke-width="0.22"/>
      <path d="M412 244 L418 238 L446 238 L440 244" stroke-width="0.12"/>
      <path d="M450 268 L450 250 L470 250 L470 268 Z" stroke-width="0.2"/>
      <path d="M450 250 L456 244 L476 244 L470 250" stroke-width="0.1"/>
      <g stroke="#8C2E23" stroke-width="0.1">
        <path d="M330 230 L352 230 L352 240 L330 240 Z"/>
      </g>
      <path d="M300 252 L292 255 M392 252 L384 255" stroke-width="0.06"/>
    </g>
    <text x="380" y="100" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">东瓯举国徙中国　处江淮之间</text>
    <text x="380" y="112" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">贫民徙关以西　七十余万口</text>
    <text x="380" y="292" text-anchor="middle" font-size="9" fill="#1B1A17" stroke="none">一车之徙</text>
    <text x="380" y="312" text-anchor="middle" font-size="7.5" fill="#6B655C" stroke="none">去其根　则其地可治</text>
  </g>

  <g>
    <rect x="504" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="518" y="84" font-size="10" fill="#8C2E23" stroke="none">三　虚</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M518 272 L724 272" stroke-width="0.12"/>
      <path d="M540 272 L540 216 L706 216 L706 272" stroke-width="0.28"/>
      <g stroke-width="0.12">
        <path d="M540 216 L540 208 L560 208 L560 216 M560 208 L560 216 M574 216 L574 208 L594 208 L594 216 M594 208 L594 216 M608 216 L608 208 L628 208 L628 216 M628 208 L628 216 M642 216 L642 208 L662 208 L662 216 M662 208 L662 216 M676 216 L676 208 L706 208 L706 216"/>
      </g>
      <path d="M600 272 L600 240 L648 240 L648 272" stroke-width="0.2"/>
      <path d="M600 240 L648 240" stroke-width="0.12"/>
      <path d="M624 240 L624 272" stroke-width="0.08"/>
      <g stroke-width="0.06">
        <path d="M556 244 L556 272 M576 246 L576 272 M680 244 L680 272 M694 246 L694 272"/>
      </g>
      <g stroke="#6B655C" stroke-width="0.07">
        <path d="M560 250 Q564 238 568 250 M572 252 Q576 236 580 252"/>
        <path d="M668 248 Q672 234 676 248 M680 252 Q684 238 688 252"/>
      </g>
      <path d="M540 272 L532 275 M706 272 L714 275" stroke-width="0.06"/>
    </g>
    <text x="618" y="100" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">东越地遂虚</text>
    <text x="618" y="112" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">虚者　无以郡之也</text>
    <text x="618" y="292" text-anchor="middle" font-size="9" fill="#1B1A17" stroke="none">一城之虚</text>
    <text x="618" y="312" text-anchor="middle" font-size="7.5" fill="#6B655C" stroke="none">城在而人不属　则不为郡</text>
  </g>
</svg>
</div>
"""

B_HTML = r"""
<div style="max-width:820px;margin:0 auto">
<svg viewBox="0 30 760 364" preserveAspectRatio="xMidYMid meet" style="width:760px;max-width:100%;height:364px;display:block">
  <g>
    <rect x="28" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="42" y="84" font-size="10" fill="#8C2E23" stroke="none">一　舟</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M44 272 L238 272" stroke-width="0.12"/>
      <path d="M56 234 L228 234 L212 262 L72 262 Z" stroke-width="0.3"/>
      <path d="M56 234 L228 234" stroke-width="0.16"/>
      <g stroke-width="0.22">
        <path d="M84 234 L84 216 L204 216 L204 234" />
        <path d="M84 216 L92 208 L196 208 L204 216"/>
      </g>
      <g stroke-width="0.2">
        <path d="M104 208 L104 190 L184 190 L184 208"/>
        <path d="M104 190 L112 182 L176 182 L184 190"/>
      </g>
      <g stroke-width="0.18">
        <path d="M124 182 L124 166 L164 166 L164 182"/>
        <path d="M124 166 L132 160 L156 160 L164 166"/>
      </g>
      <g stroke-width="0.07">
        <path d="M94 216 L94 234 M114 216 L114 234 M134 216 L134 234 M154 216 L154 234 M174 216 L174 234 M194 216 L194 234"/>
      </g>
      <path d="M146 160 L146 136" stroke-width="0.16"/>
      <path d="M146 138 L176 150 L146 162" stroke-width="0.14"/>
      <path d="M212 262 L220 274" stroke-width="0.2"/>
      <g stroke="#3E5B6E" stroke-width="0.1">
        <path d="M52 264 Q74 268 94 264 Q116 260 138 264 Q160 268 182 264 Q204 260 224 264"/>
        <path d="M50 272 Q76 276 98 272 Q122 268 146 272 Q170 276 192 272 Q212 268 226 272"/>
      </g>
      <path d="M56 234 L48 237 M228 234 L236 237" stroke-width="0.06"/>
    </g>
    <text x="141" y="100" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">治楼船　高十余丈　旗帜加其上</text>
    <text x="141" y="112" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">江淮以南楼船十万人</text>
    <text x="141" y="292" text-anchor="middle" font-size="9" fill="#1B1A17" stroke="none">一楼之船</text>
    <text x="141" y="312" text-anchor="middle" font-size="7.5" fill="#6B655C" stroke="none">楼者载众　众者载疑</text>
  </g>

  <g>
    <rect x="266" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="280" y="84" font-size="10" fill="#8C2E23" stroke="none">二　关</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M280 272 L484 272" stroke-width="0.12"/>
      <path d="M320 272 L320 214 L440 214 L440 272" stroke-width="0.3"/>
      <path d="M312 214 L312 200 L448 200 L448 214" stroke-width="0.24"/>
      <path d="M312 200 L448 200" stroke-width="0.14"/>
      <path d="M322 272 L322 214 M438 272 L438 214" stroke-width="0.1"/>
      <path d="M352 272 L352 216 L408 216 L408 272" stroke-width="0.22"/>
      <path d="M352 216 L408 216" stroke-width="0.14"/>
      <path d="M380 216 L380 272" stroke-width="0.1"/>
      <path d="M330 250 L438 250" stroke-width="0.12"/>
      <path d="M330 256 L438 256" stroke-width="0.1"/>
      <g stroke="#8C2E23" stroke-width="0.14">
        <path d="M362 202 L398 202 L398 212 L362 212 Z"/>
      </g>
      <path d="M320 272 L312 275 M440 272 L448 275" stroke-width="0.06"/>
    </g>
    <text x="380" y="100" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">有司请禁南越关市铁器</text>
    <text x="380" y="112" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">铁器不至　则耕者怨</text>
    <text x="380" y="292" text-anchor="middle" font-size="9" fill="#1B1A17" stroke="none">一关之禁</text>
    <text x="380" y="312" text-anchor="middle" font-size="7.5" fill="#6B655C" stroke="none">禁其器　则成其帝号</text>
  </g>

  <g>
    <rect x="504" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="518" y="84" font-size="10" fill="#8C2E23" stroke="none">三　玺</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M518 272 L724 272" stroke-width="0.12"/>
      <path d="M570 240 L666 240 L666 268 L570 268 Z" stroke-width="0.3"/>
      <path d="M582 240 L582 214 L600 206 L654 206 L654 214 L654 240" stroke-width="0.22"/>
      <path d="M582 214 L654 214" stroke-width="0.14"/>
      <path d="M600 206 L600 214 M636 206 L636 214" stroke-width="0.1"/>
      <path d="M606 214 L606 240 M630 214 L630 240" stroke-width="0.06"/>
      <g stroke="#8C2E23" stroke-width="0.14">
        <path d="M598 248 L638 248 L638 262 L598 262 Z"/>
        <path d="M604 253 L632 253 M604 258 L632 258" stroke-width="0.06"/>
      </g>
      <path d="M570 268 L562 271 M666 268 L674 271" stroke-width="0.06"/>
      <path d="M556 252 L556 268 M680 252 L680 268" stroke-width="0.1"/>
      <path d="M556 252 L548 250 M680 252 L688 250" stroke-width="0.06"/>
    </g>
    <text x="618" y="100" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">余善刻武帝玺自立</text>
    <text x="618" y="112" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">婴齐藏其先武帝玺</text>
    <text x="618" y="292" text-anchor="middle" font-size="9" fill="#1B1A17" stroke="none">一玺之两</text>
    <text x="618" y="312" text-anchor="middle" font-size="7.5" fill="#6B655C" stroke="none">一藏一刻　而二国之兵起</text>
  </g>
</svg>
</div>
"""

def a():
    return page("一石之界", "郡·徙·虚", A_HTML, height=600, tip="第二十回 图一：界石为郡，车徙为民，空城为虚")

def b():
    return page("一楼之船", "舟·关·玺", B_HTML, height=600, tip="第二十回 图二：楼船载众，关禁成敌，玺刻生兵")

FIGS = {"lu020-a-sanwu": a, "lu020-b-sanshi": b}

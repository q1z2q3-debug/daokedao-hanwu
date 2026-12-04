# -*- coding: utf-8 -*-
"""HW015《第十五回 方士》图"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from figlib_page import page

A_HTML = r"""
<div style="max-width:820px;margin:0 auto">
<svg viewBox="0 30 760 364" preserveAspectRatio="xMidYMid meet" style="width:760px;max-width:100%;height:364px;display:block">
  <g>
    <rect x="28" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="42" y="84" font-size="10" fill="#8C2E23" stroke="none">一　六印</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M44 272 L238 272" stroke-width="0.12"/>
      <path d="M140 136 L140 268" stroke-width="0.16"/>
      <path d="M140 136 Q122 128 108 136" stroke-width="0.12"/>
      <path d="M140 136 Q158 128 172 136" stroke-width="0.12"/>
      <path d="M96 148 L126 148 L126 164 L96 164 Z" stroke-width="0.24"/>
      <path d="M96 148 L100 142 L130 142 L126 148" stroke-width="0.12"/>
      <path d="M154 160 L184 160 L184 176 L154 176 Z" stroke-width="0.24"/>
      <path d="M154 160 L158 154 L188 154 L184 160" stroke-width="0.12"/>
      <path d="M100 186 L130 186 L130 202 L100 202 Z" stroke-width="0.24"/>
      <path d="M100 186 L104 180 L134 180 L130 186" stroke-width="0.12"/>
      <path d="M152 206 L182 206 L182 222 L152 222 Z" stroke-width="0.24"/>
      <path d="M152 206 L156 200 L186 200 L182 206" stroke-width="0.12"/>
      <path d="M96 232 L126 232 L126 248 L96 248 Z" stroke-width="0.24"/>
      <path d="M96 232 L100 226 L130 226 L126 232" stroke-width="0.12"/>
      <path d="M152 250 L182 250 L182 266 L152 266 Z" stroke-width="0.24"/>
      <path d="M152 250 L156 244 L186 244 L182 250" stroke-width="0.12"/>
      <g stroke="#8C2E23" stroke-width="0.05">
        <path d="M100 155 L122 155 M104 190 L126 190 M104 236 L122 236"/>
        <path d="M158 167 L180 167 M156 213 L178 213 M156 257 L178 257"/>
      </g>
      <path d="M140 164 L140 186 M140 202 L140 206 M140 222 L140 232 M140 248 L140 250" stroke-width="0.07"/>
    <text x="141" y="100" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">六印并佩　绶交于身</text>
    <text x="141" y="112" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">古未有也　而贵震天下</text>
    <text x="141" y="292" text-anchor="middle" font-size="9" fill="#1B1A17" stroke="none">六印之佩</text>
    <text x="141" y="312" text-anchor="middle" font-size="7.5" fill="#6B655C" stroke="none">印以名贵　不以术贵</text>
  </g>

  <g>
    <rect x="266" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="280" y="84" font-size="10" fill="#8C2E23" stroke="none">二　承露</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M280 272 L484 272" stroke-width="0.12"/>
      <path d="M368 266 L368 196 L392 196 L392 266 Z" stroke-width="0.28"/>
      <path d="M348 266 L412 266" stroke-width="0.26"/>
      <path d="M340 266 L420 266" stroke-width="0.16"/>
      <path d="M340 258 L340 266 M420 258 L420 266" stroke-width="0.08"/>
      <path d="M360 258 L400 258" stroke-width="0.1"/>
      <path d="M364 204 L396 204" stroke-width="0.08"/>
      <path d="M370 216 L370 262 M380 216 L380 262 M390 216 L390 262" stroke-width="0.04"/>
      <path d="M346 192 L414 192 L402 204 L358 204 Z" stroke-width="0.28"/>
      <path d="M342 190 L418 190" stroke-width="0.16"/>
      <path d="M346 192 L342 190 M414 192 L418 190" stroke-width="0.12"/>
      <path d="M354 196 Q380 202 406 196" stroke-width="0.08"/>
      <g stroke="#8C2E23" stroke-width="0.1">
        <path d="M372 186 L372 178 M380 185 L380 177 M388 186 L388 178"/>
      </g>
      <path d="M416 240 L442 240 L442 268 L416 268 Z" stroke-width="0.14"/>
      <path d="M420 246 L438 246 M420 254 L438 254 M420 262 L438 262" stroke-width="0.04"/>
    </g>
    <text x="380" y="100" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">铜柱承露　露和玉屑</text>
    <text x="380" y="112" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">求之愈高　其费愈巨</text>
    <text x="380" y="292" text-anchor="middle" font-size="9" fill="#1B1A17" stroke="none">一柱承露</text>
    <text x="380" y="312" text-anchor="middle" font-size="7.5" fill="#6B655C" stroke="none">费在宫室　不在军旅</text>
  </g>

  <g>
    <rect x="504" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="518" y="84" font-size="10" fill="#8C2E23" stroke="none">三　寶鼎</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M512 272 L724 272" stroke-width="0.12"/>
      <path d="M582 216 L666 216 L654 252 L594 252 Z" stroke-width="0.3"/>
      <path d="M582 216 L594 252 M666 216 L654 252" stroke-width="0.1"/>
      <path d="M578 212 L670 212 L666 220 L582 220 Z" stroke-width="0.2"/>
      <path d="M596 250 L590 268 M652 250 L658 268 M620 252 L620 268" stroke-width="0.22"/>
      <path d="M588 266 L594 266 M616 266 L624 266 M654 266 L660 266" stroke-width="0.12"/>
      <path d="M584 214 L576 206 M576 206 L576 196 L588 196 L588 206" stroke-width="0.22"/>
      <path d="M664 214 L672 206 M672 206 L672 196 L660 196 L660 206" stroke-width="0.22"/>
      <path d="M590 226 L658 226" stroke-width="0.1"/>
      <path d="M596 234 L652 234" stroke-width="0.05"/>
      <g stroke="#8C2E23" stroke-width="0.05">
        <path d="M600 240 L648 240 M604 246 L644 246"/>
      </g>
      <path d="M620 206 L620 214" stroke-width="0.1"/>
      <path d="M560 268 L556 272 M688 268 L692 272" stroke-width="0.05"/>
    </g>
    <text x="618" y="100" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">鼎大异于众　文镂无款识</text>
    <text x="618" y="112" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">鼎至而封禅有器</text>
    <text x="618" y="292" text-anchor="middle" font-size="9" fill="#1B1A17" stroke="none">一鼎之出</text>
    <text x="618" y="312" text-anchor="middle" font-size="7.5" fill="#6B655C" stroke="none">无款识　故其年不可知</text>
  </g>
</svg>
<div style="text-align:center;font-size:11.5px;color:#6B655C;margin-top:2px;letter-spacing:.5px">
第十五回　义理三物：六印并佩、一柱承露、一鼎无识
</div>
</div>
"""

B_HTML = r"""
<div style="max-width:820px;margin:0 auto">
<svg viewBox="0 30 760 364" preserveAspectRatio="xMidYMid meet" style="width:760px;max-width:100%;height:364px;display:block">
  <g>
    <rect x="28" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="42" y="84" font-size="10" fill="#8C2E23" stroke="none">一　竈</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M44 272 L238 272" stroke-width="0.12"/>
      <path d="M78 226 L206 226 L206 268 L78 268 Z" stroke-width="0.3"/>
      <path d="M78 234 L206 234" stroke-width="0.1"/>
      <path d="M70 226 L214 226" stroke-width="0.24"/>
      <path d="M104 248 L104 268 L138 268 L138 248 Q121 238 104 248 Z" stroke-width="0.2"/>
      <path d="M110 262 L110 252 Q121 246 132 252 L132 262" stroke-width="0.1"/>
      <path d="M156 244 L188 244 L188 268 L156 268 Z" stroke-width="0.1"/>
      <path d="M114 200 L170 200 L166 222 Q142 234 118 222 Z" stroke-width="0.28"/>
      <path d="M108 194 L176 194 L176 202 L108 202 Z" stroke-width="0.22"/>
      <path d="M114 208 L170 208" stroke-width="0.06"/>

      <path d="M78 268 L70 271 M206 268 L214 271" stroke-width="0.06"/>
    </g>
    <g fill="#8C2E23" stroke="none">
      <path d="M116 264 C112 256 116 250 113 244 C120 249 119 243 123 238 C127 247 126 254 128 260 C129 264 121 266 116 264 Z"/>
      <path d="M130 264 C127 258 130 253 128 248 C133 252 133 247 136 244 C139 251 137 257 138 262 C138 265 133 265 130 264 Z"/>
    </g>
    <text x="141" y="100" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">祠灶则致物　致物则丹沙化</text>
    <text x="141" y="112" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">天子始亲祠灶</text>
    <text x="141" y="292" text-anchor="middle" font-size="9" fill="#1B1A17" stroke="none">一灶之祠</text>
    <text x="141" y="312" text-anchor="middle" font-size="7.5" fill="#6B655C" stroke="none">先媚其神　后言其物</text>
  </g>

  <g>
    <rect x="266" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="280" y="84" font-size="10" fill="#8C2E23" stroke="none">二　帷</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M280 272 L484 272" stroke-width="0.12"/>
      <path d="M318 268 L318 178 L446 178 L446 268" stroke-width="0.24"/>
      <path d="M310 178 L454 178" stroke-width="0.26"/>
      <path d="M310 178 L304 172 M454 178 L460 172" stroke-width="0.14"/>
      <path d="M326 186 L326 264 Q334 258 342 264 Q350 258 358 264" stroke-width="0.14"/>
      <path d="M342 186 L342 250" stroke-width="0.06"/>
      <path d="M432 186 L432 264 M420 186 L420 252" stroke-width="0.14"/>
      <path d="M398 186 L398 246 Q404 240 410 246" stroke-width="0.1"/>
      <path d="M366 200 L390 200 L390 262 L366 262 Z" stroke-width="0.06"/>
      <path d="M372 210 L384 210 M372 220 L384 220 M372 230 L384 230 M372 240 L384 240 M372 250 L384 250" stroke-width="0.03"/>
      <path d="M366 262 L362 268 M390 262 L394 268" stroke-width="0.06"/>
    </g>
    <text x="380" y="100" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">夜致其貌　自帷中望见</text>
    <text x="380" y="112" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">望见者非见　是其似</text>
    <text x="380" y="292" text-anchor="middle" font-size="9" fill="#1B1A17" stroke="none">一帷之望</text>
    <text x="380" y="312" text-anchor="middle" font-size="7.5" fill="#6B655C" stroke="none">远则似　迫则无</text>
  </g>

  <g>
    <rect x="504" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="518" y="84" font-size="10" fill="#8C2E23" stroke="none">三　烏號</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M512 272 L724 272" stroke-width="0.12"/>
      <path d="M624 178 C588 190 584 240 624 258" stroke-width="0.34"/>
      <path d="M624 178 L624 258" stroke-width="0.2"/>
      <path d="M620 176 L632 176 L632 184 L620 184 Z" stroke-width="0.14"/>
      <path d="M620 252 L632 252 L632 260 L620 260 Z" stroke-width="0.14"/>
      <path d="M596 186 L604 190 M596 250 L604 246" stroke-width="0.06"/>
      <path d="M654 210 L690 210" stroke-width="0.1"/>
      <path d="M654 218 L686 224" stroke-width="0.06"/>
      <path d="M650 200 L650 228" stroke-width="0.05"/>
      <path d="M652 214 L656 214" stroke-width="0.05"/>
    <text x="618" y="100" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">百姓抱弓与胡须而号</text>
    <text x="618" y="112" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">其弓曰乌号　其处曰鼎湖</text>
    <text x="618" y="292" text-anchor="middle" font-size="9" fill="#1B1A17" stroke="none">一弓之号</text>
    <text x="618" y="312" text-anchor="middle" font-size="7.5" fill="#6B655C" stroke="none">仙者去　留其物以系人</text>
  </g>
</svg>
<div style="text-align:center;font-size:11.5px;color:#6B655C;margin-top:2px;letter-spacing:.5px">
第十五回　义理三事：一灶之祠、一帷之望、一弓之号
</div>
</div>
"""


def a():
    return page("印露鼎", "卷二 元狩　第十五回　六印　承露　寶鼎", A_HTML, height=600, tip="三格：六印·承露柱·宝鼎")


def b():
    return page("竈帷弓", "卷二 元狩　第十五回　竈　帷　烏號", B_HTML, height=600, tip="三格：祠灶·帷望·乌号弓")


FIGS = {"lu015-a-sanwu": a, "lu015-b-sanshi": b}

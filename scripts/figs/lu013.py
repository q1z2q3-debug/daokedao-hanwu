# -*- coding: utf-8 -*-
"""HW013《第十三回 漠北》图"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from figlib_page import page

A_HTML = r"""
<div style="max-width:820px;margin:0 auto">
<svg viewBox="0 30 760 364" preserveAspectRatio="xMidYMid meet" style="width:760px;max-width:100%;height:364px;display:block">
  <g>
    <rect x="28" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="42" y="84" font-size="10" fill="#8C2E23" stroke="none">一　武剛車</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M44 272 L238 272" stroke-width="0.12"/>
      <path d="M92 202 L194 202 L194 238 L92 238 Z" stroke-width="0.32"/>
      <path d="M92 210 L194 210" stroke-width="0.08"/>
      <path d="M114 202 L114 238 M136 202 L136 238 M158 202 L158 238 M180 202 L180 238" stroke-width="0.06"/>
      <path d="M88 252 L198 252" stroke-width="0.18"/>
      <circle cx="108" cy="250" r="19" stroke-width="0.32"/>
      <circle cx="108" cy="250" r="4" stroke-width="0.14"/>
      <path d="M108 231 L108 245 M108 255 L108 269 M89 250 L103 250 M113 250 L127 250 M95 237 L103 245 M121 237 L113 245 M95 263 L103 255 M121 263 L113 255" stroke-width="0.05"/>
      <circle cx="180" cy="250" r="19" stroke-width="0.32"/>
      <circle cx="180" cy="250" r="4" stroke-width="0.14"/>
      <path d="M180 231 L180 245 M180 255 L180 269 M161 250 L175 250 M185 250 L199 250 M167 237 L175 245 M193 237 L185 245 M167 263 L175 255 M193 263 L185 255" stroke-width="0.05"/>
      <path d="M96 216 L46 232" stroke-width="0.22"/>
      <path d="M40 226 L52 226 L52 238 L40 238 Z" stroke-width="0.18"/>
      <path d="M46 232 L52 232" stroke-width="0.1"/>
      <path d="M92 238 L82 242 M194 238 L204 242" stroke-width="0.06"/>
    </g>
    <text x="141" y="100" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">两轮一厢　行则为舆</text>
    <text x="141" y="112" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">止则环之　其壁自成</text>
    <text x="141" y="292" text-anchor="middle" font-size="9" fill="#1B1A17" stroke="none">一具武刚</text>
    <text x="141" y="312" text-anchor="middle" font-size="7.5" fill="#6B655C" stroke="none">以车为壁　非以车为攻</text>
  </g>

  <g>
    <rect x="266" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="280" y="84" font-size="10" fill="#8C2E23" stroke="none">二　大司馬</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M280 272 L484 272" stroke-width="0.12"/>
      <path d="M344 232 L418 232 L418 266 L344 266 Z" stroke-width="0.3"/>
      <path d="M344 232 L356 220 L430 220 L418 232" stroke-width="0.24"/>
      <path d="M418 232 L430 220 L430 254 L418 266" stroke-width="0.14"/>
      <path d="M366 220 L396 220 L390 206 L372 206 Z" stroke-width="0.24"/>
      <path d="M372 206 L390 206" stroke-width="0.1"/>
      <path d="M376 206 L376 214 M386 206 L386 214" stroke-width="0.05"/>
      <path d="M352 246 L410 246" stroke-width="0.06"/>
      <path d="M344 266 L336 270 M418 266 L426 270" stroke-width="0.08"/>
      <path d="M360 240 L394 240 L394 260 L360 260 Z" stroke-width="0.2" stroke="#8C2E23"/>
      <path d="M377 240 L377 260 M360 250 L394 250" stroke-width="0.1" stroke="#8C2E23"/>
      <g stroke="#8C2E23" stroke-width="0.06">
        <path d="M364 244 L374 244 M380 244 L390 244 M364 254 L374 254 M380 254 L390 254"/>
      </g>
    </g>
    <text x="380" y="100" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">瓦钮之印　两司马并置</text>
    <text x="380" y="112" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">秩禄与大将军等</text>
    <text x="380" y="292" text-anchor="middle" font-size="9" fill="#1B1A17" stroke="none">一印大司马</text>
    <text x="380" y="312" text-anchor="middle" font-size="7.5" fill="#6B655C" stroke="none">非功等　上意等</text>
  </g>

  <g>
    <rect x="504" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="518" y="84" font-size="10" fill="#8C2E23" stroke="none">三　封土</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M512 272 L724 272" stroke-width="0.12"/>
      <path d="M552 270 L588 214 L646 214 L682 270 Z" stroke-width="0.32"/>
      <path d="M574 232 L660 232" stroke-width="0.12"/>
      <path d="M582 248 L652 248" stroke-width="0.08"/>
      <path d="M588 214 L588 270 M646 214 L646 270" stroke-width="0.05"/>
      <path d="M592 208 L642 208" stroke-width="0.16"/>
      <g stroke="#8C2E23" stroke-width="0.16">
        <path d="M608 200 L626 200 L626 208 L608 208 Z"/>
      </g>
      <path d="M690 270 L690 220 L712 220 L712 270 Z" stroke-width="0.26"/>
      <path d="M690 228 L712 228" stroke-width="0.08"/>
      <g stroke="#8C2E23" stroke-width="0.1">
        <path d="M696 236 L706 236 M696 244 L706 244"/>
      </g>
      <path d="M552 270 L542 273 M682 270 L674 273 M690 270 L684 273 M712 270 L718 273" stroke-width="0.06"/>
    </g>
    <text x="618" y="100" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">积土为坛　石立于其上</text>
    <text x="618" y="112" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">禅姑衍　临翰海</text>
    <text x="618" y="292" text-anchor="middle" font-size="9" fill="#1B1A17" stroke="none">一坛封土</text>
    <text x="618" y="312" text-anchor="middle" font-size="7.5" fill="#6B655C" stroke="none">封非其山　禅非其地</text>
  </g>
</svg>
<div style="text-align:center;font-size:11.5px;color:#6B655C;margin-top:2px;letter-spacing:.5px">
第十三回　义理三物：一具武刚车、一印大司马、一坛封土
</div>
</div>
"""

B_HTML = r"""
<div style="max-width:820px;margin:0 auto">
<svg viewBox="0 30 760 364" preserveAspectRatio="xMidYMid meet" style="width:760px;max-width:100%;height:364px;display:block">
  <g>
    <rect x="28" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="42" y="84" font-size="10" fill="#8C2E23" stroke="none">一　風</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M44 272 L238 272" stroke-width="0.12"/>
      <path d="M112 272 L112 194" stroke-width="0.26"/>
      <path d="M112 194 L120 200" stroke-width="0.16"/>
      <path d="M114 200 L196 208 L186 220 L198 232 L184 242 L114 234 Z" stroke-width="0.26"/>
      <path d="M150 206 L150 232" stroke-width="0.06"/>
      <path d="M170 209 L170 235" stroke-width="0.04"/>
      <g stroke-width="0.06">
        <path d="M60 208 L96 208 M64 220 L100 220 M56 232 L88 232 M64 244 L96 244 M58 256 L84 256"/>
        <path d="M200 214 L228 214 M204 228 L232 228 M198 242 L226 242"/>
      </g>
      <path d="M112 272 L104 275 M112 272 L120 275" stroke-width="0.06"/>
    </g>
    <text x="141" y="100" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">大风起　砂砾击面</text>
    <text x="141" y="112" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">旗折而金鼓不相应</text>
    <text x="141" y="292" text-anchor="middle" font-size="9" fill="#1B1A17" stroke="none">一旗之折</text>
    <text x="141" y="312" text-anchor="middle" font-size="7.5" fill="#6B655C" stroke="none">风不助胡　亦不助汉</text>
  </g>

  <g>
    <rect x="266" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="280" y="84" font-size="10" fill="#8C2E23" stroke="none">二　信城</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M280 272 L484 272" stroke-width="0.12"/>
      <path d="M328 218 L432 218 L432 268 L328 268 Z" stroke-width="0.3"/>
      <path d="M328 226 L432 226" stroke-width="0.14"/>
      <path d="M328 218 L328 208 L336 208 L336 218 M344 218 L344 208 L352 208 L352 218 M360 218 L360 208 L368 208 L368 218 M392 218 L392 208 L400 208 L400 218 M408 218 L408 208 L416 208 L416 218 M424 218 L424 208 L432 208 L432 218" stroke-width="0.16"/>
      <path d="M370 236 L392 236 L392 268 L370 268 Z" stroke-width="0.22"/>
      <path d="M368 232 L394 232" stroke-width="0.1"/>
      <path d="M334 236 L334 264 M424 236 L424 264" stroke-width="0.04"/>
      <path d="M342 250 L362 250" stroke-width="0.05"/>
      <g stroke="#8C2E23" stroke-width="0.22">
        <path d="M376 264 Q370 252 378 240 Q384 250 382 264"/>
        <path d="M386 264 Q392 250 388 238"/>
      </g>
      <path d="M328 268 L320 271 M432 268 L440 271" stroke-width="0.06"/>
    </g>
    <text x="380" y="100" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">城有其粟　粟有其囷</text>
    <text x="380" y="112" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">留一日而还　悉烧其余</text>
    <text x="380" y="292" text-anchor="middle" font-size="9" fill="#1B1A17" stroke="none">一城之火</text>
    <text x="380" y="312" text-anchor="middle" font-size="7.5" fill="#6B655C" stroke="none">不遗于敌　不资于后</text>
  </g>

  <g>
    <rect x="504" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="518" y="84" font-size="10" fill="#8C2E23" stroke="none">三　翰海</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M512 272 L724 272" stroke-width="0.12"/>
      <path d="M522 206 L714 206" stroke-width="0.12"/>
      <path d="M540 232 Q562 224 584 232 Q606 240 628 232 Q650 224 672 232 Q694 240 712 232" stroke-width="0.2"/>
      <path d="M540 244 Q562 236 584 244 Q606 252 628 244 Q650 236 672 244 Q694 252 712 244" stroke-width="0.2"/>
      <path d="M540 256 Q562 248 584 256 Q606 264 628 256 Q650 248 672 256 Q694 264 712 256" stroke-width="0.14"/>
      <path d="M540 268 Q562 260 584 268 Q606 276 628 268 Q650 260 672 268 Q694 276 712 268" stroke-width="0.1"/>
      <path d="M552 238 Q566 232 580 238" stroke-width="0.05"/>
      <path d="M596 250 Q610 244 624 250" stroke-width="0.05"/>
      <path d="M648 262 Q662 256 676 262" stroke-width="0.04"/>
      <path d="M556 272 L556 224 M561 272 L561 218 M566 272 L566 228 M571 272 L571 232" stroke-width="0.1"/>
      <path d="M552 226 L556 218 M557 220 L561 212 M562 230 L566 222 M567 234 L571 226" stroke-width="0.08"/>
      <path d="M668 272 L668 226 M673 272 L673 220 M678 272 L678 230 M683 272 L683 234" stroke-width="0.1"/>
      <path d="M664 228 L668 220 M669 222 L673 214 M674 232 L678 224 M679 236 L683 228" stroke-width="0.08"/>
      <path d="M512 272 L504 275 M724 272 L732 275" stroke-width="0.06"/>
    </g>
    <text x="618" y="100" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">泽在其北　苇生于其侧</text>
    <text x="618" y="112" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">临此而还　汉兵之极</text>
    <text x="618" y="292" text-anchor="middle" font-size="9" fill="#1B1A17" stroke="none">一泽临海</text>
    <text x="618" y="312" text-anchor="middle" font-size="7.5" fill="#6B655C" stroke="none">翰海者泽也　非海</text>
  </g>
</svg>
<div style="text-align:center;font-size:11.5px;color:#6B655C;margin-top:2px;letter-spacing:.5px">
第十三回　义理三事：一旗之折、一城之火、一泽临海
</div>
</div>
"""


def a():
    return page("車印壇", "卷二 元狩　第十三回　武剛車　大司馬　封土", A_HTML, height=600, tip="三格：武刚车·大司马印·封土")


def b():
    return page("旗城海", "卷二 元狩　第十三回　風　信城　翰海", B_HTML, height=600, tip="三格：风旗·信城·翰海")


FIGS = {"lu013-a-sanwu": a, "lu013-b-sanshi": b}

# -*- coding: utf-8 -*-
"""HW005《第五回 馬邑》图"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from figlib_page import page

A_HTML = r"""
<div style="max-width:820px;margin:0 auto">
<svg viewBox="0 30 760 364" preserveAspectRatio="xMidYMid meet" style="width:760px;max-width:100%;height:364px;display:block">
  <g>
    <rect x="28" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="42" y="84" font-size="10" fill="#8C2E23" stroke="none">一　朝議</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M44 272 L238 272" stroke-width="0.12"/>
      <path d="M74 256 L208 256 L208 268 L74 268 Z" stroke-width="0.28"/>
      <path d="M82 268 L82 272 M200 268 L200 272" stroke-width="0.12"/>
      <path d="M90 168 L130 168 L130 256 L90 256 Z" stroke-width="0.3"/>
      <path d="M92 174 L128 174 L128 254 L92 254" stroke-width="0.05"/>
      <path d="M98 188 L122 188 M98 202 L124 202 M98 216 L122 216 M98 230 L124 230" stroke-width="0.12"/>
      <g stroke="#8C2E23" stroke-width="0.14">
        <path d="M99 236 L117 236 L117 248 L99 248 Z"/>
        <path d="M104 240 L112 240 M108 238 L108 246" stroke-width="0.07"/>
      </g>
      <path d="M128 168 Q133 164 138 168" stroke-width="0.08"/>
      <path d="M146 168 L186 168 L186 256 L146 256 Z" stroke-width="0.3"/>
      <path d="M148 174 L184 174 L184 254 L148 254" stroke-width="0.05"/>
      <path d="M154 188 L178 188 M154 202 L180 202 M154 216 L178 216 M154 230 L180 230" stroke-width="0.12"/>
      <path d="M184 168 Q189 164 194 168" stroke-width="0.08"/>
    </g>
    <text x="141" y="100" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">兩牘相向　一言擊一言守</text>
    <text x="141" y="112" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">牘同　而押不同</text>
    <text x="141" y="292" text-anchor="middle" font-size="9" fill="#1B1A17" stroke="none">一纸朝议</text>
    <text x="141" y="312" text-anchor="middle" font-size="7.5" fill="#6B655C" stroke="none">众附其守　帝从其攻</text>
  </g>

  <g>
    <rect x="266" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="280" y="84" font-size="10" fill="#8C2E23" stroke="none">二　千金</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M280 272 L484 272" stroke-width="0.12"/>
      <path d="M356 214 Q352 204 360 200 Q368 197 376 200 Q384 197 392 200 Q400 197 404 204 L400 214" stroke-width="0.2"/>
      <path d="M356 214 Q336 226 330 244 Q326 262 352 266 L404 266 Q432 262 430 244 Q424 226 400 214" stroke-width="0.32"/>
      <path d="M350 236 Q344 250 352 260" stroke-width="0.05"/>
      <path d="M408 236 Q414 250 406 260" stroke-width="0.05"/>
      <path d="M352 216 L408 216 M354 221 L406 221" stroke-width="0.16"/>
      <path d="M368 221 Q364 230 368 237 M392 221 Q396 230 392 237" stroke-width="0.12"/>
      <path d="M376 218 L376 224 M384 218 L384 224" stroke-width="0.06"/>
      <path d="M412 268 L470 268" stroke-width="0.2"/>
      <ellipse cx="424" cy="262" rx="15" ry="5" stroke-width="0.24"/>
      <ellipse cx="448" cy="262" rx="15" ry="5" stroke-width="0.24"/>
      <path d="M412 256 L470 256" stroke-width="0.06"/>
      <ellipse cx="436" cy="251" rx="15" ry="5" stroke-width="0.24"/>
      <ellipse cx="460" cy="251" rx="15" ry="5" stroke-width="0.24"/>
      <path d="M424 249 L456 249" stroke-width="0.04"/>
      <path d="M440 262 L452 262 M446 259 L446 265" stroke-width="0.06"/>
    </g>
    <text x="380" y="100" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">一囊千金　行於私室</text>
    <text x="380" y="112" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">金可易口　不易法</text>
    <text x="380" y="292" text-anchor="middle" font-size="9" fill="#1B1A17" stroke="none">一囊千金</text>
    <text x="380" y="312" text-anchor="middle" font-size="7.5" fill="#6B655C" stroke="none">赂行于下　诛出于上</text>
  </g>

  <g>
    <rect x="504" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="518" y="84" font-size="10" fill="#8C2E23" stroke="none">三　漢節</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M512 272 L724 272" stroke-width="0.12"/>
      <path d="M600 152 L600 264 M608 152 L608 264" stroke-width="0.3"/>
      <path d="M600 152 L608 152" stroke-width="0.2"/>
      <path d="M598 180 L610 180 L610 186 L598 186 Z" stroke-width="0.24"/>
      <path d="M598 208 L610 208 L610 214 L598 214 Z" stroke-width="0.24"/>
      <path d="M598 236 L610 236 L610 242 L598 242 Z" stroke-width="0.24"/>
      <path d="M598 264 L610 264 L608 270 L600 270 Z" stroke-width="0.22"/>
      <path d="M610 156 Q634 160 640 182 Q644 202 634 214" stroke-width="0.18"/>
      <path d="M610 160 Q638 166 646 190 Q650 208 638 220" stroke-width="0.14"/>
      <path d="M610 164 Q632 172 636 194 Q638 212 626 224" stroke-width="0.1"/>
      <path d="M610 170 Q624 178 626 196 Q626 210 618 220" stroke-width="0.07"/>
      <path d="M634 214 L632 226 M638 220 L637 232 M626 224 L623 234 M618 220 L615 230" stroke-width="0.12"/>
    </g>
    <text x="618" y="100" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">竹柄三節　旄垂於側</text>
    <text x="618" y="112" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">節在　則入敵境如入其庭</text>
    <text x="618" y="292" text-anchor="middle" font-size="9" fill="#1B1A17" stroke="none">一柄汉节</text>
    <text x="618" y="312" text-anchor="middle" font-size="7.5" fill="#6B655C" stroke="none">以使为间　节为其名</text>
  </g>
</svg>
<div style="text-align:center;font-size:11.5px;color:#6B655C;margin-top:2px;letter-spacing:.5px">
第五回　义理三物：一纸朝议、一囊千金、一柄汉节
</div>
</div>
"""

B_HTML = r"""
<div style="max-width:820px;margin:0 auto">
<svg viewBox="0 30 760 364" preserveAspectRatio="xMidYMid meet" style="width:760px;max-width:100%;height:364px;display:block">
  <g>
    <rect x="28" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="42" y="84" font-size="10" fill="#8C2E23" stroke="none">一　馬邑</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M44 272 L238 272" stroke-width="0.12"/>
      <path d="M72 204 L210 204 L210 266 L72 266 Z" stroke-width="0.32"/>
      <path d="M78 216 L204 216 M78 232 L204 232 M78 248 L204 248" stroke-width="0.06"/>
      <path d="M72 204 L72 190 L86 190 L86 204 M98 204 L98 190 L112 190 L112 204 M124 204 L124 190 L138 190 L138 204 M150 204 L150 190 L164 190 L164 204 M176 204 L176 190 L190 190 L190 204 M198 204 L198 192 L210 192 L210 204" stroke-width="0.24"/>
      <path d="M126 266 L126 228 Q141 216 156 228 L156 266" stroke-width="0.28"/>
      <path d="M131 266 L131 230 M151 266 L151 230" stroke-width="0.06"/>
      <path d="M72 266 L64 270 M210 266 L218 270" stroke-width="0.08"/>
      <path d="M96 236 L96 222 M108 236 L108 222 M174 236 L174 222 M186 236 L186 222" stroke-width="0.05"/>
    </g>
    <text x="141" y="100" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">六垛　一門　門不閉</text>
    <text x="141" y="112" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">以城為餌　則門不敢閉</text>
    <text x="141" y="292" text-anchor="middle" font-size="9" fill="#1B1A17" stroke="none">一城马邑</text>
    <text x="141" y="312" text-anchor="middle" font-size="7.5" fill="#6B655C" stroke="none">城不改　而长吏死</text>
  </g>

  <g>
    <rect x="266" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="280" y="84" font-size="10" fill="#8C2E23" stroke="none">二　空谷</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M280 272 L484 272" stroke-width="0.12"/>
      <path d="M284 272 Q316 234 334 198 L342 198" stroke-width="0.3"/>
      <path d="M342 198 L342 206 Q330 232 310 272" stroke-width="0.16"/>
      <path d="M480 272 Q448 234 430 198 L422 198" stroke-width="0.3"/>
      <path d="M422 198 L422 206 Q434 232 454 272" stroke-width="0.16"/>
      <path d="M342 198 L422 198" stroke-width="0.06"/>
      <path d="M348 208 Q340 226 332 250 M356 208 Q352 230 348 256" stroke-width="0.03"/>
      <path d="M416 208 Q424 226 432 250 M408 208 Q412 230 416 256" stroke-width="0.03"/>
      <path d="M358 266 L394 266 M362 248 L390 248 M366 232 L386 232" stroke-width="0.05"/>
      <path d="M368 272 L364 264 M384 272 L388 264" stroke-width="0.14"/>
      <path d="M372 240 L380 240 M370 256 L382 256" stroke-width="0.08"/>
      <path d="M298 268 L304 254 M312 264 L316 252 M462 268 L456 254 M448 264 L444 252" stroke-width="0.06"/>
    </g>
    <text x="380" y="100" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">兩山夾口　口狹腹寬</text>
    <text x="380" y="112" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">轍在　而車不返</text>
    <text x="380" y="292" text-anchor="middle" font-size="9" fill="#1B1A17" stroke="none">一谷空出</text>
    <text x="380" y="312" text-anchor="middle" font-size="7.5" fill="#6B655C" stroke="none">伏者尽出　谷遂空</text>
  </g>

  <g>
    <rect x="504" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="518" y="84" font-size="10" fill="#8C2E23" stroke="none">三　泄謀</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M512 272 L724 272" stroke-width="0.12"/>
      <path d="M566 178 L578 178 L578 258 L566 258 Z" stroke-width="0.24"/>
      <path d="M584 176 L596 176 L596 258 L584 258 Z" stroke-width="0.24"/>
      <path d="M602 178 L614 178 L614 258 L602 258 Z" stroke-width="0.24"/>
      <path d="M620 176 L632 176 L632 258 L620 258 Z" stroke-width="0.24"/>
      <path d="M638 178 L650 178 L650 258 L638 258 Z" stroke-width="0.24"/>
      <path d="M656 180 L668 180 L668 256 L656 256 Z" stroke-width="0.24"/>
      <path d="M580 196 L640 196" stroke-width="0.16"/>
      <path d="M580 224 L640 224" stroke-width="0.16"/>
      <path d="M644 196 L656 198" stroke-width="0.16"/>
      <path d="M646 224 L654 226" stroke-width="0.16"/>
      <path d="M572 206 L576 206 M590 202 L594 202 M608 206 L612 206 M626 202 L630 202 M578 240 L582 240 M596 244 L600 244 M614 240 L618 240 M632 244 L636 244" stroke-width="0.05"/>
      <path d="M676 252 L698 252 L698 266 L676 266 Z" stroke-width="0.22"/>
      <path d="M684 259 L690 259" stroke-width="0.06"/>
      <path d="M690 244 L688 252 M694 246 L694 252" stroke-width="0.08"/>
    </g>
    <text x="618" y="100" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">繩解　封泥落於側</text>
    <text x="618" y="112" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">牒在　而謀已出</text>
    <text x="618" y="292" text-anchor="middle" font-size="9" fill="#1B1A17" stroke="none">一牒泄谋</text>
    <text x="618" y="312" text-anchor="middle" font-size="7.5" fill="#6B655C" stroke="none">一吏之口　重于万甲</text>
  </g>
</svg>
<div style="text-align:center;font-size:11.5px;color:#6B655C;margin-top:2px;letter-spacing:.5px">
第五回　义理三事：一城马邑、一谷空出、一牒泄谋
</div>
</div>
"""


def a():
    return page("議金節", "卷一 建元　第五回　朝議　千金　漢節", A_HTML, height=600, tip="三格：朝议·千金·汉节")


def b():
    return page("邑谷牒", "卷一 建元　第五回　馬邑　空谷　泄謀", B_HTML, height=600, tip="三格：马邑·空谷·泄谋")


FIGS = {"lu005-a-sanwu": a, "lu005-b-sanshi": b}

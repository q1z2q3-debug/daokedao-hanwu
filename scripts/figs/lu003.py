# -*- coding: utf-8 -*-
"""HW003《第三回 東甌》图"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from figlib_page import page

A_HTML = r"""
<div style="max-width:820px;margin:0 auto">
<svg viewBox="0 30 760 364" preserveAspectRatio="xMidYMid meet" style="width:760px;max-width:100%;height:364px;display:block">
  <g>
    <rect x="28" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="42" y="84" font-size="10" fill="#8C2E23" stroke="none">一　兵符</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M44 272 L238 272" stroke-width="0.12"/>
      <path d="M96 202 L128 202 L128 262 L96 262 Z" stroke-width="0.3"/>
      <path d="M128 202 L128 214 L120 220 L128 226 L120 232 L128 238 L120 244 L128 250 L128 262" stroke-width="0.28"/>
      <path d="M152 202 L184 202 L184 262 L152 262 Z" stroke-width="0.3"/>
      <path d="M152 202 L152 214 L160 220 L152 226 L160 232 L152 238 L160 244 L152 250 L152 262" stroke-width="0.28"/>
      <path d="M104 216 L120 216 M104 232 L120 232 M104 248 L120 248" stroke-width="0.06"/>
      <path d="M160 216 L176 216 M160 232 L176 232 M160 248 L176 248" stroke-width="0.06"/>
      <path d="M100 202 L124 202 M156 202 L180 202" stroke-width="0.1"/>
      <path d="M134 232 L146 232" stroke-width="0.1" stroke-dasharray="2 3"/>
    </g>
    <text x="141" y="100" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">兩半　相齒　合而後發</text>
    <text x="141" y="112" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">一齒之差　則兵不出</text>
    <text x="141" y="292" text-anchor="middle" font-size="9" fill="#1B1A17" stroke="none">一具兵符</text>
    <text x="141" y="312" text-anchor="middle" font-size="7.5" fill="#6B655C" stroke="none">左在朝　右在郡</text>
  </g>

  <g>
    <rect x="266" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="280" y="84" font-size="10" fill="#8C2E23" stroke="none">二　漢節</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M280 272 L484 272" stroke-width="0.12"/>
      <path d="M366 272 L366 200 M374 272 L374 200" stroke-width="0.3"/>
      <path d="M366 252 L374 252 M366 238 L374 238 M366 224 L374 224" stroke-width="0.14"/>
      <path d="M362 200 L378 200 L378 190 L362 190 Z" stroke-width="0.3"/>
      <path d="M364 190 L364 182 M376 190 L376 182" stroke-width="0.12"/>
      <path d="M362 184 L378 184" stroke-width="0.16"/>
      <g stroke-width="0.1">
        <path d="M378 196 Q392 212 388 236"/>
        <path d="M378 200 Q396 216 394 240"/>
        <path d="M378 204 Q400 220 400 242"/>
      </g>
      <path d="M388 236 L386 244 M394 240 L392 248 M400 242 L398 250" stroke-width="0.08"/>
      <path d="M366 272 L362 276 M374 272 L378 276" stroke-width="0.06"/>
    </g>
  </g>
      <path d="M366 246 L370 252 M390 246 L386 252" stroke-width="0.08"/>
      <path d="M378 268 L374 272 M382 268 L386 272" stroke-width="0.06"/>
    </g>
    <text x="380" y="100" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">一柄　三節　垂旄</text>
    <text x="380" y="112" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">非符而其行如符</text>
    <text x="380" y="292" text-anchor="middle" font-size="9" fill="#1B1A17" stroke="none">一枚汉节</text>
    <text x="380" y="312" text-anchor="middle" font-size="7.5" fill="#6B655C" stroke="none">持節發兵　一使之身</text>
  </g>

  <g>
    <rect x="504" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="518" y="84" font-size="10" fill="#8C2E23" stroke="none">三　浮海</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M512 272 L724 272" stroke-width="0.12"/>
      <path d="M566 230 L692 226" stroke-width="0.3"/>
      <path d="M566 230 L566 250 L572 256 L676 254 L692 226" stroke-width="0.32"/>
      <path d="M692 226 Q698 220 700 214" stroke-width="0.3"/>
      <path d="M572 236 L688 232" stroke-width="0.07"/>
      <path d="M578 244 L674 242" stroke-width="0.05"/>
      <path d="M620 230 L620 198" stroke-width="0.24"/>
      <path d="M610 202 L630 202" stroke-width="0.16"/>
      <path d="M620 198 L620 192" stroke-width="0.06"/>
      <path d="M592 234 L580 250 M620 236 L620 254 M648 234 L660 250" stroke-width="0.12"/>
      <path d="M556 240 Q566 232 578 230" stroke-width="0.05" stroke-dasharray="2 3"/>
      <path d="M706 214 Q712 228 710 242" stroke-width="0.05" stroke-dasharray="2 3"/>
    </g>
  </g>
  </g>
    <text x="618" y="100" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">一槳　一桅　無帆</text>
    <text x="618" y="112" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">其至在天　不在人</text>
    <text x="618" y="292" text-anchor="middle" font-size="9" fill="#1B1A17" stroke="none">一具海舟</text>
    <text x="618" y="312" text-anchor="middle" font-size="7.5" fill="#6B655C" stroke="none">浮海而救　兵未至</text>
  </g>
</svg>
<div style="text-align:center;font-size:11.5px;color:#6B655C;margin-top:2px;letter-spacing:.5px">
第三回　名物三事：一具兵符、一枚汉节、一具海舟
</div>
</div>
"""

B_HTML = r"""
<div style="max-width:820px;margin:0 auto">
<svg viewBox="0 30 760 364" preserveAspectRatio="xMidYMid meet" style="width:760px;max-width:100%;height:364px;display:block">
  <g>
    <rect x="28" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="42" y="84" font-size="10" fill="#8C2E23" stroke="none">一　圍</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M44 272 L238 272" stroke-width="0.12"/>
      <ellipse cx="141" cy="234" rx="86" ry="46" stroke-width="0.22" stroke-dasharray="5 4"/>
      <ellipse cx="141" cy="234" rx="78" ry="39" stroke-width="0.1" stroke-dasharray="5 4"/>
      <path d="M104 208 L178 208 L178 262 L104 262 Z" stroke-width="0.32"/>
      <path d="M104 208 L104 198 L114 198 L114 208 L124 208 L124 198 L134 198 L134 208 L144 208 L144 198 L154 198 L154 208 L164 208 L164 198 L178 198 L178 208" stroke-width="0.22"/>
      <path d="M134 262 L134 234 L148 234 L148 262" stroke-width="0.26"/>
      <path d="M134 240 L148 240" stroke-width="0.1"/>
      <path d="M110 216 L110 256 M172 216 L172 256" stroke-width="0.06"/>
      <path d="M96 240 L100 240 M182 240 L186 240 M141 194 L141 200 M141 268 L141 274" stroke-width="0.1"/>
    </g>
    <text x="141" y="100" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">一城在中　一圍在外</text>
    <text x="141" y="112" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">圍者不攻　攻者不入</text>
    <text x="141" y="292" text-anchor="middle" font-size="9" fill="#1B1A17" stroke="none">一围之城</text>
    <text x="141" y="312" text-anchor="middle" font-size="7.5" fill="#6B655C" stroke="none">閩越圍東甌　城不閉</text>
  </g>

  <g>
    <rect x="266" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="280" y="84" font-size="10" fill="#8C2E23" stroke="none">二　徙</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M280 272 L484 272" stroke-width="0.12"/>
      <path d="M348 240 L348 268 M416 240 L416 268" stroke-width="0.04"/>
      <path d="M352 226 L412 226 L412 250 L352 250 Z" stroke-width="0.3"/>
      <path d="M356 230 L408 230 L408 246 L356 246" stroke-width="0.06"/>
      <path d="M356 250 L356 262 L408 262 L408 250" stroke-width="0.22"/>
      <circle cx="400" cy="262" r="13" stroke-width="0.32"/>
      <circle cx="400" cy="262" r="4" stroke-width="0.12"/>
      <circle cx="366" cy="260" r="11" stroke-width="0.22"/>
      <circle cx="366" cy="260" r="3.4" stroke-width="0.1"/>
      <path d="M351 262 L413 262" stroke-width="0.08"/>
      <path d="M352 236 L322 240 L316 236" stroke-width="0.24"/>
      <path d="M316 228 L316 246" stroke-width="0.18"/>
      <path d="M360 226 Q362 216 370 218 Q376 220 374 226" stroke-width="0.18"/>
      <path d="M380 226 Q382 214 390 216 Q398 218 396 226" stroke-width="0.18"/>
      <path d="M366 218 L384 216" stroke-width="0.08"/>
    </g>
    <text x="380" y="100" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">一車　兩輪　三囊</text>
    <text x="380" y="112" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">其載不重　其行千里</text>
    <text x="380" y="292" text-anchor="middle" font-size="9" fill="#1B1A17" stroke="none">一具行車</text>
    <text x="380" y="312" text-anchor="middle" font-size="7.5" fill="#6B655C" stroke="none">舉國内徙　處江淮間</text>
  </g>

  <g>
    <rect x="504" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="518" y="84" font-size="10" fill="#8C2E23" stroke="none">三　空井</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M512 272 L724 272" stroke-width="0.12"/>
      <path d="M580 236 L656 236 L656 242 L580 242 Z" stroke-width="0.3"/>
      <path d="M586 242 L586 268 M606 242 L606 268 M630 242 L630 268 M650 242 L650 268" stroke-width="0.2"/>
      <path d="M586 268 L586 272 M650 268 L650 272" stroke-width="0.1"/>
      <path d="M604 236 L604 226 L632 226 L632 236" stroke-width="0.14"/>
      <path d="M604 230 L632 230" stroke-width="0.06"/>
      <path d="M612 242 L624 242 L624 252 L612 252 Z" stroke-width="0.12"/>
      <path d="M612 242 L624 252 M624 242 L612 252" stroke-width="0.04"/>
      <path d="M600 228 L600 204 M636 228 L636 204" stroke-width="0.22"/>
      <path d="M594 204 L642 204" stroke-width="0.26"/>
      <path d="M594 210 L642 210" stroke-width="0.1"/>
      <path d="M612 204 L612 212 L624 212 L624 204 Z" stroke-width="0.14"/>
      <path d="M618 212 L618 240" stroke-width="0.12"/>
      <path d="M615 240 Q618 246 621 240" stroke-width="0.1"/>
      <path d="M596 250 L640 250" stroke-width="0.04"/>
      <path d="M584 268 L580 272 M652 268 L656 272" stroke-width="0.06"/>
    </g>
  </g>
    <text x="618" y="100" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">欄在　綆在　而無汲者</text>
    <text x="618" y="112" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">井不改　其水為死水</text>
    <text x="618" y="292" text-anchor="middle" font-size="9" fill="#1B1A17" stroke="none">一口空井</text>
    <text x="618" y="312" text-anchor="middle" font-size="7.5" fill="#6B655C" stroke="none">其地空　其城為墟</text>
  </g>
</svg>
<div style="text-align:center;font-size:11.5px;color:#6B655C;margin-top:2px;letter-spacing:.5px">
第三回　义理三事：一围之城、一具行车、一口空井
</div>
</div>
"""


def a():
    return page("符節舟", "卷一 建元　第三回　兵符　漢節　浮海", A_HTML, height=600, tip="三格：兵符·汉节·海舟")


def b():
    return page("圍徙空", "卷一 建元　第三回　圍　徙　空井", B_HTML, height=600, tip="三格：围·徙·空井")


FIGS = {"lu003-a-sanwu": a, "lu003-b-sanshi": b}

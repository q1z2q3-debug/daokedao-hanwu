# -*- coding: utf-8 -*-
"""HW002《第二回 儒術》图"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from figlib_page import page

A_HTML = r"""
<div style="max-width:820px;margin:0 auto">
<svg viewBox="0 30 760 364" preserveAspectRatio="xMidYMid meet" style="width:760px;max-width:100%;height:364px;display:block">
  <g>
    <rect x="28" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="42" y="84" font-size="10" fill="#8C2E23" stroke="none">一　對策</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M44 272 L238 272" stroke-width="0.12"/>
      <path d="M104 190 L120 190 L120 268 L104 268 Z" stroke-width="0.28"/>
      <path d="M126 190 L142 190 L142 268 L126 268 Z" stroke-width="0.28"/>
      <path d="M148 190 L164 190 L164 268 L148 268 Z" stroke-width="0.28"/>
      <path d="M170 190 L186 190 L186 268 L170 268 Z" stroke-width="0.28"/>
      <path d="M100 214 L190 214 M100 248 L190 248" stroke-width="0.18"/>
      <path d="M104 214 L100 214 M104 248 L100 248 M186 214 L190 214 M186 248 L190 248" stroke-width="0.1"/>
      <path d="M108 196 L108 264 M130 196 L130 264 M152 196 L152 264 M174 196 L174 264" stroke-width="0.05"/>
      <path d="M112 200 L112 210 M134 200 L134 210 M156 200 L156 210 M178 200 L178 210" stroke-width="0.04"/>
      <path d="M104 268 L100 272 M186 268 L190 272" stroke-width="0.06"/>
    </g>
    <text x="141" y="100" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">四行　兩繩　一策</text>
    <text x="141" y="112" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">其言百　而其歸一</text>
    <text x="141" y="292" text-anchor="middle" font-size="9" fill="#1B1A17" stroke="none">一束对策</text>
    <text x="141" y="312" text-anchor="middle" font-size="7.5" fill="#6B655C" stroke="none">百余人至　第其高下</text>
  </g>

  <g>
    <rect x="266" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="280" y="84" font-size="10" fill="#8C2E23" stroke="none">二　堂圖</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1" transform="translate(-238 0)">
      <path d="M280 272 L484 272" stroke-width="0.12"/>
      <path d="M580 188 L664 188 L664 258 L580 258 Z" stroke-width="0.3"/>
      <path d="M588 196 L656 196 L656 250 L588 250" stroke-width="0.08"/>
      <path d="M604 196 L604 250 M640 196 L640 250 M588 208 L656 208 M588 238 L656 238" stroke-width="0.06"/>
      <path d="M588 222 L600 222 M644 222 L656 222" stroke-width="0.1"/>
      <path d="M610 214 L610 230 L634 230 L634 214 Z" stroke-width="0.2"/>
      <path d="M610 222 L634 222" stroke-width="0.04"/>
      <path d="M604 240 L610 240 M634 240 L640 240" stroke-width="0.1"/>
      <path d="M596 258 L596 266 M648 258 L648 266" stroke-width="0.08"/>
      <path d="M580 258 L576 264 M664 258 L668 264" stroke-width="0.06"/>
    </g>
    <text x="380" y="100" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">方　四門　一室在中</text>
    <text x="380" y="112" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">堂未立　而其圖已具</text>
    <text x="380" y="292" text-anchor="middle" font-size="9" fill="#1B1A17" stroke="none">一具堂图</text>
    <text x="380" y="312" text-anchor="middle" font-size="7.5" fill="#6B655C" stroke="none">立明堂　以朝諸侯</text>
  </g>

  <g>
    <rect x="504" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="518" y="84" font-size="10" fill="#8C2E23" stroke="none">三　博士印</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M512 272 L724 272" stroke-width="0.12"/>
      <path d="M588 234 L652 234 L652 268 L588 268 Z" stroke-width="0.32"/>
      <path d="M598 234 Q620 216 642 234" stroke-width="0.2"/>
      <path d="M600 234 L600 224 M640 234 L640 224" stroke-width="0.14"/>
      <path d="M594 238 L646 238 M594 242 L646 242" stroke-width="0.04"/>
      <path d="M588 251 L652 251 M620 234 L620 268" stroke-width="0.1"/>
      <path d="M600 258 L610 246 M630 258 L640 246" stroke-width="0.03"/>
      <g stroke="#8C2E23" stroke-width="0.14">
        <path d="M664 244 L676 244 L676 256 L664 256 Z"/>
      </g>
      <path d="M586 268 L582 272 M654 268 L658 272" stroke-width="0.06"/>
    </g>
    <text x="618" y="100" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">橋鈕　方　界格</text>
    <text x="618" y="112" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">官之名　非學之名</text>
    <text x="618" y="292" text-anchor="middle" font-size="9" fill="#1B1A17" stroke="none">一枚博士印</text>
    <text x="618" y="312" text-anchor="middle" font-size="7.5" fill="#6B655C" stroke="none">景帝之世　仲舒為博士</text>
  </g>
</svg>
<div style="text-align:center;font-size:11.5px;color:#6B655C;margin-top:2px;letter-spacing:.5px">
第二回　名物三事：一束对策、一具堂图、一枚博士印
</div>
</div>
"""

B_HTML = r"""
<div style="max-width:820px;margin:0 auto">
<svg viewBox="0 30 760 364" preserveAspectRatio="xMidYMid meet" style="width:760px;max-width:100%;height:364px;display:block">
  <g>
    <rect x="28" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="42" y="84" font-size="10" fill="#8C2E23" stroke="none">一　三復</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M44 272 L238 272" stroke-width="0.12"/>
      <path d="M104 186 L160 186 L160 244 L104 244 Z" stroke-width="0.24"/>
      <path d="M132 190 L188 190 L188 248 L132 248 Z" stroke-width="0.24"/>
      <path d="M160 196 L216 196 L216 254 L160 254 Z" stroke-width="0.3"/>
      <path d="M108 194 L108 238 M136 198 L136 242 M164 204 L164 248" stroke-width="0.04"/>
      <path d="M104 214 L216 214 M104 232 L216 232" stroke-width="0.05"/>
      <path d="M104 244 L100 248 M216 254 L220 258" stroke-width="0.06"/>
    </g>
    <text x="141" y="100" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">三牘　一疊　後者在前</text>
    <text x="141" y="112" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">三復而其歸一</text>
    <text x="141" y="292" text-anchor="middle" font-size="9" fill="#1B1A17" stroke="none">三具策牍</text>
    <text x="141" y="312" text-anchor="middle" font-size="7.5" fill="#6B655C" stroke="none">一問而三對　對愈詳</text>
  </g>

  <g>
    <rect x="266" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="280" y="84" font-size="10" fill="#8C2E23" stroke="none">二　未立</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1" transform="translate(-238 0)">
      <path d="M280 272 L484 272" stroke-width="0.12"/>
      <path d="M558 258 L674 258 L674 268 L558 268 Z" stroke-width="0.3"/>
      <path d="M568 250 L664 250 L664 258 L568 258 Z" stroke-width="0.26"/>
      <path d="M578 242 L654 242 L654 250 L578 250 Z" stroke-width="0.24"/>
      <path d="M588 234 L606 234 L606 242 L588 242 Z" stroke-width="0.24"/>
      <path d="M644 234 L662 234 L662 242 L644 242 Z" stroke-width="0.24"/>
      <path d="M590 234 L590 194 L600 194 L600 234" stroke-width="0.3"/>
      <path d="M648 234 L648 194 L658 194 L658 234" stroke-width="0.3"/>
      <path d="M593 200 L593 228 M655 200 L655 228" stroke-width="0.06"/>
      <path d="M600 198 L618 198 M640 198 L658 198" stroke-width="0.2"/>
      <path d="M600 204 L618 204 M640 204 L658 204" stroke-width="0.2"/>
      <path d="M590 194 L590 188 M658 194 L658 188" stroke-width="0.06"/>
      <path d="M558 268 L554 272 M674 268 L678 272" stroke-width="0.06"/>
    </g>
    <text x="380" y="100" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">三階　四礎　而無其頂</text>
    <text x="380" y="112" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">梁不交　故堂不成</text>
    <text x="380" y="292" text-anchor="middle" font-size="9" fill="#1B1A17" stroke="none">一具堂基</text>
    <text x="380" y="312" text-anchor="middle" font-size="7.5" fill="#6B655C" stroke="none">請立而未立　其議先折</text>
  </g>

  <g>
    <rect x="504" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="518" y="84" font-size="10" fill="#8C2E23" stroke="none">三　折簡</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M512 272 L724 272" stroke-width="0.12"/>
      <path d="M592 192 L656 192 L656 226 L648 230 L592 224 Z" stroke-width="0.32"/>
      <path d="M596 197 L596 219 M608 197 L608 220 M620 197 L620 221 M632 197 L632 222 M644 197 L644 222" stroke-width="0.05"/>
      <path d="M592 238 L640 234 L656 238 L656 268 L592 268 Z" stroke-width="0.32"/>
      <path d="M596 243 L596 263 M608 242 L608 263 M620 242 L620 263 M632 241 L632 263 M644 240 L644 263" stroke-width="0.05"/>
      <path d="M594 232 L614 231 M630 231 L652 232" stroke-width="0.05"/>
      <g stroke="#8C2E23" stroke-width="0.12">
        <path d="M578 210 L586 202"/>
      </g>
      <path d="M592 268 L588 272 M656 268 L660 272" stroke-width="0.06"/>
    </g>
    <text x="618" y="100" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">一簡中斷　兩段相去</text>
    <text x="618" y="112" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">斷者其位　存者其字</text>
    <text x="618" y="292" text-anchor="middle" font-size="9" fill="#1B1A17" stroke="none">一枚折简</text>
    <text x="618" y="312" text-anchor="middle" font-size="7.5" fill="#6B655C" stroke="none">一折而止　其學在後</text>
  </g>
</svg>
<div style="text-align:center;font-size:11.5px;color:#6B655C;margin-top:2px;letter-spacing:.5px">
第二回　义理三事：三具策牍、一具堂基、一枚折简
</div>
</div>
"""


def a():
    return page("策堂印", "卷一 建元　第二回　對策　堂圖　博士印", A_HTML, height=600, tip="三格：对策·堂图·博士印")


def b():
    return page("復基折", "卷一 建元　第二回　三復　未立　折簡", B_HTML, height=600, tip="三格：三复·未立·折简")


FIGS = {"lu002-a-sanwu": a, "lu002-b-sanshi": b}

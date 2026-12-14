# -*- coding: utf-8 -*-
"""界面文案翻译。

默认把源码里的日文原文换成简体中文；设 KOEIRO_UI_LANG=ja 可回到原始界面。
查不到的原文原样返回，所以漏译只会退回日文，不会出错。
"""
import os

_ZH = {}
try:
    from src.i18n_zh import ZH as _ZH
except Exception:  # 打包缺表时退回日文
    _ZH = {}
try:
    from src.i18n_zh_fmt import ZH as _ZH_FMT
except Exception:
    _ZH_FMT = {}

ENABLED = os.environ.get('KOEIRO_UI_LANG', '').strip().lower() not in ('ja', 'jp', 'off', '0')


def T(text):
    """界面显示用。返回译文，没有译文就返回原文。"""
    if not ENABLED or not isinstance(text, str):
        return text
    found = _ZH.get(text)
    if found is None:
        found = _ZH_FMT.get(text)
    return text if found is None else found


Tf = T


def fmt(template, *args, **kwargs):
    """模板先用 T 翻译，再按位置填值。"""
    return T(template).format(*args, **kwargs)

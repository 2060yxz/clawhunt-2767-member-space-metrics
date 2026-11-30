# -*- coding: utf-8 -*-
"""S1-INT / S1-RES 接口桩：返回固定结构，供指标口径与示例先行开发。
真实数据到位后只替换函数实现，返回结构保持不变。"""

_INTERVIEWS = {"interviews": [
    {"role": "会员运营负责人", "date": "2026-01-08",
     "key_points": ["会员续约主要看是否真的对接成了生意",
                    "登录与功能使用不是会员关心的指标"]},
    {"role": "招商业务员", "date": "2026-01-09",
     "key_points": ["商机发布后 24 小时内首次响应最影响成交",
                    "资源方信息过期会导致大量无效对接"]},
]}

_BENCHMARKS = {"benchmarks": [
    {"metric_code": "monthly_valid_matches", "p25": 18, "p50": 34, "p75": 52,
     "source": "行业基准研究（桩数据）", "as_of": "2026-01-10"},
    {"metric_code": "match_fulfillment_rate", "p25": 0.42, "p50": 0.58, "p75": 0.71,
     "source": "行业基准研究（桩数据）", "as_of": "2026-01-10"},
]}


def interview_notes():
    """S1-INT：管理层访谈纪要。"""
    return _INTERVIEWS


def industry_benchmarks(metric_code=None):
    """S1-RES：行业基准研究；可按指标英文标识过滤。"""
    rows = _BENCHMARKS["benchmarks"]
    if metric_code:
        rows = [r for r in rows if r["metric_code"] == metric_code]
    return {"benchmarks": rows}


if __name__ == "__main__":
    import json
    print(json.dumps({"interviews": interview_notes(), "benchmarks": industry_benchmarks()},
                     ensure_ascii=False, indent=1))

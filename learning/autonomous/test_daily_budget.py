#!/usr/bin/env python3
"""Regression: daily budget checked+counted before EVERY provider attempt.

Bug (found in review 2026-12-21): ask() checked max_requests_per_day once
before failover and only counted quota on success, so one question failing
through rotation could exceed the daily limit.
Run: python3 test_daily_budget.py
"""
import sys, tempfile
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
from daemon import TeacherRouter, State

def make_router(max_per_day, models, daily_cap=None, succeed_on=None):
    cfg = {"state_dir": tempfile.mkdtemp(), "max_requests_per_day": max_per_day,
           "teachers_order": ["t1"], "cache_dir": tempfile.mkdtemp()}
    state = State(cfg)
    r = TeacherRouter.__new__(TeacherRouter)
    r.cfg, r.state, r.mock = cfg, state, False
    t = {"id": "t1", "group": "keyless", "models": models, "trust_weight": 0.5}
    if daily_cap: t["daily_cap"] = daily_cap
    r.teachers, r.order = {"t1": t}, ["t1"]
    r.cache_dir = Path(cfg["cache_dir"]); r.model_cursor = {}
    calls = []
    def fake_call(t, model, prompt, system):
        calls.append(model)
        if succeed_on and len(calls) >= succeed_on: return "ok answer", 0.01
        raise RuntimeError("HTTP 429: rate limited")
    r._call = fake_call
    return r, state, calls

# 1. Failing rotation stops exactly at budget, never beyond
r, state, calls = make_router(3, [f"m{i}" for i in range(10)])
res = r.ask("Teach something synthetic")
assert len(calls) == 3, calls
assert state.total_today() == 3
assert res["error"] == "daily budget reached", res

# 2. Failed attempts count; success after failures counted once per attempt
r, state, calls = make_router(10, [f"m{i}" for i in range(10)], succeed_on=3)
res = r.ask("Teach something else synthetic")
assert res.get("text") == "ok answer" and len(calls) == 3, (res, calls)
assert state.total_today() == 3, state.total_today()

# 3. Per-teacher daily_cap also enforced mid-rotation
r, state, calls = make_router(100, [f"m{i}" for i in range(10)], daily_cap=2)
res = r.ask("Teach a third synthetic thing")
assert len(calls) == 2 and state.quota_used("t1") == 2, (calls, res)

# 4. Budget already spent: zero provider calls
r, state, calls = make_router(1, ["m0", "m1"])
state.quota_add("t1")
res = r.ask("Teach a fourth synthetic thing")
assert calls == [] and res["error"] == "daily budget reached", (calls, res)

print("daily budget regression: 4/4 pass")

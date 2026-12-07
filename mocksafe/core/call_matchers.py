from __future__ import annotations
from typing import Protocol
from mocksafe.core.custom_types import Call, CallMatcher


class CallLambda(Protocol):
    def __call__(self, *args, **kwargs) -> bool: ...


class AnyCallMatcher(CallMatcher):
    def __call__(self, _: Call) -> bool:
        return True

    def __repr__(self) -> str:
        return "*"


class ExactCallMatcher(CallMatcher):
    def __init__(self, exact: Call):
        self._exact = exact

    def __call__(self, actual: Call) -> bool:
        return actual == self._exact

    def __repr__(self) -> str:
        args, kwargs = self._exact
        fmt_args = ", ".join(args)
        fmt_kwargs = ", ".join(f"{k}={v}" for k, v in kwargs.items())
        call_sig = f"{fmt_args}, {fmt_kwargs}" if kwargs else fmt_args
        return f"call({call_sig})"


class CustomCallMatcher(CallMatcher):
    def __init__(self, call_lambda: CallLambda):
        self._call_lambda = call_lambda

    def __call__(self, actual: Call) -> bool:
        args, kwargs = actual
        return self._call_lambda(*args, **kwargs)

    def __repr__(self) -> str:
        return str(self._call_lambda)

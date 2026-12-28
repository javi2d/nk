from __future__ import annotations

import logging

log = logging.getLogger(__name__)

import inspect
import random
import sys
import time
from contextlib import contextmanager
from datetime import datetime

import mdl

"Herramientas de tiempo"

__mod__ = mdl.uberModule()


ELAPSED = {}


def elapsed(secs: float | int) -> bool:
    "Devuelve True si han pasado secs desde la ultima evaluacion del comando en la misma linea"

    frame = sys._getframe(1)

    key = (frame.f_code.co_filename, frame.f_code.co_name, frame.f_lineno)

    # assert isinstance( secs , (float,int) )

    cur_time = time.time()

    lapse = __mod__.ELAPSED.setdefault(key, 0)

    diff = cur_time - lapse

    if diff > secs:
        __mod__.ELAPSED[key] = cur_time

        return True

    return False


STOPWATCH = {}


def start(key="default"):

    STOPWATCH[key] = time.perf_counter()


def stop(key="default"):

    STOPWATCH.setdefault(key, time.time())

    return time.perf_counter() - STOPWATCH[key]


@contextmanager
def timeit():

    frame = sys._getframe(2)

    lapse = time.time_ns()

    yield

    res = ((time.time_ns()) - lapse) / 1000000000

    msg = f"timeit report: ~{res:.4f}s at {frame}"

    __mod__.log.debug(f"\n\n\t{msg}\n")


def performance(fun):

    mod = inspect.getmodule( fun )

    def perf(*args, **kwargs):

        lapse = time.time_ns()

        out = fun(*args, **kwargs)

        res = ((time.time_ns()) - lapse) / 1000000000

        perf.accum += res

        log.info(f" perf >> {mod.__name__}.{fun.__qualname__}( ... ) : {res:.4f} , accum: {perf.accum:.4f} ")

        return out

    perf.accum = 0

    return perf


def today():
    return datetime.today()


def date_string(ts=None):

    date = datetime.fromtimestamp(ts) if ts else datetime.today()
    return str(date).split()[0].replace("-", "_")


def time_string(ts=None):

    date = datetime.fromtimestamp(ts) if ts else datetime.today()
    return str(date).split()[1].split(".")[0].replace(":", "_")


def random_sleep(mult=1):
    "util para testeos con multiple threads"
    time.sleep(random.random() * mult)

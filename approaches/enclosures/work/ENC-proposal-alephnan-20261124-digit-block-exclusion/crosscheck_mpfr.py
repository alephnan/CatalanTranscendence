"""Compare every certified BBP digit to an independent directed MPFR power."""

import ctypes as ct
from ctypes.util import find_library
import json
from pathlib import Path
import sys

lib = ct.CDLL(find_library("mpfr"))

class Float(ct.Structure):
    _fields_ = [("precision",ct.c_long), ("sign",ct.c_int),
                ("exponent",ct.c_long), ("limbs",ct.c_void_p)]

ptr = ct.POINTER(Float)
lib.mpfr_init2.argtypes = [ptr,ct.c_long]
lib.mpfr_clear.argtypes = [ptr]
lib.mpfr_const_catalan.argtypes = [ptr,ct.c_int]
lib.mpfr_pow_ui.argtypes = [ptr,ptr,ct.c_ulong,ct.c_int]
lib.mpfr_get_str.argtypes = [ct.c_void_p,ct.POINTER(ct.c_long),ct.c_int,ct.c_size_t,ptr,ct.c_int]
lib.mpfr_get_str.restype = ct.c_void_p
lib.mpfr_free_str.argtypes = [ct.c_void_p]


def exact_value(x):
    exp = ct.c_long()
    address = lib.mpfr_get_str(None, ct.byref(exp), 2, 0, ct.byref(x), 0)
    digits = ct.string_at(address)
    lib.mpfr_free_str(address)
    return int(digits, 2), exp.value-len(digits)


def check(path):
    data = json.loads(path.read_text())
    d,b,m = (data[k] for k in ("degree","block_bits","blocks"))
    precision = b*m + 100
    low, high, power = Float(), Float(), Float()
    for x in (low, high, power):
        lib.mpfr_init2(ct.byref(x), precision)
    lib.mpfr_const_catalan(ct.byref(low), 3)  # RNDD
    lib.mpfr_const_catalan(ct.byref(high), 2) # RNDU
    mask = (1 << b)-1
    for e in range(d+1):
        lib.mpfr_pow_ui(ct.byref(power), ct.byref(low), e, 3)
        a, t = exact_value(power)
        lib.mpfr_pow_ui(ct.byref(power), ct.byref(high), e, 2)
        c, v = exact_value(power)
        for j,row in enumerate(data["block_digits"], start=1):
            shift_low, shift_high = -t-b*j, -v-b*j
            x = (a + (1<<(shift_low-1))) >> shift_low
            y = (c + (1<<(shift_high-1))) >> shift_high
            assert x == y and x & mask == row[e]
    for x in (low,high,power):
        lib.mpfr_clear(ct.byref(x))
    print(path.name, (d+1)*m, "MPFR directed power/round matches", flush=True)


for argument in sys.argv[1:]:
    check(Path(argument))


# SPDX-License-Identifier: Apache-2.0

import cocotb
from cocotb.clock import Clock
from cocotb.triggers import FallingEdge, RisingEdge, Timer


def read_accumulator(dut):
    low = int(dut.uo_out.value)
    high = int(dut.uio_out.value)
    return (high << 8) | low


def encode_operands(a, b):
    return ((b & 0xF) << 4) | (a & 0xF)


@cocotb.test()
async def test_mini_mac(dut):

    dut.ena.value = 1
    dut.ui_in.value = 0
    dut.uio_in.value = 0
    dut.rst_n.value = 0

    clock = Clock(dut.clk, 20, unit="ns")
    cocotb.start_soon(clock.start())

    # Test reset
    await RisingEdge(dut.clk)
    await Timer(1, unit="ns")

    assert read_accumulator(dut) == 0
    assert int(dut.uio_oe.value) == 0xFF

    await FallingEdge(dut.clk)
    dut.rst_n.value = 1

    expected = 0

    # Test positive and negative operands
    operations = [
        (3, 4),
        (3, 4),
        (-2, 3),
        (7, -8),
        (-8, -8),
    ]

    for a, b in operations:
        await FallingEdge(dut.clk)
        dut.ui_in.value = encode_operands(a, b)

        await RisingEdge(dut.clk)
        await Timer(1, unit="ns")

        expected = (expected + a * b) & 0xFFFF
        result = read_accumulator(dut)

        assert result == expected, (
            f"MAC failed: A={a}, B={b}, "
            f"expected={expected}, got={result}"
        )

    # Test enable hold
    await FallingEdge(dut.clk)
    dut.ena.value = 0
    dut.ui_in.value = encode_operands(7, 7)

    await RisingEdge(dut.clk)
    await Timer(1, unit="ns")

    assert read_accumulator(dut) == expected

    # Test asynchronous reset
    await FallingEdge(dut.clk)
    dut.rst_n.value = 0
    await Timer(1, unit="ns")

    assert read_accumulator(dut) == 0

    dut._log.info("All Mini MAC tests passed!")

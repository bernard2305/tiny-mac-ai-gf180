
# 4-bit Signed Multiply-Accumulate (MAC) Unit

## How it works

This project implements a signed 4-bit
Multiply-Accumulate (MAC) unit using Verilog.

A MAC unit performs multiplication and
accumulation, which are fundamental operations
used in artificial intelligence accelerators
and digital signal processing.

The circuit receives two signed 4-bit operands:

- A = ui_in[3:0]
- B = ui_in[7:4]

Both operands use two's complement representation,
with values ranging from -8 to +7.

The operands are multiplied to produce a signed
8-bit product.

On every rising edge of the clock, when ena is
high, the product is added to a signed 16-bit
accumulator:

ACC = ACC + (A * B)

The accumulator is cleared to zero when rst_n
is low.

The 16-bit accumulator is divided into two
8-bit outputs:

- uo_out[7:0]: Lower 8 bits.
- uio_out[7:0]: Upper 8 bits.
- uio_oe[7:0]: Set to 1 to enable all outputs.

The design uses one clock input and an
active-low reset.

The accumulator uses 16-bit arithmetic and
wraps around if its range is exceeded.

## How to test

1. Set rst_n to 0 to clear the accumulator.
2. Set rst_n to 1 to enable normal operation.
3. Set ena to 1.
4. Apply operands A and B through ui_in.
5. Generate rising clock edges.
6. Read the accumulator from uo_out and uio_out.

Example:

A = 3
B = 4

Set ui_in = 0x43.

After the first rising clock edge:
ACC = 12 (0x000C)

After the second rising clock edge:
ACC = 24 (0x0018)

After the third rising clock edge:
ACC = 36 (0x0024)

To test negative operands:

A = -2
B = 3

Set ui_in = 0x3E.

The product is -6, so the accumulator
decreases by 6 after each rising clock edge.

The project includes automated Cocotb tests
to verify positive and negative multiplication,
accumulation, enable behavior, and reset.

## External hardware

No external hardware is required for simulation.

The design uses the standard Tiny Tapeout
digital interface, including clock, reset,
input, and output pins.

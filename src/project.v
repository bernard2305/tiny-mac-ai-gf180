
/*
 * Mini MAC 4-bit for Tiny Tapeout GF180
 * SPDX-License-Identifier: Apache-2.0
 */

`default_nettype none

module tt_um_bernard2305_mac (
    input  wire [7:0] ui_in,
    output wire [7:0] uo_out,
    input  wire [7:0] uio_in,
    output wire [7:0] uio_out,
    output wire [7:0] uio_oe,
    input  wire       ena,
    input  wire       clk,
    input  wire       rst_n
);

    // Two signed 4-bit operands
    wire signed [3:0] a = ui_in[3:0];
    wire signed [3:0] b = ui_in[7:4];

    // Signed 8-bit multiplication
    wire signed [7:0] product = a * b;

    // Signed 16-bit accumulator
    reg signed [15:0] accumulator;

    // Multiply-Accumulate operation
    always @(posedge clk or negedge rst_n) begin
        if (!rst_n)
            accumulator <= 16'sd0;
        else if (ena)
            accumulator <= accumulator +
                {{8{product[7]}}, product};
    end

    // Lower and upper result bytes
    assign uo_out  = accumulator[7:0];
    assign uio_out = accumulator[15:8];

    // All bidirectional pins configured as outputs
    assign uio_oe = 8'hFF;

    // Unused inputs
    wire _unused = &{uio_in, 1'b0};

endmodule

`default_nettype wire

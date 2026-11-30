// ==============================================================================
// DFT Scan Chain RTL Architecture (Scan Insertion Demo)
// Standard: IEEE 1149.1 Compatible Internal Scan Architecture
// Author: Engineering Agent Toolkit - Digital ASIC Flow
// ==============================================================================

`timescale 1ns / 1ps

module dft_scan_chain (
    input  wire        clk,
    input  wire        rst_n,
    input  wire        scan_enable,   // SE: 0 = Functional Mode, 1 = Shift Mode
    input  wire        scan_in,       // SI: Serial Test Input Pattern
    output wire        scan_out,      // SO: Serial Test Output Signature
    
    // Functional Ports
    input  wire [3:0]  data_in,
    input  wire        load_enable,
    output wire [3:0]  data_out
);

    // Internal scan flops connection
    wire [3:0] mux_d;
    reg  [3:0] q_reg;

    // Scan Mux Logic (Emulating Scan-DFF cell behavior)
    // When scan_enable == 1, registers form a serial shift register SI -> Q[0] -> Q[1] -> Q[2] -> Q[3] -> SO
    assign mux_d[0] = scan_enable ? scan_in   : (load_enable ? data_in[0] : (q_reg[0] ^ 1'b1));
    assign mux_d[1] = scan_enable ? q_reg[0]  : (load_enable ? data_in[1] : (q_reg[1] ^ q_reg[0]));
    assign mux_d[2] = scan_enable ? q_reg[1]  : (load_enable ? data_in[2] : (q_reg[2] ^ (q_reg[0] & q_reg[1])));
    assign mux_d[3] = scan_enable ? q_reg[2]  : (load_enable ? data_in[3] : (q_reg[3] ^ (&q_reg[2:0])));

    always @(posedge clk or negedge rst_n) begin
        if (!rst_n) begin
            q_reg <= 4'b0000;
        end else begin
            q_reg <= mux_d;
        end
    end

    assign data_out = q_reg;
    assign scan_out = q_reg[3]; // Scan Out is connected to the last flop in the chain

endmodule

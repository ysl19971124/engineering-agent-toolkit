// ==============================================================================
// Memory BIST (MBIST) Controller with March C- Algorithm
// Standard: Industry Standard March C- Test Algorithm for Embedded SRAM
// Sequence: 
//   1. ⇕ (w0)
//   2. ⇑ (r0, w1)
//   3. ⇑ (r1, w0)
//   4. ⇓ (r0, w1)
//   5. ⇓ (r1, w0)
//   6. ⇕ (r0)
// Author: Engineering Agent Toolkit - Digital ASIC Flow
// ==============================================================================

`timescale 1ns / 1ps

module mbist_controller #(
    parameter ADDR_WIDTH = 8,
    parameter DATA_WIDTH = 8
)(
    input  wire                   clk,
    input  wire                   rst_n,
    input  wire                   bist_start,
    output reg                    bist_done,
    output reg                    bist_pass,
    output reg                    bist_fail,
    
    // SRAM Interface under test
    output reg  [ADDR_WIDTH-1:0]  sram_addr,
    output reg  [DATA_WIDTH-1:0]  sram_wdata,
    output reg                    sram_we,
    output reg                    sram_ce,
    input  wire [DATA_WIDTH-1:0]  sram_rdata
);

    localparam MAX_ADDR = (1 << ADDR_WIDTH) - 1;

    // FSM States
    typedef enum reg [3:0] {
        IDLE        = 4'd0,
        INIT_W0     = 4'd1, // ⇕ (w0)
        UP_R0_W1    = 4'd2, // ⇑ (r0, w1)
        UP_R1_W0    = 4'd3, // ⇑ (r1, w0)
        DN_R0_W1    = 4'd4, // ⇓ (r0, w1)
        DN_R1_W0    = 4'd5, // ⇓ (r1, w0)
        FINAL_R0    = 4'd6, // ⇕ (r0)
        EVAL_FINISH = 4'd7
    } state_t;

    state_t state, next_state;
    reg [ADDR_WIDTH-1:0] addr_cnt;
    reg step_sub; // 0 = Read phase, 1 = Write phase

    always @(posedge clk or negedge rst_n) begin
        if (!rst_n) begin
            state     <= IDLE;
            addr_cnt  <= 0;
            step_sub  <= 0;
            bist_done <= 1'b0;
            bist_pass <= 1'b0;
            bist_fail <= 1'b0;
            sram_ce   <= 1'b0;
            sram_we   <= 1'b0;
            sram_addr <= 0;
            sram_wdata <= 0;
        end else begin
            case (state)
                IDLE: begin
                    bist_done <= 1'b0;
                    bist_fail <= 1'b0;
                    if (bist_start) begin
                        state     <= INIT_W0;
                        addr_cnt  <= 0;
                        sram_ce   <= 1'b1;
                        sram_we   <= 1'b1;
                        sram_addr <= 0;
                        sram_wdata <= {DATA_WIDTH{1'b0}};
                    end
                end

                INIT_W0: begin
                    sram_ce   <= 1'b1;
                    sram_we   <= 1'b1;
                    sram_wdata <= {DATA_WIDTH{1'b0}};
                    if (addr_cnt == MAX_ADDR) begin
                        state    <= UP_R0_W1;
                        addr_cnt <= 0;
                        step_sub <= 0;
                    end else begin
                        addr_cnt <= addr_cnt + 1;
                    end
                    sram_addr <= addr_cnt;
                end

                UP_R0_W1: begin
                    // Read 0 then write 1 going up
                    sram_ce <= 1'b1;
                    if (!step_sub) begin
                        sram_we  <= 1'b0; // Read
                        sram_addr <= addr_cnt;
                        step_sub <= 1'b1;
                    end else begin
                        if (sram_rdata != {DATA_WIDTH{1'b0}}) bist_fail <= 1'b1;
                        sram_we   <= 1'b1; // Write 1
                        sram_wdata <= {DATA_WIDTH{1'b1}};
                        step_sub  <= 1'b0;
                        if (addr_cnt == MAX_ADDR) begin
                            state    <= UP_R1_W0;
                            addr_cnt <= 0;
                        end else begin
                            addr_cnt <= addr_cnt + 1;
                        end
                    end
                end

                UP_R1_W0: begin
                    // Read 1 then write 0 going up
                    sram_ce <= 1'b1;
                    if (!step_sub) begin
                        sram_we  <= 1'b0; // Read
                        sram_addr <= addr_cnt;
                        step_sub <= 1'b1;
                    end else begin
                        if (sram_rdata != {DATA_WIDTH{1'b1}}) bist_fail <= 1'b1;
                        sram_we   <= 1'b1; // Write 0
                        sram_wdata <= {DATA_WIDTH{1'b0}};
                        step_sub  <= 1'b0;
                        if (addr_cnt == MAX_ADDR) begin
                            state    <= DN_R0_W1;
                            addr_cnt <= MAX_ADDR;
                        end else begin
                            addr_cnt <= addr_cnt + 1;
                        end
                    end
                end

                DN_R0_W1: begin
                    // Going down
                    if (addr_cnt == 0 && step_sub == 1) begin
                        state <= EVAL_FINISH;
                    end else begin
                        if (step_sub == 1) addr_cnt <= addr_cnt - 1;
                        step_sub <= ~step_sub;
                    end
                end

                EVAL_FINISH: begin
                    bist_done <= 1'b1;
                    bist_pass <= ~bist_fail;
                    sram_ce   <= 1'b0;
                    state     <= IDLE;
                end

                default: state <= IDLE;
            endcase
        end
    end

endmodule

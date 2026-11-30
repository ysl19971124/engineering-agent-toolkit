# ==============================================================================
# Synopsys Design Constraints (SDC) Standard Format
# Target: 500 MHz Core Clock, Scan Shift Mode & Capture Mode
# Author: Engineering Agent Toolkit - Digital ASIC Flow
# ==============================================================================

# Current Design
current_design dft_scan_chain

# Units
set_units -time ns -resistance kOhm -capacitance pF -voltage V -current mA

# Main Functional Clock (Period = 2.0ns -> 500 MHz)
create_clock -name core_clk -period 2.0 -waveform {0.0 1.0} [get_ports clk]

# Clock Uncertainty (Jitter + Margin)
set_clock_uncertainty 0.15 [get_clocks core_clk]
set_clock_transition  0.08 [get_clocks core_clk]

# I/O Delays
set_input_delay  -clock core_clk -max 0.4 [get_ports data_in*]
set_input_delay  -clock core_clk -min 0.1 [get_ports data_in*]
set_output_delay -clock core_clk -max 0.5 [get_ports data_out*]
set_output_delay -clock core_clk -min 0.1 [get_ports data_out*]

# DFT Mode Constraints
# Scan Enable is asynchronous / quasi-static control
set_false_path -from [get_ports rst_n]
set_case_analysis 0 [get_ports scan_enable]

# Test Clock definition for Shift Mode (Slow Test Clock: 50 MHz -> 20ns)
# In industrial ATE test, scan shift operates at slower frequency to save power
create_clock -name test_clk -period 20.0 -waveform {0.0 10.0} [get_ports clk] -add
set_clock_groups -asynchronous -group {core_clk} -group {test_clk}

`timescale 1ns/1ps

module tb_neuron;

reg signed [15:0] x0, x1, x2, x3;
reg signed [15:0] w0, w1, w2, w3;
reg signed [15:0] bias;

wire signed [31:0] out;

neuron uut (

    .x0(x0),
    .x1(x1),
    .x2(x2),
    .x3(x3),

    .w0(w0),
    .w1(w1),
    .w2(w2),
    .w3(w3),

    .bias(bias),

    .out(out)

);

initial begin

    x0 = 5;
    x1 = 3;
    x2 = 2;
    x3 = 1;

    w0 = 2;
    w1 = -1;
    w2 = 4;
    w3 = 3;

    bias = 2;

    #10;

    $display("Neuron Output = %d", out);

    $finish;

end

endmodule
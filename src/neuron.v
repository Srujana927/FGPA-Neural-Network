module neuron(

    input signed [15:0] x0,
    input signed [15:0] x1,
    input signed [15:0] x2,
    input signed [15:0] x3,

    input signed [15:0] w0,
    input signed [15:0] w1,
    input signed [15:0] w2,
    input signed [15:0] w3,

    input signed [15:0] bias,

    output reg signed [31:0] out

);
reg signed [31:0] sum;

always @(*) begin

    sum = (x0 * w0) +
          (x1 * w1) +
          (x2 * w2) +
          (x3 * w3) +
          bias;

    if(sum < 0)
        out = 0;
    else
        out = sum;

end

endmodule
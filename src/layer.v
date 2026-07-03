module layer(

    input signed [15:0] x0,
    input signed [15:0] x1,
    input signed [15:0] x2,
    input signed [15:0] x3,

    output signed [31:0] out0,
    output signed [31:0] out1

);

wire signed [15:0] w0 [0:3];
wire signed [15:0] w1 [0:3];

wire signed [15:0] b0;
wire signed [15:0] b1;

assign w0[0]=2;
assign w0[1]=-1;
assign w0[2]=4;
assign w0[3]=3;
assign b0=2;

assign w1[0]=1;
assign w1[1]=5;
assign w1[2]=-2;
assign w1[3]=4;
assign b1=1;

neuron N0(

.x0(x0),
.x1(x1),
.x2(x2),
.x3(x3),

.w0(w0[0]),
.w1(w0[1]),
.w2(w0[2]),
.w3(w0[3]),

.bias(b0),

.out(out0)

);

neuron N1(

.x0(x0),
.x1(x1),
.x2(x2),
.x3(x3),

.w0(w1[0]),
.w1(w1[1]),
.w2(w1[2]),
.w3(w1[3]),

.bias(b1),

.out(out1)

);

endmodule
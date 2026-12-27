module counter;
  reg [3:0] count = 0;
  initial begin
    repeat (5) begin
      #1 count = count + 1;
      $display("Cycle %0d: count = %0d", count, count);
    end
    $finish;
  end
endmodule

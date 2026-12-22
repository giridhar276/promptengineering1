/* Starter data step: creates a synthetic WORK.sales dataset. */
data work.sales;
    length region $5 channel $6 status $9;
    infile datalines dlm=',' dsd truncover;
    input order_id region :$5. channel :$6. amount status :$9.;
    datalines;
1,North,Retail,120,Completed
2,North,Retail,80,Pending
3,North,Online,200,Completed
4,South,Retail,90,Completed
5,South,Online,110,Completed
6,South,Online,.,Completed
;
run;

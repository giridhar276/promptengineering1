/* Original synthetic SAS job to migrate. */
data sales;
    length region $5 status $8;
    input region $ amount status $;
    datalines;
North 200 complete
North 300 pending
South . complete
South 150 complete
North 100 complete
West 50 complete
;
run;

data eligible;
    set sales;
    where status = "complete" and not missing(amount);
    if amount >= 150 then band = "HIGH";
    else band = "LOW";
run;

proc sql;
    create table region_summary as
    select region,
           count(*) as orders,
           sum(amount) as total
    from eligible
    group by region
    order by region;
quit;

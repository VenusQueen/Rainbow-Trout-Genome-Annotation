set terminal png small
set output "Omy17.png"
set size 1,1
set grid
set nokey
set border 15
set tics scale 0
set xlabel "OmyA17"
set ylabel "OmyW17"
set format "%.0f"
set xrange [1:95212422]
set yrange [1:96617474]
set linestyle 1  lt 1 lw 3 pt 6 ps 1
set linestyle 2  lt 3 lw 3 pt 6 ps 1
set linestyle 3  lt 2 lw 3 pt 6 ps 1
plot \
 "Omy17.fplot" title "FWD" w lp ls 1, \
 "Omy17.rplot" title "REV" w lp ls 2

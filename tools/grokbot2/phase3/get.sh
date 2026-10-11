for s in films/in-the-loop films/pride films/the-power-of-the-dog films/brooklyn films/an-education films/made-in-dagenham films/rye-lane films/what-we-did-on-our-holiday tv-comedy/detectorists tv-comedy/inside-no-9 tv-comedy/motherland tv-comedy/rev tv-comedy/outnumbered tv-comedy/still-game tv-comedy/men-behaving-badly tv-comedy/people-just-do-nothing tv-drama/sherlock tv-drama/line-of-duty tv-drama/peaky-blinders tv-drama/killing-eve tv-drama/happy-valley tv-drama/luther tv-drama/life-on-mars tv-drama/ashes-to-ashes tv-drama/wolf-hall tv-drama/normal-people tv-drama/bodyguard tv-drama/the-night-manager tv-drama/years-and-years tv-drama/spooks whoniverse/doctor-who-2005-2022; do
 n=$(basename $s); curl -sL -A Mozilla/5.0 "https://www.bbc.co.uk/writers/scripts/$s" -o p_$n.html
 grep -o 'https://www.bbc.co.uk/writers/documents/[^"'"'"']*\.pdf' p_$n.html | sort -u > l_$n.txt
 head -4 l_$n.txt | while read u; do f=$(basename $u .pdf); [ -f $f.txt ] || { curl -sL -A Mozilla/5.0 "$u" -o $f.pdf && pdftotext -layout $f.pdf $f.txt 2>/dev/null; }; done
 echo "$n $(wc -l < l_$n.txt)"
done

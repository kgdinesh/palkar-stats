export SHELL=$(type -p zsh)

pulldata () {
 python3 extract_profile_data.py $1 | grep "<tr><td>" | sed 's/^[\ \t]*//g' | sed 's/<tr><td>//g' | sed 's/<\/td><\/tr>//g' | sed 's/<\/td><td>/~/g' | cut -d'~' -f2 | tr '\n\r' '~' > processed_$1.csv 
}

export -f pulldata

cat groom_ids | parallel 'pulldata {}'
awk '{print $0}' processed_*.csv | iconv -c -f utf-8 -t ascii > grooms.csv
rm processed_*.csv

cat bride_ids | parallel 'pulldata {}'
awk '{print $0}' processed_*.csv | iconv -c -f utf-8 -t ascii > brides.csv
rm processed_*.csv

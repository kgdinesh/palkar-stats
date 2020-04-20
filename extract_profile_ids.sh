python3 extract_profile_ids.py nowraans 130 | grep "<tr>" -A2 | grep -Eo "[0-9]+$" > groom_ids &
python3 extract_profile_ids.py nowrins 34 | grep "<tr>" -A2 | grep -Eo "[0-9]+$" > bride_ids &

# Get-Content .\BDA_codes\wordinput.txt | python .\BDA_codes\wordcount_mapper.py | python .\BDA_codes\wordcount_reducer.py
import sys;
[print(f"{w}\t1") for l in sys.stdin for w in l.strip().split()]

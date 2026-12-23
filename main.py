# SPDX-License-Identifier: MIT
import os,re # took=<1-30 digits>ms exactly; anything else adds nothing
n=os.listdir("/input")[0]
s=sum(map(int,re.findall(r"took=(\d{1,30})ms",open("/input/"+n).read())))
os.makedirs("/output",exist_ok=True)
open("/output/"+n[:-3]+".out","w").write(str(s)+"\n")

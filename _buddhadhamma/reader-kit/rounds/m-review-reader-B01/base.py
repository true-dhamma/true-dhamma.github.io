import subprocess
_c={}
def L(f,n):
    if f not in _c: _c[f]=subprocess.run(['git','-C','/workspace/true-dhamma','show','0cb11ce:_buddhadhamma/'+f],capture_output=True,text=True).stdout.split('\n')
    return _c[f][n-1]

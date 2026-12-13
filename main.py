import sys
sys.setrecursionlimit(10000)

def solve(puz):
    grid=[0]*81
    rows=[0]*9; cols=[0]*9; boxes=[0]*9
    empties=[]
    for i,ch in enumerate(puz):
        if ch=='.' or ch=='0':
            empties.append(i)
        else:
            v=ord(ch)-48; bit=1<<v
            r,c=i//9,i%9; b=(r//3)*3+c//3
            grid[i]=v; rows[r]|=bit; cols[c]|=bit; boxes[b]|=bit
    # precompute cell meta
    meta=[(i//9,i%9,(i//27)*3+(i%9)//3) for i in range(81)]
    full=0x3FE
    def dfs(k):
        if k==len(empties):
            return True
        # MRV: pick empty with fewest candidates
        best=-1; bestmask=0; bestn=10
        for j in range(k,len(empties)):
            i=empties[j]; r,c,b=meta[i]
            mask=full & ~(rows[r]|cols[c]|boxes[b])
            n=mask.bit_count()
            if n==0:
                return False
            if n<bestn:
                bestn=n; best=j; bestmask=mask
                if n==1:
                    break
        empties[k],empties[best]=empties[best],empties[k]
        i=empties[k]; r,c,b=meta[i]
        m=bestmask
        while m:
            bit=m & -m; m-=bit
            v=bit.bit_length()-1
            grid[i]=v; rows[r]|=bit; cols[c]|=bit; boxes[b]|=bit
            if dfs(k+1):
                return True
            rows[r]&=~bit; cols[c]&=~bit; boxes[b]&=~bit; grid[i]=0
        empties[k],empties[best]=empties[best],empties[k]
        return False
    dfs(0)
    return ''.join(chr(48+v) for v in grid)

def main():
    data=sys.stdin.read().split()
    if not data:
        return
    t=int(data[0]); puzzles=data[1:1+t]
    out=[solve(p) for p in puzzles]
    sys.stdout.write('\n'.join(out)+'\n')

if __name__=='__main__':
    main()
